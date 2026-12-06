"""Compatibilidade com os módulos e testes antigos."""

from .app import (
    process_reading as _process_reading,
    auditar_rede,
    processar_lote,
)

from .conjuntos import deduplicar_telemetria
from .exceptions import SensorDesconhecidoError


def process_reading(
    reading,
    sensores_homologados=None,
    homologados=None
):
    """Processa leitura e verifica homologação quando informada."""

    cadastro = (
        sensores_homologados
        if sensores_homologados is not None
        else homologados
    )

    if cadastro is not None and reading.sensor_id not in cadastro:
        raise SensorDesconhecidoError(
            f"Sensor desconhecido: {reading.sensor_id}"
        )

    return _process_reading(reading)


__all__ = [
    "process_reading",
    "auditar_rede",
    "deduplicar_telemetria",
    "processar_lote",
]
