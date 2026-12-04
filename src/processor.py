from .models import SensorReading
from .validators import validate_reading
from .conjuntos import auditar_cobertura
def process_reading(reading: SensorReading) -> dict:
    if not validate_reading(reading):
        return {
            "status": "invalid",
            "sensor_id": reading.sensor_id
        }

    return {
        "status": "valid",
        "sensor_id": reading.sensor_id,
        "zone": reading.zone,
        "value": reading.value,
        "timestamp": reading.timestamp
    }
def auditar_rede(homologados: set, reportados: set) -> dict:
    resultado = auditar_cobertura(homologados, reportados)

    return {
        "status": "audited",
        "sensores_mudos": resultado["sensores_mudos"],
        "sensores_intrusos": resultado["sensores_intrusos"]
    }
    
def deduplicar_telemetria(leituras: list[SensorReading]) -> list[SensorReading]:
    resultado = {}

    for leitura in leituras:
        if not validate_reading(leitura):
            continue

        sensor_id = leitura.sensor_id

        if (
            sensor_id not in resultado
            or leitura.timestamp > resultado[sensor_id].timestamp
        ):
            resultado[sensor_id] = leitura

    return list(resultado.values())