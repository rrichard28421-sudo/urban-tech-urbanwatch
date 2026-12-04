def deduplicar(items: list) -> list:
    """Remove itens duplicados, preservando a ordem."""
    resultado = []

    for item in items:
        if item not in resultado:
            resultado.append(item)

    return resultado


def auditar_cobertura(homologados: set, reportados: set) -> dict:
    """Audita a cobertura da rede."""

    sensores_mudos = homologados - reportados
    sensores_intrusos = reportados - homologados

    return {
        "sensores_mudos": sensores_mudos,
        "sensores_intrusos": sensores_intrusos
    }