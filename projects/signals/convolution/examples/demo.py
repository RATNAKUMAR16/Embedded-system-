from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from convolution import convolve
print(convolve([1, 2, 1], [1, 1]))
