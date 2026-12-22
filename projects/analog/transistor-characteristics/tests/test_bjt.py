import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"bjt.py"; s=importlib.util.spec_from_file_location("bjt",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class BjtTests(unittest.TestCase):
    def test_active_and_limited_current(self):
        self.assertAlmostEqual(m.collector_current(1e-5, 1, 100, 1000), .001)
        self.assertAlmostEqual(m.collector_current(1e-5, .2, 100, 1000), .0002)
    def test_invalid_gain(self):
        with self.assertRaises(ValueError): m.collector_current(1e-5, 1, 0, 1000)
if __name__ == "__main__": unittest.main()
