from cmath import exp, pi

def dft(samples: list[float]) -> list[complex]:
    n = len(samples)
    if n == 0:
        return []
    return [sum(value * exp(-2j * pi * k * index / n) for index, value in enumerate(samples)) for k in range(n)]

def magnitudes(samples: list[float]) -> list[float]:
    return [abs(value) for value in dft(samples)]
