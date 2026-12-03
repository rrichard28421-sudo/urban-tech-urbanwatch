from datetime import datetime

from src.models import SensorReading
from src.validators import validate_reading


def test_leitura_valida():
    reading = SensorReading(
        sensor_id="sensor-001",
        zone="norte",
        value=25.5,
        timestamp=datetime.now()
    )

    assert validate_reading(reading) is True


def test_leitura_invalida():
    reading = SensorReading(
        sensor_id="",
        zone="norte",
        value=25.5,
        timestamp=datetime.now()
    )

    assert validate_reading(reading) is False