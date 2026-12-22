from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from diode import sweep
for voltage, amps in sweep(0.0, 0.5, 0.1): print(f"{voltage:.1f} V, {amps:.6g} A")
