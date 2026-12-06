from dataclasses import dataclass
from datetime import datetime
import math


class PayloadCorrompidoError(Exception):
    """Erro para payload com estrutura ou dados inválidos."""
    pass


class SensorDesconhecidoError(Exception):
    """Erro para sensor não cadastrado ou não homologado."""
    pass


@dataclass(frozen=True)
class LeituraSensor:
    sensor_id: str
    zone: str
    value: float
    timestamp: datetime


# Compatibilidade com o nome utilizado nos testes antigos.
SensorReading = LeituraSensor


def validate_reading(reading: LeituraSensor) -> bool:
    """Valida a estrutura e os dados de uma leitura."""

    if not isinstance(reading, LeituraSensor):
        raise PayloadCorrompidoError(
            "Payload inválido: esperado LeituraSensor."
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