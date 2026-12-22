import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"sampling.py"; s=importlib.util.spec_from_file_location("sampling",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class SamplingTests(unittest.TestCase):
    def test_nyquist_classification(self):
        self.assertFalse(m.sample_sine(10,20,1)[1]); self.assertTrue(m.sample_sine(10,21,1)[1])
    def test_sample_count(self): self.assertEqual(len(m.sample_sine(2,20,1)[0]),20)
if __name__ == "__main__": unittest.main()
