from .models import SensorReading


def validate_reading(reading: SensorReading) -> bool:
    if not reading.sensor_id:
        return False

    if not reading.zone:
        return False

    if reading.value < 0:
        return False

    return True
