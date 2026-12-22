from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from record import make_record
print(make_record("2026-01-01T12:00:00Z", 22.5, 45.0))
