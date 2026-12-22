from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from amplifier import non_inverting_output

gain, out = non_inverting_output(0.2, 9_000, 1_000, -5.0, 5.0)
print(f"Ideal gain: {gain:.1f}; modeled output: {out:.1f} V")
