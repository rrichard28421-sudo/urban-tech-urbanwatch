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