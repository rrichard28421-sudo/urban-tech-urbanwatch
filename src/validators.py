from .models import SensorReading
import math


def validate_reading(reading: SensorReading) -> bool:
    if not reading.sensor_id or not reading.sensor_id.strip():
        return False

    if not reading.zone or not reading.zone.strip():
        return False

    if not math.isfinite(reading.value):
        return False

    if reading.value < 0:
        return False

    return True