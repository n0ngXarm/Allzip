import os
import sys
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path

from allzip.core import (
    compress_item,
    resolve_destination,
    get_human_size,
    _compress_python_fallback
)

class TestAllzip(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp(prefix="test_allzip_")

    def tearDown(self):
        shutil.rmtree(self.test_dir, ignore_errors=True)

    def test_compress_single_file(self):
        sample_file = os.path.join(self.test_dir, "document.txt")
        with open(sample_file, "w", encoding="utf-8") as f:
            f.write("Hello World Allzip Test")

        success, info = compress_item(sample_file)
        self.assertTrue(success)
        zip_path, size = info
        self.assertTrue(os.path.exists(zip_path))
        self.assertGreater(size, 0)

        # Verify ZIP contains the file
        with zipfile.ZipFile(zip_path, "r") as zf:
            self.assertIn("document.txt", zf.namelist())

    def test_compress_folder_with_unicode(self):
        folder_path = os.path.join(self.test_dir, "เอกสารภาษาไทย")
        os.makedirs(folder_path, exist_ok=True)
        sub_file = os.path.join(folder_path, "ข้อมูลสำคัญ.txt")
        with open(sub_file, "w", encoding="utf-8") as f:
            f.write("ทดสอบเนื้อหาภาษาไทย")

        success, info = compress_item(folder_path)
        self.assertTrue(success)
        zip_path, size = info
        self.assertTrue(os.path.exists(zip_path))
        self.assertGreater(size, 0)

        # Verify ZIP contains subfile
        with zipfile.ZipFile(zip_path, "r") as zf:
            namelist = zf.namelist()
            self.assertTrue(any("ข้อมูลสำคัญ.txt" in n for n in namelist))

    def test_human_size(self):
        self.assertEqual(get_human_size(500), "500.0 B")
        self.assertEqual(get_human_size(2048), "2.0 KB")
        self.assertEqual(get_human_size(1048576 * 5), "5.0 MB")
        self.assertEqual(get_human_size(1073741824 * 3), "3.0 GB")

    def test_resolve_destination_auto_rename(self):
        sample = os.path.join(self.test_dir, "testfile.txt")
        Path(sample).touch()
        dest1, overwrite1 = resolve_destination(sample, auto_rename=True)
        self.assertEqual(dest1, os.path.join(self.test_dir, "testfile.txt.zip"))
        Path(dest1).touch()

        # When already exists
        dest2, overwrite2 = resolve_destination(sample, auto_rename=True)
        self.assertEqual(dest2, os.path.join(self.test_dir, "testfile.txt (1).zip"))

    def test_skip_existing_zip(self):
        zip_file = os.path.join(self.test_dir, "archive.zip")
        Path(zip_file).touch()

        # With skip_existing_zip=True, it should skip
        success, info = compress_item(zip_file, skip_existing_zip=True)
        self.assertFalse(success)
        self.assertEqual(info, "เป็นไฟล์ ZIP อยู่แล้ว (ข้ามการบีบอัดซ้ำ)")

    def test_python_fallback_resilience(self):
        folder = os.path.join(self.test_dir, "mixed_folder")
        os.makedirs(folder, exist_ok=True)
        good_file = os.path.join(folder, "good.txt")
        with open(good_file, "w") as f:
            f.write("I am readable")

        target_zip = os.path.join(self.test_dir, "fallback_test.zip")
        _compress_python_fallback(folder, target_zip, is_dir=True)
        self.assertTrue(os.path.exists(target_zip))
        with zipfile.ZipFile(target_zip, "r") as zf:
            self.assertTrue(any("good.txt" in n for n in zf.namelist()))

if __name__ == "__main__":
    unittest.main()


class ArchiveSafetyTests(unittest.TestCase):
    def test_failed_overwrite_preserves_original(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as folder:
            source=Path(folder)/'input.txt'; source.write_text('new')
            dest=Path(str(source)+'.zip'); dest.write_bytes(b'KEEP ORIGINAL')
            with patch('allzip.core.resolve_destination', return_value=(str(dest), True)), patch('allzip.core.shutil.which', return_value=None), patch('allzip.core._compress_python_fallback', side_effect=OSError('disk full')):
                ok, _ = compress_item(str(source))
            self.assertFalse(ok)
            self.assertEqual(dest.read_bytes(), b'KEEP ORIGINAL')

    def test_empty_folder_is_in_archive(self):
        with tempfile.TemporaryDirectory() as folder:
            source=Path(folder)/'empty';source.mkdir()
            dest=Path(folder)/'empty.zip'
            _compress_python_fallback(str(source), str(dest), True)
            with zipfile.ZipFile(dest) as archive:
                self.assertIn('empty/', archive.namelist())

    def test_publication_race_does_not_overwrite_new_destination(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as folder:
            source=Path(folder)/'input.txt';source.write_text('new')
            dest=Path(str(source)+'.zip')
            def raced(*args, **kwargs):
                dest.write_bytes(b'OTHER WRITER')
                return _compress_python_fallback(*args, **kwargs)
            with patch('allzip.core.shutil.which',return_value=None),patch('allzip.core._compress_python_fallback',side_effect=raced):
                ok,_=compress_item(str(source))
            self.assertFalse(ok)
            self.assertEqual(dest.read_bytes(),b'OTHER WRITER')
            self.assertFalse(list(Path(folder).glob('.allzip-*')))

    def test_unreadable_input_is_failure_not_partial_success(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as folder:
            source=Path(folder)/'folder';source.mkdir();(source/'locked.txt').write_text('keep')
            original=zipfile.ZipFile.write
            def fail_file(archive,path,*args,**kwargs):
                if Path(path).is_file():raise PermissionError('locked')
                return original(archive,path,*args,**kwargs)
            with patch('allzip.core.shutil.which',return_value=None),patch.object(zipfile.ZipFile,'write',fail_file):
                ok,_=compress_item(str(source))
            self.assertFalse(ok)
            self.assertFalse(Path(str(source)+'.zip').exists())
            self.assertFalse(list(Path(folder).glob('.allzip-*')))

    def test_compress_dash_prefixed_filename(self):
        with tempfile.TemporaryDirectory() as folder:
            dash_file = Path(folder) / "-report.txt"
            dash_file.write_text("dash test", encoding="utf-8")
            ok, info = compress_item(str(dash_file))
            self.assertTrue(ok, info)
            with zipfile.ZipFile(info[0], "r") as zf:
                self.assertIn("-report.txt", zf.namelist())

    @unittest.skipUnless(sys.platform.startswith("linux"), "Nautilus paths are Linux-specific")
    def test_nautilus_uri_decoding_with_percent_and_newline(self):
        from unittest.mock import patch
        import zip_folder
        with tempfile.TemporaryDirectory() as folder:
            files = [
                os.path.join(folder, "a 100%.txt"),
                os.path.join(folder, "line\nbreak.txt"),
            ]
            uris = "\n".join(Path(p).as_uri() for p in files) + "\n"
            with patch.dict(os.environ, {"NAUTILUS_SCRIPT_SELECTED_URIS": uris}, clear=True):
                self.assertEqual(zip_folder._nautilus_paths(), files)
