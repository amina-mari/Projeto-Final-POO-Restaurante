from __future__ import annotations
from typing import TYPE_CHECKING
from modelo.Desconto import Desconto

if TYPE_CHECKING:
    from modelo.Pedido import Pedido


class SemDesconto(Desconto):
    """Nenhum desconto na conta."""

    def __init__(self) -> None:
        super().__init__("Sem desconto")

    def calcular(self, pedido: Pedido) -> float:
        return 0.0