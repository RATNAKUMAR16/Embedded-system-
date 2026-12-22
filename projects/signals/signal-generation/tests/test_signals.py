import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"signals.py"; s=importlib.util.spec_from_file_location("signals",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class SignalTests(unittest.TestCase):
    def test_count_and_initial_value(self):
        rows=m.generate("sine", 5, 100, 1); self.assertEqual(len(rows),100); self.assertEqual(rows[0],(0.0,0.0))
    def test_invalid_frequency(self):
        with self.assertRaises(ValueError): m.generate("sine", 100, 100, 1)
if __name__ == "__main__": unittest.main()
