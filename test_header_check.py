import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from header_check import main


class HeaderTests(unittest.TestCase):
    def check(self, content, status):
        with TemporaryDirectory() as tmp:
            ref, data = Path(tmp, "ref.csv"), Path(tmp, "data.csv")
            ref.write_text('id,"last, first"\n', encoding="utf8")
            data.write_text(content, encoding="utf8")
            self.assertEqual(main([str(ref), str(data)]), status)

    def test_bom_and_quotes(self):
        self.check('\ufeffid,"last, first"\n1,example', 0)

    def test_order(self):
        self.check('"last, first",id', 1)

    def test_rename(self):
        self.check("id,name", 1)

    def test_duplicate(self):
        self.check("id,id", 2)

    def test_blank(self):
        self.check("id, ", 2)

    def test_empty(self):
        self.check("", 2)

    def test_malformed(self):
        self.check('id,"oops', 2)
