from src.conjuntos import deduplicar

def test_deduplicar():
    assert deduplicar([1, 2, 2, 3]) == [1, 2, 3]

def test_lista_vazia():
    assert deduplicar([]) == []

def test_preserva_ordem():
    assert deduplicar([3, 1, 3, 2]) == [3, 1, 2]