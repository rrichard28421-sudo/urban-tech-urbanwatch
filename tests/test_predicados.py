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