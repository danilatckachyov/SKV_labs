import unittest
from numfile import parse, summarize


class Statistics(unittest.TestCase):
    def test_summary(self):
        self.assertEqual(summarize(parse("10 -2\n4")), dict(count=3, total=12, mean=4))

    def test_bounds(self):
        self.assertEqual(summarize([0, -3], True)["low"], -3)

    def test_empty(self):
        with self.assertRaises(ValueError):
            parse(" ")

    def test_precision(self):
        self.assertEqual(summarize([1e16, 1, -1e16])["total"], 1)

    def test_infinity(self):
        for value in ("nan", "inf", "1e999"):
            with self.assertRaises(ValueError):
                parse(value)


class CommandLine(unittest.TestCase):
    def invoke(self, data):
        import io
        import runpy
        import contextlib
        from unittest.mock import patch
        output = io.StringIO()
        with patch("sys.argv", ["numfile", "-"]), patch("sys.stdin") as stream:
            stream.buffer.read.return_value = data
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()):
                runpy.run_module("numfile", run_name="__main__")
        return output.getvalue()

    def test_bom(self):
        import json
        self.assertEqual(json.loads(self.invoke(b"\xef\xbb\xbf2 6"))["mean"], 4)

    def test_error_code(self):
        with self.assertRaises(SystemExit) as exc:
            self.invoke(b"nan")
        self.assertEqual(exc.exception.code, 2)
