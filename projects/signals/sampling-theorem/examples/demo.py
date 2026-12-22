from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from sampling import sample_sine
for rate in (20, 100):
    samples, valid = sample_sine(10, rate, 1)
    print(f"fs={rate} Hz: {len(samples)} samples; Nyquist condition met={valid}")
