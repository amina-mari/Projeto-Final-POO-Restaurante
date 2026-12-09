from datetime import datetime

from modelo.Pedido import Pedido
from modelo.Desconto import Desconto
from modelo.Conta import Conta
from modelo.MesaOcupadaError import MesaOcupadaError
from modelo.PedidoVazioError import PedidoVazioError


class Mesa():
    """Mesa do restaurante. Associa-se a no máximo um pedido aberto por vez."""

    def __init__(self, numero: int = 0):
        self.numero = numero
        self.pedido: Pedido = None          # pedido aberto (None = mesa livre)
        self.contas_fechadas: list[Conta] = []

    @property
    def livre(self) -> bool:
        return self.pedido is None

    def abrir_pedido(self, itens=None) -> Pedido:
        if not self.livre:
            raise MesaOcupadaError(f"A mesa {self.numero} já possui um pedido aberto.")
        self.pedido = Pedido(itens)
        return self.pedido

    def fechar_conta(self, desconto: Desconto = None) -> Conta:
        """Fecha o pedido aberto, gera a conta e libera a mesa."""
        if self.livre:
            raise PedidoVazioError(f"A mesa {self.numero} não tem pedido aberto.")
        conta = Conta(self.numero, self.pedido, desconto)   # valida o desconto antes de fechar
        self.pedido.fechar_pedido()                          # PedidoVazioError se não há itens
        self.contas_fechadas.append(conta)
        self.pedido = None
        return conta
