from src.conjuntos import deduplicar, auditar_cobertura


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