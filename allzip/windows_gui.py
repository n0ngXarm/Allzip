"""Windows desktop entry; work runs away from the Tk event loop."""
import os
import queue
import subprocess
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk
from .core import compress_item, get_human_size


def _open_folder(folder: Path):
    if sys.platform == 'win32':
        os.startfile(str(folder))
    elif sys.platform == 'darwin':
        subprocess.Popen(['open', str(folder)])
    else:
        subprocess.Popen(['xdg-open', str(folder)])


def main(paths=(), smoke=False):
    root = tk.Tk()
    root.title('Allzip — บีบอัด ZIP ความเร็วสูง')
    root.geometry('700x460')
    root.minsize(580, 380)
    try:
        root.iconbitmap(str(Path(__file__).resolve().parents[1] / 'assets/app.ico'))
    except tk.TclError:
        pass

    items = list(paths)
    events = queue.Queue()
    busy = False
    last_output_dir = None

    container = ttk.Frame(root, padding=14)
    container.pack(fill='both', expand=True)

    ttk.Label(container, text='เลือกไฟล์หรือโฟลเดอร์เพื่อสร้าง ZIP ข้างต้นฉบับ (ไม่เขียนทับไฟล์เดิม)').pack(anchor='w', pady=(0, 8))

    list_wrap = ttk.Frame(container)
    list_wrap.pack(fill='both', expand=True)
    listing = tk.Listbox(list_wrap, selectmode='extended')
    scrollbar = ttk.Scrollbar(list_wrap, orient='vertical', command=listing.yview)
    listing.configure(yscrollcommand=scrollbar.set)
    listing.pack(side='left', fill='both', expand=True)
    scrollbar.pack(side='right', fill='y')

    progress = ttk.Progressbar(container, mode='indeterminate')
    progress.pack(fill='x', pady=(10, 6))

    status = tk.StringVar(value='ไฟล์ชื่อซ้ำจะบันทึกเป็นชื่อใหม่อัตโนมัติ เช่น Folder (1).zip')
    ttk.Label(container, textvariable=status, wraplength=650).pack(anchor='w', pady=(0, 8))

    buttons = ttk.Frame(container)
    buttons.pack(fill='x')

    def refresh():
        listing.delete(0, 'end')
        for item in items:
            listing.insert('end', item)

    def add(folder=False):
        selected = [filedialog.askdirectory(parent=root)] if folder else filedialog.askopenfilenames(parent=root)
        for item in selected:
            if item and item not in items:
                items.append(item)
        refresh()

    def remove_selected():
        for idx in reversed(listing.curselection()):
            items.pop(idx)
        refresh()

    def open_last_folder():
        if last_output_dir and Path(last_output_dir).is_dir():
            try:
                _open_folder(Path(last_output_dir))
            except OSError as error:
                messagebox.showerror('Allzip', f'เปิดโฟลเดอร์ไม่สำเร็จ:\n{error}', parent=root)

    def work(targets):
        try:
            results = [compress_item(item, auto_rename=True) for item in targets]
            events.put(results)
        except Exception as error:
            events.put([(False, str(error))])

    def start():
        nonlocal busy
        if not items or busy:
            return
        busy = True
        status.set(f'กำลังสร้าง ZIP จำนวน {len(items)} รายการ กรุณารอ...')
        progress.start(12)
        for button in controls:
            button.state(['disabled'])
        threading.Thread(target=work, args=(list(items),), daemon=True).start()

    controls = []
    for text, command in [
        ('เพิ่มไฟล์', lambda: add()),
        ('เพิ่มโฟลเดอร์', lambda: add(True)),
        ('นำที่เลือกออก', remove_selected),
        ('ล้างรายการ', lambda: (items.clear(), refresh())),
    ]:
        button = ttk.Button(buttons, text=text, command=command)
        button.pack(side='left', padx=(0, 5))
        controls.append(button)

    open_btn = ttk.Button(buttons, text='เปิดโฟลเดอร์ปลายทาง', command=open_last_folder, state='disabled')
    open_btn.pack(side='right', padx=(5, 0))
    zip_btn = ttk.Button(buttons, text='สร้าง ZIP', command=start)
    zip_btn.pack(side='right')
    controls.append(zip_btn)

    def poll():
        nonlocal busy, last_output_dir
        try:
            results = events.get_nowait()
        except queue.Empty:
            pass
        else:
            busy = False
            progress.stop()
            for button in controls:
                button.state(['!disabled'])
            ok_results = [info for ok, info in results if ok]
            errors = [str(info) for ok, info in results if not ok]
            if ok_results:
                last_output_dir = str(Path(ok_results[0][0]).parent)
                open_btn.state(['!disabled'])
                total_size = sum(size for _, size in ok_results)
                status.set(f'สร้าง ZIP สำเร็จ {len(ok_results)} รายการ (รวม {get_human_size(total_size)})')
            else:
                status.set('สร้าง ZIP ไม่สำเร็จ')
            if errors:
                messagebox.showerror('Allzip', '\n'.join(errors), parent=root)
        root.after(100, poll)

    def close():
        if busy:
            messagebox.showinfo('Allzip', 'กรุณารอให้สร้าง ZIP เสร็จก่อนปิด', parent=root)
        else:
            root.destroy()

    root.protocol('WM_DELETE_WINDOW', close)
    refresh()
    poll()
    if smoke:
        root.after(300, root.destroy)
    root.mainloop()
