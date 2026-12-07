from datetime import datetime

from src.models import SensorReading
from src.conjuntos import auditar_cobertura, deduplicar_telemetria
from src.predicados import todas_na_faixa_operacional


def main():
    print("=" * 50)
    print("URBANTECH - SISTEMA URBANWATCH")
    print("RF06 - EMISSÃO DE LAUDO")
    print("=" * 50)

    # Lote determinístico
    leituras = [
        SensorReading(
            sensor_id="S001",
            zone="Centro",
            value=20,
            timestamp=datetime(2026, 12, 4, 10, 0)
        ),
        SensorReading(
            sensor_id="S001",
            zone="Centro",
            value=25,
            timestamp=datetime(2026, 12, 4, 11, 0)
        ),
        SensorReading(
            sensor_id="S002",
            zone="Norte",
            value=30,
            timestamp=datetime(2026, 12, 4, 10, 30)
        ),
    ]

    homologados = {"S001", "S002", "S003"}

    # RF01 - Deduplicação
    print("\nDEDUPLICAÇÃO DE TELEMETRIA")
    print("-" * 50)

    unicas = deduplicar_telemetria(leituras)

    print(f"Recebidas: {len(leituras)}")
    print(f"Únicas: {len(unicas)}")

    # RF02 - Auditoria de cobertura
    print("\nAUDITORIA DE COBERTURA - RF02")
    print("-" * 50)

    reportados = {leitura.sensor_id for leitura in unicas}

    resultado = auditar_cobertura(homologados, reportados)

    mudos = resultado["sensores_mudos"]
    intrusos = resultado["sensores_intrusos"]

    print(f"Sensores mudos (H - R): {sorted(mudos)}")
    print(f"Sensores intrusos (R - H): {sorted(intrusos)}")

    # RF03 - Integridade do lote
    print("\nANÁLISE RF03")
    print("-" * 50)

    lote_valido = todas_na_faixa_operacional(unicas, 0, 50)

    print(f"Lote dentro da faixa operacional: {lote_valido}")

    # RF06 - Veredito determinístico
    print("\n" + "=" * 50)
    print("LAUDO DE AUDITORIA - RF06")
    print("=" * 50)

    aprovado = lote_valido and not intrusos

    print(f"RF03 aprovado: {lote_valido}")
    print(f"RF02 sem intrusos: {not intrusos}")

    if aprovado:
        print("LAUDO: APROVADO")
        print("DECISÃO: Lote apto para consumo pela UrbanTech.")
    else:
        print("LAUDO: REPROVADO")
        print("DECISÃO: Lote não apto para consumo pela UrbanTech.")

    print("=" * 50)
    print("FIM DO LAUDO")
    print("=" * 50)
    print("\nPROCESSAMENTO FINALIZADO")


if __name__ == "__main__":
    main()