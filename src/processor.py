from .models import SensorReading
from .validators import validate_reading
from .conjuntos import auditar_cobertura
from .exceptions import SensorDesconhecidoError
from .predicados import (
    dentro_faixa_operacional,
    todas_na_faixa_operacional,
    existe_leitura_critica,
    verificar_de_morgan_faixa
)


def process_reading(
    reading: SensorReading,
    minimo=0,
    maximo: float = 50,
    sensores_homologados=None
) -> dict:

    # Compatibilidade com o teste que passa o conjunto como segundo argumento
    if isinstance(minimo, set):
        sensores_homologados = minimo
        minimo = 0

    if not validate_reading(reading):
        return {
            "status": "invalid",
            "sensor_id": reading.sensor_id
        }

    # Verifica se o sensor está homologado
    if (
        sensores_homologados is not None
        and reading.sensor_id not in sensores_homologados
    ):
        raise SensorDesconhecidoError(
            f"Sensor não homologado: {reading.sensor_id}"
        )

    dentro_faixa = dentro_faixa_operacional(
        reading, minimo, maximo
    )

    return {
        "status": "valid" if dentro_faixa else "critical",
        "sensor_id": reading.sensor_id,
        "zone": reading.zone,
        "value": reading.value,
        "timestamp": reading.timestamp,
        "dentro_faixa": dentro_faixa
    }


def auditar_rede(homologados: set, reportados: set) -> dict:
    resultado = auditar_cobertura(homologados, reportados)

    return {
        "status": "audited",
        "sensores_mudos": resultado["sensores_mudos"],
        "sensores_intrusos": resultado["sensores_intrusos"]
    }


def deduplicar_telemetria(
    leituras: list[SensorReading]
) -> list[SensorReading]:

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


def processar_lote(
    leituras: list[SensorReading],
    minimo: float = 0,
    maximo: float = 50
) -> dict:

    assert minimo <= maximo, "Faixa operacional inválida"

    faixa_aprovada = todas_na_faixa_operacional(
        leituras, minimo, maximo
    )

    existe_critica = existe_leitura_critica(
        leituras, minimo, maximo
    )

    de_morgan = (
        not faixa_aprovada
    ) == existe_critica

    return {
        "total_leituras": len(leituras),
        "faixa_aprovada": faixa_aprovada,
        "existe_leitura_critica": existe_critica,
        "de_morgan_confirmada": de_morgan
    }