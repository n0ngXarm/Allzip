#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Allzip: 1-Click ZIP Compressor
Works with Nautilus context menu, command line, or standalone file picker.
"""
import os
import sys
import shutil
import subprocess
from urllib.parse import unquote_to_bytes

# Ensure allzip package is on python path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOCAL_SHARE = os.path.expanduser("~/.local/share/allzip")
for path in (SCRIPT_DIR, LOCAL_SHARE):
    if os.path.exists(path) and path not in sys.path:
        sys.path.insert(0, path)

from allzip.core import compress_item, get_human_size
from allzip.notify import send_notification


def _has_gui() -> bool:
    return bool(os.environ.get('DISPLAY') or os.environ.get('WAYLAND_DISPLAY'))


def _nautilus_paths() -> list:
    uris = [u for u in os.environ.get('NAUTILUS_SCRIPT_SELECTED_URIS', '').splitlines() if u]
    if uris and all(u.startswith('file:///') for u in uris):
        return [os.fsdecode(unquote_to_bytes(u.removeprefix('file://'))) for u in uris]
    nautilus_paths = os.environ.get('NAUTILUS_SCRIPT_SELECTED_FILE_PATHS', '').strip()
    if nautilus_paths:
        return [p.strip() for p in nautilus_paths.splitlines() if p.strip()]
    return []


def main():
    if os.name == 'nt':
        from allzip.windows_gui import main as windows_main
        if '--verify-install' in sys.argv:
            from pathlib import Path
            import zipfile
            folder=Path(sys.argv[sys.argv.index('--verify-install')+1])
            source=folder/'ทดสอบ input.txt';source.write_text('verified',encoding='utf-8')
            ok,info=compress_item(str(source),auto_rename=True)
            if not ok:raise RuntimeError(info)
            with zipfile.ZipFile(info[0]) as archive:
                assert archive.read(source.name).decode('utf-8')=='verified'
            windows_main(smoke=True)
            (folder/'verified.txt').write_text('ok')
        else:windows_main(sys.argv[1:],smoke='--smoke-test' in sys.argv)
        return 0
    # 1. Check Nautilus Script environment (prefer URIs to preserve % and newlines)
    raw_targets = _nautilus_paths()
    if not raw_targets and len(sys.argv) > 1:
        # 2. Check command line arguments / drag & drop
        raw_targets = [p.strip() for p in sys.argv[1:] if p.strip()]

    # 3. If no targets provided (e.g. launched from app launcher), open Zenity picker
    if not raw_targets:
        if shutil.which('zenity') and _has_gui():
            res = subprocess.run([
                'zenity', '--file-selection',
                '--multiple',
                '--separator=|',
                '--title=เลือกไฟล์หรือโฟลเดอร์ที่ต้องการบีบอัดเป็น ZIP'
            ], capture_output=True, text=True)

            if res.returncode != 0 or not res.stdout.strip():
                return 0
            raw_targets = [p.strip() for p in res.stdout.strip().split('|') if p.strip()]
        else:
            print("Usage: zip-folder <file_or_directory_1> [file_or_directory_2 ...]")
            return 1

    if not raw_targets:
        return 0

    # Auto-filter .zip files if multiple items selected to prevent .zip.zip
    skipped_zips = []
    targets_to_process = []
    is_multi_select = len(raw_targets) > 1

    for item in raw_targets:
        if not os.path.isdir(item) and item.lower().endswith('.zip') and is_multi_select:
            skipped_zips.append(os.path.basename(item))
        else:
            targets_to_process.append(item)

    if not targets_to_process and skipped_zips:
        msg = f"ข้าม {len(skipped_zips)} ไฟล์ที่เป็น .zip อยู่แล้ว (ไม่บีบอัดซ้ำ)"
        send_notification("Allzip: ข้ามไฟล์", msg)
        return 0

    success_items = []
    errors = []

    for item in targets_to_process:
        success, info = compress_item(item, skip_existing_zip=is_multi_select)
        if success:
            zip_path, final_size = info
            success_items.append((zip_path, final_size))
        elif info == "ยกเลิกโดยผู้ใช้":
            errors.append(f"{os.path.basename(item)}: ยกเลิกโดยผู้ใช้")
            break
        else:
            errors.append(f"{os.path.basename(item)}: {info}")

    # Send notifications
    if success_items:
        if len(success_items) == 1:
            z_path, z_size = success_items[0]
            msg = f"ไฟล์: {os.path.basename(z_path)}\nขนาด: {get_human_size(z_size)}\nตำแหน่ง: {os.path.dirname(z_path)}"
            if skipped_zips:
                msg += f"\n(ข้าม {len(skipped_zips)} ไฟล์ .zip เดิม)"
            send_notification("Allzip: บีบอัดสำเร็จ", msg)
        else:
            msg = f"สร้างไฟล์ ZIP สำเร็จทั้งหมด {len(success_items)} รายการ"
            if skipped_zips:
                msg += f"\n(ข้าม {len(skipped_zips)} ไฟล์ .zip เดิม)"
            send_notification("Allzip: บีบอัดสำเร็จ", msg)

    if errors:
        real_errors = [e for e in errors if "ยกเลิกโดยผู้ใช้" not in e]
        if real_errors:
            if shutil.which('zenity') and _has_gui():
                subprocess.run([
                    'zenity', '--error',
                    '--title=บีบอัดไม่สำเร็จบางรายการ',
                    '--text=' + '\n'.join(real_errors)
                ])
            else:
                print("\n".join(real_errors), file=sys.stderr)
            return 1

    return 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception:
        import traceback
        from pathlib import Path
        destination=os.environ.get('WINDOWS_APP_DIAGNOSTICS')
        if destination:
            Path(destination).write_text(traceback.format_exc(),encoding='utf-8')
            sys.exit(1)
        raise
