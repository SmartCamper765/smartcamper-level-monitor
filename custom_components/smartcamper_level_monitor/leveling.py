"""Pure geometry for estimated wheel lift; not a ramp safety controller."""
from math import isfinite, radians, tan

def wheel_lifts(pitch: float, roll: float, wheelbase_cm: float, track_cm: float) -> dict[str, float]:
    """Positive pitch = front high; positive roll = right high.

    Assumes equal front/rear track and a rigid planar vehicle.
    """
    if not all(isfinite(v) for v in (pitch, roll, wheelbase_cm, track_cm)):
        raise ValueError("Non-finite input")
    if wheelbase_cm <= 0 or track_cm <= 0 or abs(pitch) >= 45 or abs(roll) >= 45:
        raise ValueError("Invalid geometry or excessive tilt")
    front = wheelbase_cm * tan(radians(pitch))
    right = track_cm * tan(radians(roll))
    heights = {"FL": front, "FR": front + right, "RL": 0.0, "RR": right}
    highest = max(heights.values())
    return {wheel: highest - height for wheel, height in heights.items()}
