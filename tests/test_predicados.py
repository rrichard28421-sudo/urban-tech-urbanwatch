from src import predicados


def test_leitura_valida(monkeypatch):
    leitura = object()

    monkeypatch.setattr(
        predicados,
        "validate_reading",
        lambda r: True
    )

    assert predicados.leitura_valida(leitura) is True


def test_todas_validas(monkeypatch):
    leituras = [object(), object()]

    monkeypatch.setattr(
        predicados,
        "validate_reading",
        lambda r: True
    )

    assert predicados.todas_validas(leituras) is True


def test_todas_validas_com_invalida(monkeypatch):
    leituras = [object(), object()]

    monkeypatch.setattr(
        predicados,
        "validate_reading",
        lambda r: r is leituras[0]
    )

    assert predicados.todas_validas(leituras) is False


def test_existe_invalida(monkeypatch):
    leituras = [object(), object()]

    monkeypatch.setattr(
        predicados,
        "validate_reading",
        lambda r: r is leituras[0]
    )

    assert predicados.existe_invalida(leituras) is True