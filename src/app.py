from datetime import datetime

from src.models import SensorReading, validate_reading
from src.conjuntos import (
    auditar_cobertura,
    deduplicar_telemetria,
)
from src.predicados import (
    dentro_faixa_operacional,
    todas_na_faixa_operacional,
    existe_leitura_critica,
    verificar_de_morgan_faixa,
)


def process_reading(reading: SensorReading) -> dict:
    """Processa individualmente uma leitura de sensor."""

    valida = validate_reading(reading)

    if not valida:
        return {
            "status": "invalid",
            "sensor_id": reading.sensor_id,
        }

    dentro_faixa = dentro_faixa_operacional(reading, 0, 50)

    return {
        "status": "valid" if dentro_faixa else "critical",
        "sensor_id": reading.sensor_id,
        "dentro_faixa": dentro_faixa,
    }


def auditar_rede(homologados: set, reportados: set) -> dict:
    """Audita a cobertura da rede de sensores."""

    resultado = auditar_cobertura(homologados, reportados)

    return {
        "status": "audited",
        "sensores_mudos": resultado["sensores_mudos"],
        "sensores_intrusos": resultado["sensores_intrusos"],
    }


def processar_lote(
    leituras: list[SensorReading],
    minimo: float = 0,
    maximo: float = 50
) -> dict:
    """Executa a análise RF03 sobre um lote de leituras."""

    assert minimo <= maximo, "Faixa operacional inválida."

    faixa_aprovada = todas_na_faixa_operacional(
        leituras, minimo, maximo
    )

    leitura_critica = existe_leitura_critica(
        leituras, minimo, maximo
    )

    de_morgan = verificar_de_morgan_faixa(
        leituras, minimo, maximo
    )

    return {
        "total_leituras": len(leituras),
        "faixa_aprovada": faixa_aprovada,
        "existe_leitura_critica": leitura_critica,
        "de_morgan_confirmada": de_morgan,
    }


def emitir_laudo(
    relatorio: dict,
    leituras: list[SensorReading],
    minimo: float = 0,
    maximo: float = 50
) -> None:
    """Emite laudo determinístico de aprovação ou reprovação."""

    aprovado = (
        relatorio["faixa_aprovada"]
        and not relatorio["existe_leitura_critica"]
        and relatorio["de_morgan_confirmada"]
    )

    print("\n" + "=" * 50)
    print("          LAUDO DE AUDITORIA URBANWATCH")
    print("=" * 50)

    print(f"Leituras analisadas: {len(leituras)}")
    print(f"Faixa operacional: {minimo} a {maximo}")

    print("\nRESULTADO DO LOTE:")

    if aprovado:
        print("STATUS: APROVADO")
        print("DECISAO: Lote apto para consumo pela UrbanTech.")
    else:
        print("STATUS: REPROVADO")
        print("DECISAO: Lote nao apto para consumo pela UrbanTech.")

    print("\nVERIFICACOES:")

    print(
        "Faixa operacional: "
        + ("APROVADA" if relatorio["faixa_aprovada"] else "REPROVADA")
    )

    print(
        "Leitura critica: "
        + ("SIM" if relatorio["existe_leitura_critica"] else "NAO")
    )

    print(
        "Lei de De Morgan: "
        + (
            "CONFIRMADA"
            if relatorio["de_morgan_confirmada"]
            else "NAO CONFIRMADA"
        )
    )

    criticas = [
        leitura
        for leitura in leituras
        if leitura.value < minimo or leitura.value > maximo
    ]

    if criticas:
        print("\nLEITURAS FORA DA FAIXA:")
        for leitura in criticas:
            print(f"- Sensor {leitura.sensor_id}: {leitura.value}")

    print("\n" + "=" * 50)
    print("          FIM DO LAUDO")
    print("=" * 50)


def main():
    print("=" * 50)
    print("       URBANTECH - SISTEMA URBANWATCH")
    print("              RF03 - AUDITORIA")
    print("=" * 50)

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

    print("\n[1] PROCESSAMENTO INDIVIDUAL")

    for leitura in leituras:
        print(process_reading(leitura))

    print("\n[2] DEDUPLICAÇÃO DE TELEMETRIA")

    leituras_unicas = deduplicar_telemetria(leituras)

    print(f"Leituras recebidas: {len(leituras)}")
    print(f"Leituras únicas: {len(leituras_unicas)}")

    print("\n[3] AUDITORIA DA REDE")

    homologados = {"S001", "S002", "S003", "S004"}
    reportados = {"S001", "S002", "S005"}

    print(auditar_rede(homologados, reportados))

    print("\n[4] ANÁLISE RF03")

    relatorio = processar_lote(
        leituras_unicas,
        minimo=0,
        maximo=50
    )

    print(f"Total de leituras: {relatorio['total_leituras']}")
    print(f"Todas na faixa: {relatorio['faixa_aprovada']}")

    print(
        f"Existe leitura crítica: "
        f"{relatorio['existe_leitura_critica']}"
    )

    print(
        f"Lei de De Morgan confirmada: "
        f"{relatorio['de_morgan_confirmada']}"
    )

    print("\n[5] EMISSÃO DO LAUDO RF06")

    emitir_laudo(
        relatorio,
        leituras_unicas,
        minimo=0,
        maximo=50
    )

    print("\nPROCESSAMENTO FINALIZADO")


if __name__ == "__main__":
    main()