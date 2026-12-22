def collector_current(base_current: float, collector_voltage: float,
                      beta: float, load_ohms: float) -> float:
    if base_current < 0 or collector_voltage < 0 or beta <= 0 or load_ohms <= 0:
        raise ValueError("currents and voltage must be non-negative; beta and load must be positive")
    return min(beta * base_current, collector_voltage / load_ohms)

def curves(base_currents: list[float], collector_voltages: list[float],
           beta: float, load_ohms: float) -> list[tuple[float, float, float]]:
    return [(ib, vce, collector_current(ib, vce, beta, load_ohms))
            for ib in base_currents for vce in collector_voltages]
