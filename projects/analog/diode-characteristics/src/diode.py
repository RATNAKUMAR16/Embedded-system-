from math import exp

def current(voltage: float, saturation_current: float = 1e-12,
            ideality: float = 1.0, thermal_voltage: float = 0.02585) -> float:
    if saturation_current <= 0 or ideality <= 0 or thermal_voltage <= 0:
        raise ValueError("model parameters must be positive")
    exponent = voltage / (ideality * thermal_voltage)
    if exponent > 700:
        raise ValueError("voltage exceeds safe exponential range")
    return saturation_current * (exp(exponent) - 1.0)

def sweep(start: float, stop: float, step: float) -> list[tuple[float, float]]:
    if step <= 0 or stop < start:
        raise ValueError("step must be positive and stop must not precede start")
    count = int((stop - start) / step + 1e-9)
    return [(round(start + i * step, 10), current(start + i * step)) for i in range(count + 1)]
