import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"dft.py"; s=importlib.util.spec_from_file_location("dft",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class DftTests(unittest.TestCase):
    def test_constant_signal_has_dc_only(self):
        mags=m.magnitudes([2,2,2,2]); self.assertAlmostEqual(mags[0],8); self.assertTrue(all(v < 1e-9 for v in mags[1:]))
    def test_empty(self): self.assertEqual(m.dft([]), [])
if __name__ == "__main__": unittest.main()
