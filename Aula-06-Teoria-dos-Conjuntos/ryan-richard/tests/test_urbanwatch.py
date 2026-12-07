from src.models import PayloadCorrompidoError, SensorDesconhecidoError
import pytest
from datetime import datetime
from src.models import SensorReading


def test_criar_sensor_reading():
    leitura = SensorReading(
        sensor_id="S01",
        zone="Centro",
        value=25.5,
        timestamp=datetime(2026, 12, 2)
    )

    assert leitura.sensor_id == "S01"
    assert leitura.zone == "Centro"
    assert leitura.value == 25.5
    assert leitura.timestamp == datetime(2026, 12, 2)


def test_sensor_reading_igualdade():
    data = datetime(2026, 12, 2)

    leitura1 = SensorReading("S01", "Centro", 25.5, data)
    leitura2 = SensorReading("S01", "Centro", 25.5, data)

    assert leitura1 == leitura2

from datetime import datetime
from src.models import SensorReading
from src.conjuntos import (
    deduplicar,
    auditar_cobertura,
    deduplicar_telemetria
)


def test_deduplicar():
    assert deduplicar([1, 2, 2, 3]) == [1, 2, 3]


def test_lista_vazia():
    assert deduplicar([]) == []


def test_preserva_ordem():
    assert deduplicar([3, 1, 3, 2]) == [3, 1, 2]


def test_lista_sem_duplicados():
    assert deduplicar([1, 2, 3]) == [1, 2, 3]


def test_duplicados_consecutivos():
    assert deduplicar([1, 1, 1, 2, 2]) == [1, 2]
def test_auditar_cobertura():
    homologados = {"S1", "S2", "S3"}
    reportados = {"S1", "S3", "S4"}

    resultado = auditar_cobertura(homologados, reportados)

    assert resultado["sensores_mudos"] == {"S2"}
    assert resultado["sensores_intrusos"] == {"S4"}
def test_deduplicar_telemetria():
    leituras = [
        SensorReading("S01", "Centro", 25.0, datetime(2026, 12, 1, 10, 0)),
        SensorReading("S02", "Norte", 28.0, datetime(2026, 12, 1, 10, 5)),
        SensorReading("S01", "Centro", 26.0, datetime(2026, 12, 1, 11, 0)),
    ]

    resultado = deduplicar_telemetria(leituras)

    assert len(resultado) == 2

    sensor_s01 = next(
        leitura for leitura in resultado
        if leitura.sensor_id == "S01"
    )

    assert sensor_s01.value == 26.0
    assert sensor_s01.timestamp == datetime(2026, 12, 1, 11, 0)


def test_deduplicar_telemetria_lista_vazia():
    assert deduplicar_telemetria([]) == []

from datetime import datetime

from src.models import SensorReading
from src.predicados import (
    leitura_valida,
    todas_validas,
    existe_invalida,
    dentro_faixa_operacional,
    todas_na_faixa_operacional,
    existe_leitura_critica,
    verificar_de_morgan,
    verificar_de_morgan_faixa,
)


def criar_leitura(valor):
    return SensorReading(
        sensor_id="S01",
        zone="Centro",
        value=valor,
        timestamp=datetime(2026, 12, 4, 10, 0)
    )


def test_leitura_valida():
    assert leitura_valida(criar_leitura(25)) is True


def test_todas_validas():
    leituras = [criar_leitura(10), criar_leitura(25)]
    assert todas_validas(leituras) is True


def test_existe_invalida():
    leituras = [criar_leitura(10), criar_leitura(-5)]
    assert existe_invalida(leituras) is True


def test_todas_validas_com_leitura_invalida():
    leituras = [criar_leitura(10), criar_leitura(-5)]
    assert todas_validas(leituras) is False


def test_nao_existe_leitura_invalida():
    leituras = [criar_leitura(10), criar_leitura(25)]
    assert existe_invalida(leituras) is False


def test_verificar_de_morgan():
    leituras = [criar_leitura(10), criar_leitura(-5)]
    assert verificar_de_morgan(leituras) is True


def test_verificar_de_morgan_sem_invalidas():
    leituras = [criar_leitura(10), criar_leitura(25)]
    assert verificar_de_morgan(leituras) is True


def test_dentro_da_faixa_operacional():
    assert dentro_faixa_operacional(criar_leitura(25), 0, 50) is True


def test_leitura_no_limite_minimo():
    assert dentro_faixa_operacional(criar_leitura(0), 0, 50) is True


def test_leitura_no_limite_maximo():
    assert dentro_faixa_operacional(criar_leitura(50), 0, 50) is True


def test_leitura_abaixo_da_faixa():
    assert dentro_faixa_operacional(criar_leitura(-5), 0, 50) is False


def test_leitura_acima_da_faixa():
    assert dentro_faixa_operacional(criar_leitura(60), 0, 50) is False


def test_todas_na_faixa_operacional():
    leituras = [criar_leitura(10), criar_leitura(25), criar_leitura(45)]
    assert todas_na_faixa_operacional(leituras, 0, 50)


def test_todas_na_faixa_com_leitura_critica():
    leituras = [criar_leitura(10), criar_leitura(60), criar_leitura(45)]
    assert not todas_na_faixa_operacional(leituras, 0, 50)


def test_existe_leitura_critica():
    leituras = [criar_leitura(10), criar_leitura(60), criar_leitura(45)]
    assert existe_leitura_critica(leituras, 0, 50)


def test_nao_existe_leitura_critica():
    leituras = [criar_leitura(10), criar_leitura(25), criar_leitura(45)]
    assert not existe_leitura_critica(leituras, 0, 50)


def test_lote_vazio_todas_na_faixa():
    assert todas_na_faixa_operacional([], 0, 50)


def test_lote_vazio_sem_leitura_critica():
    assert not existe_leitura_critica([], 0, 50)


def test_verificar_de_morgan_faixa():
    leituras = [criar_leitura(10), criar_leitura(60), criar_leitura(45)]
    assert verificar_de_morgan_faixa(leituras, 0, 50)


def test_de_morgan_faixa_sem_leitura_critica():
    leituras = [criar_leitura(10), criar_leitura(25), criar_leitura(45)]
    assert verificar_de_morgan_faixa(leituras, 0, 50)


def test_lote_vazio_de_morgan_faixa():
    assert verificar_de_morgan_faixa([], 0, 50)
    import pytest

from src.models import (
    SensorReading,
    validate_reading,
    PayloadCorrompidoError,
)


def test_leitura_valida_model():
    reading = SensorReading(
        sensor_id="S01",
        zone="norte",
        value=25.5,
        timestamp=datetime.now()
    )
    assert validate_reading(reading) is True


def test_leitura_invalida_model():
    reading = SensorReading(
        sensor_id="S01",
        zone="norte",
        value=-5.0,
        timestamp=datetime.now()
    )
    assert validate_reading(reading) is False


def test_leitura_sensor_id_vazio_model():
    reading = SensorReading(
        sensor_id="",
        zone="norte",
        value=25.5,
        timestamp=datetime.now()
    )
    assert validate_reading(reading) is False


def test_leitura_zona_vazia_model():
    reading = SensorReading(
        sensor_id="S01",
        zone="   ",
        value=25.0,
        timestamp=datetime.now()
    )
    assert validate_reading(reading) is False


def test_leitura_valor_nan_model():
    reading = SensorReading(
        sensor_id="S01",
        zone="Centro",
        value=float("nan"),
        timestamp=datetime.now()
    )
    assert validate_reading(reading) is False


def test_sensor_id_tipo_invalido_model():
    reading = SensorReading(
        sensor_id=123,
        zone="Centro",
        value=25.0,
        timestamp=datetime.now()
    )
    with pytest.raises(PayloadCorrompidoError):
        validate_reading(reading)


def test_zona_tipo_invalido_model():
    reading = SensorReading(
        sensor_id="S01",
        zone=123,
        value=25.0,
        timestamp=datetime.now()
    )
    with pytest.raises(PayloadCorrompidoError):
        validate_reading(reading)


def test_valor_tipo_invalido_model():
    reading = SensorReading(
        sensor_id="S01",
        zone="Centro",
        value="25",
        timestamp=datetime.now()
    )
    with pytest.raises(PayloadCorrompidoError):
        validate_reading(reading)


def test_valor_booleano_invalido_model():
    reading = SensorReading(
        sensor_id="S01",
        zone="Centro",
        value=True,
        timestamp=datetime.now()
    )
    with pytest.raises(PayloadCorrompidoError):
        validate_reading(reading)


def test_timestamp_tipo_invalido_model():
    reading = SensorReading(
        sensor_id="S01",
        zone="Centro",
        value=25.0,
        timestamp="2026-12-05"
    )
    with pytest.raises(PayloadCorrompidoError):
        validate_reading(reading)


def test_payload_nao_e_sensor_reading_model():
    with pytest.raises(PayloadCorrompidoError):
        validate_reading("payload inválido")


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