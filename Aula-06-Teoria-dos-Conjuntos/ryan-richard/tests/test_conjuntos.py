from datetime import datetime
from src.models import SensorReading
from src.conjuntos import (
    deduplicar,
    auditar_cobertura,
    deduplicar_telemetria
)


def test_deduplicar():
    assert deduplicar([1, 2, 2, 3]) == [1, 2, 3]


def test_lista_vazia():
    assert deduplicar([]) == []


def test_preserva_ordem():
    assert deduplicar([3, 1, 3, 2]) == [3, 1, 2]


def test_lista_sem_duplicados():
    assert deduplicar([1, 2, 3]) == [1, 2, 3]


def test_duplicados_consecutivos():
    assert deduplicar([1, 1, 1, 2, 2]) == [1, 2]
def test_auditar_cobertura():
    homologados = {"S1", "S2", "S3"}
    reportados = {"S1", "S3", "S4"}

    resultado = auditar_cobertura(homologados, reportados)

    assert resultado["sensores_mudos"] == {"S2"}
    assert resultado["sensores_intrusos"] == {"S4"}
def test_deduplicar_telemetria():
    leituras = [
        SensorReading("S01", "Centro", 25.0, datetime(2026, 12, 1, 10, 0)),
        SensorReading("S02", "Norte", 28.0, datetime(2026, 12, 1, 10, 5)),
        SensorReading("S01", "Centro", 26.0, datetime(2026, 12, 1, 11, 0)),
    ]

    resultado = deduplicar_telemetria(leituras)

    assert len(resultado) == 2

    sensor_s01 = next(
        leitura for leitura in resultado
        if leitura.sensor_id == "S01"
    )

    assert sensor_s01.value == 26.0
    assert sensor_s01.timestamp == datetime(2026, 12, 1, 11, 0)


def test_deduplicar_telemetria_lista_vazia():
    assert deduplicar_telemetria([]) == []