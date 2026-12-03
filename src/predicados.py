from .models import SensorReading
from .validators import validate_reading


def leitura_valida(reading: SensorReading) -> bool:
    """Verifica se uma leitura atende aos critérios de validade."""
    return validate_reading(reading)


def todas_validas(readings: list[SensorReading]) -> bool:
    """Verifica se todas as leituras são válidas."""
    return all(leitura_valida(r) for r in readings)


def existe_invalida(readings: list[SensorReading]) -> bool:
    """Verifica se existe pelo menos uma leitura inválida."""
    return any(not leitura_valida(r) for r in readings)


def verificar_de_morgan(readings: list[SensorReading]) -> bool:
    """Verifica a equivalência da Lei de De Morgan."""
    return (not todas_validas(readings)) == existe_invalida(readings)
    