import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ocr_python as m
class T(unittest.TestCase):
    def test_reads_i(self):
        self.assertEqual(m.read(["# #", "# #"]), "I I")
    def test_unknown(self):
        with self.assertRaises(ValueError):
            m.read(["#.", ".#"])
    def test_blank(self):
        with self.assertRaises(ValueError):
            m.read(["..."])
