"""RVS01 live codec, adapted from Libell (MIT, copyright 2026 moggleif).

See LICENSES/libell-MIT.txt and https://github.com/moggleif/libell/blob/main/src/sensor/xparkleProtocol.ts.
"""
from dataclasses import dataclass

SERVICE_UUID = "0000fff0-0000-1000-8000-00805f9b34fb"
LIVE_UUID = "0000fff2-0000-1000-8000-00805f9b34fb"

@dataclass(frozen=True)
class Reading:
    pitch: float
    roll: float
    battery: int

def parse_live(data: bytes) -> Reading | None:
    """Decode a reading; reject malformed flags, angles and battery values."""
    if len(data) < 7 or data[0] not in (0, 1) or data[3] not in (0, 1):
        return None
    pitch = int.from_bytes(data[1:3], "big") / 100
    roll = int.from_bytes(data[4:6], "big") / 100
    if pitch > 90 or roll > 90 or data[6] > 100:
        return None
    return Reading(pitch if data[0] else -pitch, roll if data[3] else -roll, data[6])
