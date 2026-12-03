from datetime import datetime
from src.models import SensorReading


def test_criar_sensor_reading():
    leitura = SensorReading(
        sensor_id="S01",
        zone="Centro",
        value=25.5,
        timestamp=datetime(2026, 12, 2)
    )

    assert leitura.sensor_id == "S01"
    assert leitura.zone == "Centro"
    assert leitura.value == 25.5
    assert leitura.timestamp == datetime(2026, 12, 2)


def test_sensor_reading_igualdade():
    data = datetime(2026, 12, 2)

    leitura1 = SensorReading("S01", "Centro", 25.5, data)
    leitura2 = SensorReading("S01", "Centro", 25.5, data)

    assert leitura1 == leitura2