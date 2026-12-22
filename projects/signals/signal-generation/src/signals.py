from math import floor, pi, sin

def generate(kind: str, frequency: float, sample_rate: float, duration: float) -> list[tuple[float, float]]:
    if kind not in {"sine", "square", "sawtooth"}:
        raise ValueError("kind must be sine, square, or sawtooth")
    if frequency <= 0 or sample_rate <= 0 or duration <= 0 or frequency >= sample_rate:
        raise ValueError("frequency, sample rate, and duration must be positive; frequency must be below sample rate")
    count = int(sample_rate * duration)
    rows = []
    for n in range(count):
        t = n / sample_rate
        phase = (frequency * t) % 1.0
        value = sin(2 * pi * frequency * t) if kind == "sine" else (1.0 if sin(2*pi*frequency*t) >= 0 else -1.0) if kind == "square" else 2 * phase - 1
        rows.append((t, value))
    return rows
