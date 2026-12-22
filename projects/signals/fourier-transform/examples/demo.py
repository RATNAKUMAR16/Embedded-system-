from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from dft import magnitudes
print([round(x, 6) for x in magnitudes([1, 0, -1, 0])])
