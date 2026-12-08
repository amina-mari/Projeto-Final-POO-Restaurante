from __future__ import annotations
from typing import TYPE_CHECKING
from modelo.Desconto import Desconto

if TYPE_CHECKING:
    from modelo.Pedido import Pedido

class DescontoCombo(Desconto):
    """10% sobre o subtotal se o pedido tem ao menos 1 prato, 1 bebida e 1 sobremesa."""

    PERCENTUAL: float = 0.10
    CATEGORIAS_EXIGIDAS: frozenset[str] = frozenset({"Prato", "Bebida", "Sobremesa"})

    def __init__(self) -> None:
        super().__init__("Combo (10%)")

    def calcular(self, pedido: Pedido) -> float:
        categorias = {item.categoria for item, _ in pedido.itens_pedido}
        if self.CATEGORIAS_EXIGIDAS <= categorias:
            return round(pedido.valor * self.PERCENTUAL, 2)
        return 0.0