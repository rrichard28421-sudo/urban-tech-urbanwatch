import pytest
from datetime import datetime

from src.models import SensorReading
from src.validators import validate_reading
from src.exceptions import PayloadCorrompidoError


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


def test_sensor_id_tipo_invalido():
    reading = SensorReading(
        sensor_id=123,
        zone="Centro",
        value=25.0,
        timestamp=datetime.now()
    )

    with pytest.raises(PayloadCorrompidoError):
        validate_reading(reading)


def test_zona_tipo_invalido():
    reading = SensorReading(
        sensor_id="S01",
        zone=123,
        value=25.0,
        timestamp=datetime.now()
    )

    with pytest.raises(PayloadCorrompidoError):
        validate_reading(reading)


def test_valor_tipo_invalido():
    reading = SensorReading(
        sensor_id="S01",
        zone="Centro",
        value="25",
        timestamp=datetime.now()
    )

    with pytest.raises(PayloadCorrompidoError):
        validate_reading(reading)


def test_valor_booleano_invalido():
    reading = SensorReading(
        sensor_id="S01",
        zone="Centro",
        value=True,
        timestamp=datetime.now()
    )

    with pytest.raises(PayloadCorrompidoError):
        validate_reading(reading)


def test_timestamp_tipo_invalido():
    reading = SensorReading(
        sensor_id="S01",
        zone="Centro",
        value=25.0,
        timestamp="2026-12-05"
    )

    with pytest.raises(PayloadCorrompidoError):
        validate_reading(reading)


def test_payload_nao_e_sensor_reading():
    with pytest.raises(PayloadCorrompidoError):
        validate_reading("payload inválido")