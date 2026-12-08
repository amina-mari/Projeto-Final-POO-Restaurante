from __future__ import annotations

from typing import TYPE_CHECKING

from modelo.Desconto import Desconto
from modelo.DescontoInvalidoError import DescontoInvalidoError

if TYPE_CHECKING:
    from modelo.Pedido import Pedido


class DescontoPercentual(Desconto):
    """Cupom percentual informado pelo atendente (ex.: 15 = 15%)."""

    def __init__(self, percentual: float) -> None:
        super().__init__("Cupom percentual")
        self.percentual = percentual  # passa pelo setter, que valida

    @property
    def percentual(self) -> float:
        return self._percentual

    @percentual.setter
    def percentual(self, valor: float) -> None:
        if not 0 <= valor <= 100:
            raise DescontoInvalidoError("O percentual deve estar entre 0 e 100.")
        self._percentual: float = float(valor)

    def calcular(self, pedido: Pedido) -> float:
        return round(pedido.valor * self._percentual / 100, 2)

    def __str__(self) -> str:
        return f"Cupom percentual ({self._percentual:g}%)"