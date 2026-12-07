from src.app import main


def test_main(capsys):
    main()

    resultado = capsys.readouterr().out

    assert "URBANTECH - SISTEMA URBANWATCH" in resultado
    assert "PROCESSAMENTO INDIVIDUAL" in resultado
    assert "DEDUPLICAÇÃO DE TELEMETRIA" in resultado
    assert "AUDITORIA DA REDE" in resultado
    assert "ANÁLISE RF03" in resultado
    assert "PROCESSAMENTO FINALIZADO" in resultado