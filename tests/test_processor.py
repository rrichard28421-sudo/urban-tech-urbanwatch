from datetime import datetime

from src.models import SensorReading
from src.processor import process_reading, auditar_rede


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
def test_auditar_rede():
    homologados = {"S1", "S2", "S3"}
    reportados = {"S1", "S3", "S4"}

    resultado = auditar_rede(homologados, reportados)

    assert resultado["status"] == "audited"
    assert resultado["sensores_mudos"] == {"S2"}
    assert resultado["sensores_intrusos"] == {"S4"}
    from src.processor import auditar_rede


def test_auditar_rede():
    homologados = {"S1", "S2"}
    reportados = {"S2", "S3"}

    resultado = auditar_rede(homologados, reportados)

    assert resultado["status"] == "audited"
    assert resultado["sensores_mudos"] == {"S1"}
    assert resultado["sensores_intrusos"] == {"S3"}