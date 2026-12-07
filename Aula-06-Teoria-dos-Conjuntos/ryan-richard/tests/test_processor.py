from datetime import datetime

import pytest

from src.models import SensorReading
from src.processor import (
    process_reading,
    auditar_rede,
    deduplicar_telemetria,
    processar_lote,
)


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
    homologados = {"S1", "S2"}
    reportados = {"S2", "S3"}

    resultado = auditar_rede(homologados, reportados)

    assert resultado["status"] == "audited"
    assert resultado["sensores_mudos"] == {"S1"}
    assert resultado["sensores_intrusos"] == {"S3"}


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

    sensor_s1 = next(
        r for r in resultado if r.sensor_id == "S1"
    )

    assert sensor_s1.value == 25
    assert sensor_s1.timestamp == datetime(2026, 12, 4, 11, 0)


def test_process_reading_critico():
    reading = SensorReading(
        sensor_id="S003",
        zone="norte",
        value=60,
        timestamp=datetime.now()
    )

    resultado = process_reading(reading)

    assert resultado["status"] == "critical"
    assert resultado["dentro_faixa"] is False


def test_deduplicar_ignora_leitura_invalida():
    leituras = [
        SensorReading(
            sensor_id="S1",
            zone="norte",
            value=-5,
            timestamp=datetime(2026, 12, 4, 10, 0)
        ),
        SensorReading(
            sensor_id="S2",
            zone="sul",
            value=25,
            timestamp=datetime(2026, 12, 4, 11, 0)
        )
    ]

    resultado = deduplicar_telemetria(leituras)

    assert len(resultado) == 1
    assert resultado[0].sensor_id == "S2"


def test_processar_lote_aprovado():
    leituras = [
        SensorReading(
            sensor_id="S1",
            zone="norte",
            value=20,
            timestamp=datetime.now()
        ),
        SensorReading(
            sensor_id="S2",
            zone="sul",
            value=30,
            timestamp=datetime.now()
        )
    ]

    resultado = processar_lote(leituras)

    assert resultado["total_leituras"] == 2
    assert resultado["faixa_aprovada"] is True
    assert resultado["existe_leitura_critica"] is False
    assert resultado["de_morgan_confirmada"] is True


def test_processar_lote_com_leitura_critica():
    leituras = [
        SensorReading(
            sensor_id="S1",
            zone="norte",
            value=20,
            timestamp=datetime.now()
        ),
        SensorReading(
            sensor_id="S2",
            zone="sul",
            value=60,
            timestamp=datetime.now()
        )
    ]

    resultado = processar_lote(leituras)

    assert resultado["total_leituras"] == 2
    assert resultado["faixa_aprovada"] is False
    assert resultado["existe_leitura_critica"] is True
    assert resultado["de_morgan_confirmada"] is True


def test_processar_lote_vazio():
    resultado = processar_lote([])

    assert resultado["total_leituras"] == 0
    assert resultado["faixa_aprovada"] is True
    assert resultado["existe_leitura_critica"] is False
    assert resultado["de_morgan_confirmada"] is True


def test_processar_lote_faixa_invalida():
    with pytest.raises(AssertionError):
        processar_lote([], minimo=50, maximo=0)