from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from rules import evaluate
readings = {"room_temperature_c": 27.0, "light_lux": 120.0}
limits = {"room_temperature_c": (18.0, 26.0), "light_lux": (0.0, 800.0)}
print(evaluate(readings, limits))
