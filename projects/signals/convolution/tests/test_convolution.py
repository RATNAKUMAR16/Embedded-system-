import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"convolution.py"; s=importlib.util.spec_from_file_location("convolution",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class ConvolutionTests(unittest.TestCase):
    def test_known_sequences(self): self.assertEqual(m.convolve([1,2,1],[1,1]),[1,3,3,1])
    def test_empty_sequence(self): self.assertEqual(m.convolve([], [1]), [])
if __name__ == "__main__": unittest.main()
