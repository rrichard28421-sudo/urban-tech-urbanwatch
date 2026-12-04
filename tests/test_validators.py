from datetime import datetime

from src.models import SensorReading
from src.validators import validate_reading


def test_leitura_valida():
    reading = SensorReading(
        sensor_id="S01",
        zone="norte",
        value=25.5,
        timestamp=datetime.now()
    )

    assert validate_reading(reading) is True


def test_leitura_invalida():
    reading = SensorReading(
        sensor_id="S01",
        zone="norte",
        value=-5.0,
        timestamp=datetime.now()
    )

    assert validate_reading(reading) is False


def test_leitura_sensor_id_vazio():
    reading = SensorReading(
        sensor_id="",
        zone="norte",
        value=25.5,
        timestamp=datetime.now()
    )

    assert validate_reading(reading) is False


def test_leitura_zona_vazia():
    reading = SensorReading(
        sensor_id="S01",
        zone="   ",
        value=25.0,
        timestamp=datetime.now()
    )

    assert validate_reading(reading) is False


def test_leitura_valor_nan():
    reading = SensorReading(
        sensor_id="S01",
        zone="Centro",
        value=float("nan"),
        timestamp=datetime.now()
    )

    assert validate_reading(reading) is False