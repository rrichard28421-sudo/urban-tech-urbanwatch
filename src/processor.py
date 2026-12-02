from .models import SensorReading
from .validators import validate_reading

def process_reading(reading: SensorReading) -> dict:
    if not validate_reading(reading):
        return {
            "status": "invalid",
            "sensor_id": reading.sensor_id
        }

    return {
        "status": "valid",
        "sensor_id": reading.sensor_id,
        "zone": reading.zone,
        "value": reading.value,
        "timestamp": reading.timestamp
    }
