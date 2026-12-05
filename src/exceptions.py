class PayloadCorrompidoError(Exception):
    """Erro para payload com estrutura ou dados inválidos."""
    pass


class SensorDesconhecidoError(Exception):
    """Erro para sensor não cadastrado ou não homologado."""
    pass