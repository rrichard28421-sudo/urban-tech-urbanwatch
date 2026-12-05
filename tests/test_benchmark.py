import pytest

from src import benchmark
from src.benchmark import (
    auditar_cobertura_ingenua,
    gerar_lote_sintetico,
    medir_tempo,
    medir_memoria,
    executar_benchmark
)

from src.conjuntos import auditar_cobertura


def test_auditorias_produzem_resultados_iguais():
    homologados, reportados = gerar_lote_sintetico(100)

    resultado_ingenuo = auditar_cobertura_ingenua(
        homologados, reportados
    )

    resultado_otimizado = auditar_cobertura(
        homologados, reportados
    )

    assert resultado_ingenuo == resultado_otimizado


def test_gerar_lote_sintetico():
    homologados, reportados = gerar_lote_sintetico(10)

    assert len(homologados) == 10
    assert len(reportados) == 10


def test_gerar_lote_sintetico_vazio():
    homologados, reportados = gerar_lote_sintetico(0)

    assert homologados == set()
    assert reportados == set()


def test_gerar_lote_sintetico_unitario():
    homologados, reportados = gerar_lote_sintetico(1)

    assert len(homologados) == 1
    assert len(reportados) == 1
    assert homologados.isdisjoint(reportados)


def test_auditoria_lote_vazio():
    resultado = auditar_cobertura_ingenua(set(), set())

    assert resultado["sensores_mudos"] == set()
    assert resultado["sensores_intrusos"] == set()


def test_auditoria_sensores_intrusos_e_mudos():
    homologados = {"S1", "S2", "S3"}
    reportados = {"S1", "S3", "S4"}

    resultado = auditar_cobertura_ingenua(
        homologados, reportados
    )

    assert resultado["sensores_mudos"] == {"S2"}
    assert resultado["sensores_intrusos"] == {"S4"}


def test_medicao_de_tempo():
    chamadas = []

    def funcao_teste(homologados, reportados):
        chamadas.append(True)

    resultado = medir_tempo(
        funcao_teste,
        {"S1"},
        {"S1"}
    )

    assert resultado >= 0
    assert len(chamadas) == 3


def test_medicao_de_memoria():
    def funcao_teste(homologados, reportados):
        dados = [0] * 1000
        return dados

    resultado = medir_memoria(
        funcao_teste,
        {"S1"},
        {"S1"}
    )

    assert resultado > 0


def test_executar_benchmark(
    tmp_path, monkeypatch, capsys
):
    pasta_src = tmp_path / "src"
    pasta_src.mkdir()

    monkeypatch.setattr(
        benchmark,
        "__file__",
        str(pasta_src / "benchmark.py")
    )

    def gerar_lote_teste(n):
        return {"S1", "S2"}, {"S1", "X1"}

    def medir_tempo_teste(funcao, homologados, reportados):
        return 0.001

    def medir_memoria_teste(funcao, homologados, reportados):
        return 1.0

    monkeypatch.setattr(
        benchmark,
        "gerar_lote_sintetico",
        gerar_lote_teste
    )

    monkeypatch.setattr(
        benchmark,
        "medir_tempo",
        medir_tempo_teste
    )

    monkeypatch.setattr(
        benchmark,
        "medir_memoria",
        medir_memoria_teste
    )

    executar_benchmark()

    pasta_reports = tmp_path / "reports"

    assert (pasta_reports / "benchmark_big_o.png").exists()
    assert (pasta_reports / "benchmark_profile.txt").exists()

    saida = capsys.readouterr().out

    assert "BENCHMARKING BIG-O" in saida
    assert "Benchmark concluído!" in saida
    assert "Gráfico salvo em:" in saida
    assert "Profiling salvo em:" in saida