import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"diode.py"; s=importlib.util.spec_from_file_location("diode",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class DiodeTests(unittest.TestCase):
    def test_zero_voltage_is_zero_current(self): self.assertEqual(m.current(0),0)
    def test_invalid_parameters(self):
        with self.assertRaises(ValueError): m.current(1, saturation_current=0)
if __name__ == "__main__": unittest.main()
