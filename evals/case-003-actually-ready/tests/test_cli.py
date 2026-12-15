import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from csvclean.cli import main


class CsvCleanTests(unittest.TestCase):
    def test_trims_and_drops_blank_rows(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "in.csv"
            dst = Path(td) / "out.csv"
            src.write_text(" a , b \n   ,  \n 1 , 2 \n", encoding="utf-8")
            code = main([str(src), "-o", str(dst)])
            self.assertEqual(code, 0)
            self.assertEqual(dst.read_text(encoding="utf-8"), "a,b\n1,2\n")

    def test_rejects_ragged_with_exit_2(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "ragged.csv"
            src.write_text("a,b\n1\n", encoding="utf-8")
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                code = main([str(src)])
            self.assertEqual(code, 2)
            self.assertIn("Expected 2 columns", err.getvalue())

    def test_allow_ragged_writes_stdout(self):
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "ragged.csv"
            src.write_text(" a , b \n 1 \n", encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = main([str(src), "--allow-ragged"])
            self.assertEqual(code, 0)
            self.assertEqual(out.getvalue(), "a,b\n1\n")

    def test_stdin_to_stdout(self):
        out = io.StringIO()
        with patch("sys.stdin", io.StringIO(" x , y \n")), contextlib.redirect_stdout(out):
            code = main(["-"])
        self.assertEqual(code, 0)
        self.assertEqual(out.getvalue(), "x,y\n")
