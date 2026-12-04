from .models import SensorReading


def deduplicar(items: list) -> list:
    """Remove itens duplicados, preservando a ordem."""
    resultado = []

    for item in items:
        if item not in resultado:
            resultado.append(item)

    return resultado


def auditar_cobertura(homologados: set, reportados: set) -> dict:
    """Audita a cobertura da rede."""

    sensores_mudos = homologados - reportados
    sensores_intrusos = reportados - homologados

    return {
        "sensores_mudos": sensores_mudos,
        "sensores_intrusos": sensores_intrusos
    }


def deduplicar_telemetria(
    leituras: list[SensorReading]
) -> list[SensorReading]:
    """
    Mantém a leitura mais recente de cada sensor.
    Complexidade temporal: O(N).
    """

    sensores = {}

    for leitura in leituras:
        sensor_id = leitura.sensor_id

        if (
            sensor_id not in sensores
            or leitura.timestamp > sensores[sensor_id].timestamp
        ):
            sensores[sensor_id] = leitura

    return list(sensores.values())