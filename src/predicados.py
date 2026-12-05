from .models import SensorReading
from .validators import validate_reading


def leitura_valida(reading: SensorReading) -> bool:
    """Verifica se uma leitura atende aos critérios básicos."""
    return validate_reading(reading)


def todas_validas(readings: list[SensorReading]) -> bool:
    """Verifica se todas as leituras são válidas."""
    assert isinstance(readings, list), "As leituras devem estar em uma lista."
    return all(leitura_valida(r) for r in readings)


def existe_invalida(readings: list[SensorReading]) -> bool:
    """Verifica se existe pelo menos uma leitura inválida."""
    assert isinstance(readings, list), "As leituras devem estar em uma lista."
    return any(not leitura_valida(r) for r in readings)


def dentro_faixa_operacional(
    reading: SensorReading,
    minimo: float,
    maximo: float
) -> bool:
    """Verifica se a leitura está dentro da faixa operacional."""
    assert isinstance(reading, SensorReading), "Leitura inválida."
    assert minimo <= maximo, "Faixa operacional inválida"
    return minimo <= reading.value <= maximo


def todas_na_faixa_operacional(
    readings: list[SensorReading],
    minimo: float,
    maximo: float
) -> bool:
    """Verifica se todas as leituras estão na faixa operacional."""
    assert isinstance(readings, list), "As leituras devem estar em uma lista."
    assert minimo <= maximo, "Faixa operacional inválida"

    return all(
        dentro_faixa_operacional(r, minimo, maximo)
        for r in readings
    )


def existe_leitura_critica(
    readings: list[SensorReading],
    minimo: float,
    maximo: float
) -> bool:
    """Verifica se existe alguma leitura fora da faixa."""
    assert isinstance(readings, list), "As leituras devem estar em uma lista."
    assert minimo <= maximo, "Faixa operacional inválida"

    return any(
        not dentro_faixa_operacional(r, minimo, maximo)
        for r in readings
    )


def verificar_de_morgan(readings: list[SensorReading]) -> bool:
    """Verifica a Lei de De Morgan na validação básica."""
    return (
        not todas_validas(readings)
    ) == existe_invalida(readings)


def verificar_de_morgan_faixa(
    readings: list[SensorReading],
    minimo: float,
    maximo: float
) -> bool:
    """Verifica a Lei de De Morgan na faixa operacional."""
    return (
        not todas_na_faixa_operacional(readings, minimo, maximo)
    ) == existe_leitura_critica(readings, minimo, maximo)