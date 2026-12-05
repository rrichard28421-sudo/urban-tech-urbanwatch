"""
RF05 - Benchmarking Big-O
Comparação entre auditoria ingênua O(N²)
e auditoria otimizada O(N).
"""

import time
import tracemalloc
import cProfile
import pstats

from pathlib import Path
import matplotlib.pyplot as plt

from .conjuntos import auditar_cobertura


def auditar_cobertura_ingenua(
    homologados: set,
    reportados: set
) -> dict:
    """
    Auditoria usando buscas lineares aninhadas.
    Complexidade temporal: O(N²).
    """

    sensores_mudos = set()
    sensores_intrusos = set()

    for sensor in homologados:
        encontrado = False

        for reportado in reportados:
            if sensor == reportado:
                encontrado = True
                break

        if not encontrado:
            sensores_mudos.add(sensor)

    for sensor in reportados:
        encontrado = False

        for homologado in homologados:
            if sensor == homologado:
                encontrado = True
                break

        if not encontrado:
            sensores_intrusos.add(sensor)

    return {
        "sensores_mudos": sensores_mudos,
        "sensores_intrusos": sensores_intrusos
    }


def gerar_lote_sintetico(n: int) -> tuple:
    """Gera conjuntos sintéticos de sensores."""

    homologados = {
        f"S{i:06d}" for i in range(n)
    }

    quantidade = int(n * 0.8)

    reportados = {
        f"S{i:06d}" for i in range(quantidade)
    }

    intrusos = {
        f"X{i:06d}" for i in range(n - quantidade)
    }

    reportados.update(intrusos)

    return homologados, reportados


def medir_tempo(funcao, homologados, reportados):
    """Mede o tempo médio de execução."""

    tempos = []

    for _ in range(3):
        inicio = time.perf_counter()

        funcao(homologados, reportados)

        fim = time.perf_counter()

        tempos.append(fim - inicio)

    return sum(tempos) / len(tempos)


def medir_memoria(funcao, homologados, reportados):
    """Mede o pico de memória utilizado."""

    tracemalloc.start()

    funcao(homologados, reportados)

    _, pico = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    return pico / 1024


def executar_benchmark():
    """Executa a comparação entre os algoritmos."""

    tamanhos = [100, 300, 600, 1000, 1500]

    tempos_ingenuos = []
    tempos_otimizados = []

    memorias_ingenuas = []
    memorias_otimizadas = []

    print("\n===== RF05 - BENCHMARKING BIG-O =====")

    for n in tamanhos:
        homologados, reportados = gerar_lote_sintetico(n)

        resultado_ingenuo = auditar_cobertura_ingenua(
            homologados, reportados
        )

        resultado_otimizado = auditar_cobertura(
            homologados, reportados
        )

        assert resultado_ingenuo == resultado_otimizado

        tempo_ingenuo = medir_tempo(
            auditar_cobertura_ingenua,
            homologados,
            reportados
        )

        tempo_otimizado = medir_tempo(
            auditar_cobertura,
            homologados,
            reportados
        )

        memoria_ingenua = medir_memoria(
            auditar_cobertura_ingenua,
            homologados,
            reportados
        )

        memoria_otimizada = medir_memoria(
            auditar_cobertura,
            homologados,
            reportados
        )

        tempos_ingenuos.append(tempo_ingenuo)
        tempos_otimizados.append(tempo_otimizado)

        memorias_ingenuas.append(memoria_ingenua)
        memorias_otimizadas.append(memoria_otimizada)

        print(f"\nSensores: {n}")
        print(f"Ingênuo: {tempo_ingenuo:.6f} segundos")
        print(f"Otimizado: {tempo_otimizado:.6f} segundos")
        print(f"Memória ingênua: {memoria_ingenua:.2f} KB")
        print(f"Memória otimizada: {memoria_otimizada:.2f} KB")

    # Profiling com cProfile no maior lote
    homologados, reportados = gerar_lote_sintetico(
        tamanhos[-1]
    )

    profiler = cProfile.Profile()

    profiler.enable()
    auditar_cobertura_ingenua(homologados, reportados)
    profiler.disable()

    raiz = Path(__file__).resolve().parent.parent
    pasta_reports = raiz / "reports"
    pasta_reports.mkdir(parents=True, exist_ok=True)

    arquivo_profile = pasta_reports / "benchmark_profile.txt"

    with arquivo_profile.open("w", encoding="utf-8") as arquivo:
        estatisticas = pstats.Stats(profiler, stream=arquivo)
        estatisticas.sort_stats("cumulative")
        estatisticas.print_stats()

    # Geração do gráfico
    fig, eixos = plt.subplots(1, 2, figsize=(12, 5))

    eixos[0].plot(
        tamanhos,
        tempos_ingenuos,
        marker="o",
        label="Ingênuo O(N²)"
    )

    eixos[0].plot(
        tamanhos,
        tempos_otimizados,
        marker="o",
        label="Otimizado O(N)"
    )

    eixos[0].set_title("Tempo de execução")
    eixos[0].set_xlabel("Quantidade de sensores")
    eixos[0].set_ylabel("Tempo (segundos)")
    eixos[0].legend()
    eixos[0].grid(True)

    eixos[1].plot(
        tamanhos,
        memorias_ingenuas,
        marker="o",
        label="Ingênuo"
    )

    eixos[1].plot(
        tamanhos,
        memorias_otimizadas,
        marker="o",
        label="Otimizado"
    )

    eixos[1].set_title("Consumo de memória")
    eixos[1].set_xlabel("Quantidade de sensores")
    eixos[1].set_ylabel("Memória (KB)")
    eixos[1].legend()
    eixos[1].grid(True)

    fig.tight_layout()

    caminho_grafico = pasta_reports / "benchmark_big_o.png"

    fig.savefig(caminho_grafico, dpi=150)
    plt.close(fig)

    print("\nBenchmark concluído!")
    print(f"Gráfico salvo em: {caminho_grafico}")
    print(f"Profiling salvo em: {arquivo_profile}")


if __name__ == "__main__":
    executar_benchmark()