import json
from math import isfinite

def make_record(timestamp: str, temperature_c: float, humidity_percent: float) -> str:
    if not timestamp.strip():
        raise ValueError("timestamp is required")
    if not isfinite(temperature_c) or not -80 <= temperature_c <= 100:
        raise ValueError("temperature outside configured plausibility range")
    if not isfinite(humidity_percent) or not 0 <= humidity_percent <= 100:
        raise ValueError("humidity must be between 0 and 100")
    return json.dumps({"timestamp": timestamp, "temperature_c": temperature_c,
                       "relative_humidity_percent": humidity_percent}, sort_keys=True)
