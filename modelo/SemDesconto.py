from modelo.Desconto import Desconto
from modelo.Pedido import Pedido


class SemDesconto(Desconto):
    """Nenhum desconto na conta."""

    def __init__(self) -> None:
        super().__init__("Sem desconto")

    def calcular(self, pedido: Pedido) -> float:
        return 0.0