from datetime import datetime

from .models import SensorReading
from .processor import (
    process_reading,
    auditar_rede,
    deduplicar_telemetria,
    processar_lote
)


def main():
    print("=" * 50)
    print("       URBANTECH - SISTEMA URBANWATCH")
    print("              RF03 - AUDITORIA")
    print("=" * 50)

    # Criando leituras dos sensores
    leituras = [
        SensorReading(
            sensor_id="S001",
            zone="Centro",
            value=25.5,
            timestamp=datetime.fromisoformat("2026-12-04T10:00:00")
        ),
        SensorReading(
            sensor_id="S002",
            zone="Norte",
            value=55.0,
            timestamp=datetime.fromisoformat("2026-12-04T10:05:00")
        ),
        SensorReading(
            sensor_id="S003",
            zone="Sul",
            value=30.0,
            timestamp=datetime.fromisoformat("2026-12-04T10:10:00")
        )
    ]

    # Processamento individual
    print("\n[1] PROCESSAMENTO INDIVIDUAL")

    for leitura in leituras:
        resultado = process_reading(leitura)
        print(resultado)

    # Deduplicação
    print("\n[2] DEDUPLICAÇÃO DE TELEMETRIA")

    leituras_unicas = deduplicar_telemetria(leituras)

    print(f"Leituras recebidas: {len(leituras)}")
    print(f"Leituras únicas: {len(leituras_unicas)}")

    # Auditoria da rede
    print("\n[3] AUDITORIA DA REDE")

    homologados = {"S001", "S002", "S003", "S004"}
    reportados = {"S001", "S002", "S005"}

    auditoria = auditar_rede(homologados, reportados)

    print(auditoria)

    # Processamento do lote
    print("\n[4] ANÁLISE RF03")

    relatorio = processar_lote(
        leituras_unicas,
        minimo=0,
        maximo=50
    )

    print(f"Total de leituras: {relatorio['total_leituras']}")
    print(f"Todas na faixa: {relatorio['faixa_aprovada']}")
    print(f"Existe leitura crítica: {relatorio['existe_leitura_critica']}")
    print(f"Lei de De Morgan confirmada: {relatorio['de_morgan_confirmada']}")

    print("\n" + "=" * 50)
    print("       PROCESSAMENTO FINALIZADO")
    print("=" * 50)


if __name__ == "__main__":
    main()