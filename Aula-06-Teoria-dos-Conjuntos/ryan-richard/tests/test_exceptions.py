import pytest

from src.exceptions import (
    PayloadCorrompidoError,
    SensorDesconhecidoError
)


def test_payload_corrompido_error_existe():
    erro = PayloadCorrompidoError("Payload inválido.")

    assert isinstance(erro, Exception)
    assert str(erro) == "Payload inválido."


def test_sensor_desconhecido_error_existe():
    erro = SensorDesconhecidoError("Sensor não cadastrado.")

    assert isinstance(erro, Exception)
    assert str(erro) == "Sensor não cadastrado."


def test_payload_corrompido_error_pode_ser_lancada():
    with pytest.raises(PayloadCorrompidoError):
        raise PayloadCorrompidoError("Payload inválido.")


def test_sensor_desconhecido_error_pode_ser_lancada():
    with pytest.raises(SensorDesconhecidoError):
        raise SensorDesconhecidoError("Sensor desconhecido.")
    