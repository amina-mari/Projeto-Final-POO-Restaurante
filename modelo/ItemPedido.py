from abc import ABC, abstractmethod

from modelo.DadosInvalidosError import DadosInvalidosError


class ItemPedido(ABC):
    """Item do cardápio (abstrato). Subclasses: Prato, Bebida e Sobremesa."""

    def __init__(self, nome, valor, descricao=""):
        self.nome = nome
        self.valor = valor
        self.descricao = descricao

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise DadosInvalidosError("O nome do item é obrigatório.")
        self._nome = valor.strip()

    @property
    def valor(self) -> float:
        return self._valor

    @valor.setter
    def valor(self, valor: float) -> None:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)) or valor <= 0:
            raise DadosInvalidosError("O valor do item deve ser um número maior que zero.")
        self._valor = float(valor)

    @property
    def descricao(self) -> str:
        return self._descricao

    @descricao.setter
    def descricao(self, valor: str) -> None:
        self._descricao = (valor or "").strip()

    @property
    def categoria(self) -> str:
        return type(self).__name__

    @abstractmethod
    def tempo_preparo_minutos(self):
        pass

    def __str__(self):
        return f"{self.nome} - R$ {self.valor:.2f} ({self.tempo_preparo_minutos()} min)"

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, ItemPedido):
            return NotImplemented
        return (self.nome == outro.nome)

    __hash__ = None
