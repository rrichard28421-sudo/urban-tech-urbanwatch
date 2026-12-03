from datetime import datetime

from src.models import SensorReading
from src.processor import process_reading


def test_process_reading_valid():
    reading = SensorReading(
        sensor_id="sensor-001",
        zone="norte",
        value=25.5,
        timestamp=datetime.now()
    )

    result = process_reading(reading)

    assert result["status"] == "valid"
    assert result["sensor_id"] == "sensor-001"
def test_process_reading_invalid():
    reading = SensorReading(
        sensor_id="sensor-002",
        zone="norte",
        value=-1,
        timestamp=datetime.now()
    )

    result = process_reading(reading)

    assert result["status"] == "invalid"
    assert result["sensor_id"] == "sensor-002"