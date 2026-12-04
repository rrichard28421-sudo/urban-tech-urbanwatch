from datetime import datetime

from src.models import SensorReading
from src.processor import process_reading, auditar_rede, deduplicar_telemetria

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

    
    from src.processor import auditar_rede


def test_auditar_rede():
    homologados = {"S1", "S2"}
    reportados = {"S2", "S3"}

    resultado = auditar_rede(homologados, reportados)
def test_deduplicar_telemetria():
    leituras = [
        SensorReading(
            sensor_id="S1",
            zone="norte",
            value=20,
            timestamp=datetime(2026, 12, 4, 10, 0)
        ),
        SensorReading(
            sensor_id="S1",
            zone="norte",
            value=25,
            timestamp=datetime(2026, 12, 4, 11, 0)
        ),
        SensorReading(
            sensor_id="S2",
            zone="sul",
            value=30,
            timestamp=datetime(2026, 12, 4, 10, 0)
        )
    ]

    resultado = deduplicar_telemetria(leituras)

    assert len(resultado) == 2

    sensor_s1 = next(r for r in resultado if r.sensor_id == "S1")

    assert sensor_s1.value == 25
    assert sensor_s1.timestamp == datetime(2026, 12, 4, 11, 0)
  