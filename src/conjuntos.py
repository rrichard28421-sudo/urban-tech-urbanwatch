def deduplicar(itens):
    resultado = []

    for item in itens:
        if item not in resultado:
            resultado.append(item)

    return resultado