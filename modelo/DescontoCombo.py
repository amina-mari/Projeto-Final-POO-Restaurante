from modelo.Desconto import Desconto
from modelo.DescontoInvalidoError import DescontoInvalidoError
from modelo.Pedido import Pedido
from modelo.dinheiro import arredondar


class DescontoCombo(Desconto):
    """10% sobre o subtotal quando há ao menos 1 prato, 1 bebida e 1 sobremesa."""

    def __init__(self) -> None:
        super().__init__("Combo (10%)")

    def calcular(self, pedido: Pedido) -> float:
        if not pedido.tem_combo:
            raise DescontoInvalidoError(
                "O combo exige ao menos 1 prato, 1 bebida e 1 sobremesa no pedido.")
        return arredondar(pedido.valor * 0.10)
