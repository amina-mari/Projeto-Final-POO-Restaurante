from abc import ABC, abstractmethod


class ItemPedido(ABC):
    def __init__(self, nome, valor, descricao=""):
        self.nome = nome
        self.valor = valor
        self.descricao = descricao

    @abstractmethod
    def tempo_preparo_minutos(self):
        pass

    def __str__(self):
        return f"{self.nome} - R$ {self.valor:.2f} ({self.tempo_preparo_minutos()} min)"
    
    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, ItemPedido):
            return NotImplemented
        return (self.nome == outro.nome)
