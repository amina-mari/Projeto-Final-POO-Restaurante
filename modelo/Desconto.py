from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from modelo.Pedido import Pedido

class Desconto(ABC):
    """Regra de desconto aplicada à conta de um pedido."""

    def __init__(self, descricao: str) -> None:
        self._descricao: str = descricao

    @property
    def descricao(self) -> str:
        return self._descricao

    @abstractmethod
    def calcular(self, pedido: Pedido) -> float:
        """Retorna o valor do desconto em reais (não o total com desconto)."""

    def __str__(self) -> str:
        return self._descricao