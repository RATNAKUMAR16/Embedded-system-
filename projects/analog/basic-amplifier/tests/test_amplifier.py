import importlib.util
from pathlib import Path
import unittest
p = Path(__file__).resolve().parents[1] / "src" / "amplifier.py"
s = importlib.util.spec_from_file_location("amplifier", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
class AmplifierTests(unittest.TestCase):
    def test_gain_and_clipping(self):
        self.assertEqual(m.non_inverting_output(0.2, 9000, 1000, -5, 5), (10.0, 2.0))
        self.assertEqual(m.non_inverting_output(1, 9000, 1000, -5, 5)[1], 5)
    def test_invalid_resistor(self):
        with self.assertRaises(ValueError): m.non_inverting_output(1, 0, 1, -5, 5)
if __name__ == "__main__": unittest.main()
