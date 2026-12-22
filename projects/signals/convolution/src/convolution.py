def convolve(x: list[float], h: list[float]) -> list[float]:
    if not x or not h:
        return []
    out = [0.0] * (len(x) + len(h) - 1)
    for i, xv in enumerate(x):
        for j, hv in enumerate(h):
            out[i + j] += xv * hv
    return out
