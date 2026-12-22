import csv
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from signals import generate
with open("signal.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f); writer.writerow(["time_s", "amplitude"]); writer.writerows(generate("sine", 5, 100, 1))
print("Wrote 100 sine samples to signal.csv")
