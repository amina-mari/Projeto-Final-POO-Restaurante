from modelo.Desconto import Desconto
from modelo.Pedido import Pedido

class DescontoCombo(Desconto):

    def __init__(self) -> None:
        super().__init__("Combo (10%)")

    def calcular(self, pedido: Pedido) -> float:
        return pedido.valor * 0.1