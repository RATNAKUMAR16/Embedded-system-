from math import sin, tau

def sample_sine(signal_frequency: float, sampling_frequency: float, duration: float) -> tuple[list[tuple[float, float]], bool]:
    if signal_frequency <= 0 or sampling_frequency <= 0 or duration <= 0:
        raise ValueError("frequencies and duration must be positive")
    count = int(sampling_frequency * duration)
    samples = [(n / sampling_frequency, sin(tau * signal_frequency * n / sampling_frequency)) for n in range(count)]
    return samples, sampling_frequency > 2 * signal_frequency
