def deduplicar(itens: list) -> list:
    """Remove itens duplicados, preservando a ordem."""
    resultado = []

    for item in itens:
        if item not in resultado:
            resultado.append(item)

    return resultado