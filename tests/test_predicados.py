from datetime import datetime

from src.models import SensorReading
from src.predicados import (
    dentro_faixa_operacional,
    todas_na_faixa_operacional,
    existe_leitura_critica,
    verificar_de_morgan_faixa
)


def criar_leitura(valor):
    return SensorReading(
        sensor_id="S01",
        zone="Centro",
        value=valor,
        timestamp=datetime(2026, 12, 4, 10, 0)
    )


def test_leitura_dentro_da_faixa():
    assert dentro_faixa_operacional(
        criar_leitura(25), 0, 50
    ) is True


def test_leitura_no_limite_minimo():
    assert dentro_faixa_operacional(
        criar_leitura(0), 0, 50
    ) is True


def test_leitura_no_limite_maximo():
    assert dentro_faixa_operacional(
        criar_leitura(50), 0, 50
    ) is True


def test_leitura_abaixo_da_faixa():
    assert dentro_faixa_operacional(
        criar_leitura(-5), 0, 50
    ) is False


def test_leitura_acima_da_faixa():
    assert dentro_faixa_operacional(
        criar_leitura(60), 0, 50
    ) is False


def test_todas_na_faixa_operacional():
    leituras = [
        criar_leitura(10),
        criar_leitura(25),
        criar_leitura(45)
    ]

    assert todas_na_faixa_operacional(leituras, 0, 50)


def test_todas_na_faixa_com_leitura_critica():
    leituras = [
        criar_leitura(10),
        criar_leitura(60),
        criar_leitura(45)
    ]

    assert not todas_na_faixa_operacional(leituras, 0, 50)


def test_existe_leitura_critica():
    leituras = [
        criar_leitura(10),
        criar_leitura(60),
        criar_leitura(45)
    ]

    assert existe_leitura_critica(leituras, 0, 50)


def test_nao_existe_leitura_critica():
    leituras = [
        criar_leitura(10),
        criar_leitura(25),
        criar_leitura(45)
    ]

    assert not existe_leitura_critica(leituras, 0, 50)


def test_lote_vazio_todas_na_faixa():
    assert todas_na_faixa_operacional([], 0, 50)


def test_lote_vazio_sem_leitura_critica():
    assert not existe_leitura_critica([], 0, 50)


def test_verificar_de_morgan_faixa():
    leituras = [
        criar_leitura(10),
        criar_leitura(60),
        criar_leitura(45)
    ]

    assert verificar_de_morgan_faixa(leituras, 0, 50)


def test_de_morgan_lote_sem_leitura_critica():
    leituras = [
        criar_leitura(10),
        criar_leitura(25),
        criar_leitura(45)
    ]

    assert verificar_de_morgan_faixa(leituras, 0, 50)