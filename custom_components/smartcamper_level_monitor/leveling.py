"""Pure geometry for estimated wheel lift; not a ramp safety controller."""
from math import isfinite, radians, tan

def wheel_lifts(pitch: float, roll: float, wheelbase_cm: float, track_cm: float, rear_track_cm: float | None = None) -> dict[str, float]:
    """Positive pitch = front high; positive roll = right high.

    Assumes a rigid planar vehicle with centered axles.
    """
    rear_track_cm = track_cm if rear_track_cm is None else rear_track_cm
    if not all(isfinite(v) for v in (pitch, roll, wheelbase_cm, track_cm, rear_track_cm)):
        raise ValueError("Non-finite input")
    if wheelbase_cm <= 0 or track_cm <= 0 or rear_track_cm <= 0 or abs(pitch) >= 45 or abs(roll) >= 45:
        raise ValueError("Invalid geometry or excessive tilt")
    front = wheelbase_cm * tan(radians(pitch))
    right = track_cm * tan(radians(roll))
    rear_right = rear_track_cm * tan(radians(roll))
    heights = {"FL": front - right / 2, "FR": front + right / 2, "RL": -rear_right / 2, "RR": rear_right / 2}
    highest = max(heights.values())
    return {wheel: highest - height for wheel, height in heights.items()}
