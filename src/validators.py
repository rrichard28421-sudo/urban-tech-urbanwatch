import math
from datetime import datetime

from .models import SensorReading
from .exceptions import PayloadCorrompidoError


def validate_reading(reading: SensorReading) -> bool:
    if not isinstance(reading, SensorReading):
        raise PayloadCorrompidoError(
            "Payload inválido: esperado SensorReading."
        )

    if not isinstance(reading.sensor_id, str):
        raise PayloadCorrompidoError("ID do sensor inválido.")

    if not reading.sensor_id.strip():
        return False

    if not isinstance(reading.zone, str):
        raise PayloadCorrompidoError("Zona inválida.")

    if not reading.zone.strip():
        return False

    if isinstance(reading.value, bool) or not isinstance(
        reading.value, (int, float)
    ):
        raise PayloadCorrompidoError("Valor da leitura inválido.")

    if not math.isfinite(reading.value):
        return False

    if reading.value < 0:
        return False

    if not isinstance(reading.timestamp, datetime):
        raise PayloadCorrompidoError("Timestamp inválido.")

    return True