from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bjt import curves
for row in curves([0.00001, 0.00002], [0.2, 1.0], beta=100, load_ohms=1000): print(row)
