def non_inverting_output(vin: float, feedback_ohms: float, ground_ohms: float,
                         vmin: float, vmax: float) -> tuple[float, float]:
    if feedback_ohms <= 0 or ground_ohms <= 0 or vmin >= vmax:
        raise ValueError("resistances must be positive and vmin must be less than vmax")
    gain = 1.0 + feedback_ohms / ground_ohms
    output = max(vmin, min(vmax, gain * vin))
    return gain, output
