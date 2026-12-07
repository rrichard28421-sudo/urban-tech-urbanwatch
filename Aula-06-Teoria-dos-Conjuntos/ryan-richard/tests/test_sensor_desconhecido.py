import pytest

from datetime import datetime
from src.models import SensorReading
from src.processor import process_reading
from src.exceptions import SensorDesconhecidoError

SENSORES_HOMOLOGADOS = {"S001", "S002", "S003", "S004"}


def test_sensor_homologado_e_aceito():
    leitura = SensorReading(
        sensor_id="S001",
        zone="Centro",
        value=25.0,
        timestamp=datetime.now()
    )

    resultado = process_reading(leitura, SENSORES_HOMOLOGADOS)

    assert resultado["status"] == "valid"


def test_sensor_desconhecido_gera_erro():
    leitura = SensorReading(
        sensor_id="S999",
        zone="Centro",
        value=25.0,
        timestamp=datetime.now()
    )

    with pytest.raises(SensorDesconhecidoError):
        process_reading(leitura, SENSORES_HOMOLOGADOS)