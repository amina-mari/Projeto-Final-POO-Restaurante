from datetime import date

from modelo.Cardapio import Cardapio
from modelo.Mesa import Mesa
from modelo.Pedido import Pedido
from modelo.Conta import Conta
from modelo.Desconto import Desconto
from modelo.ItemPedido import ItemPedido
from modelo.DadosInvalidosError import DadosInvalidosError


class Restaurante():
    def __init__(self, cardapio: Cardapio, quantidade_mesas: int):
        self.cardapio = cardapio
        self.mesas: list[Mesa] = [Mesa(n) for n in range(1, quantidade_mesas + 1)]

    def mesa(self, numero: int) -> Mesa:
        """Mesa pelo número (1..N)."""
        if not 1 <= numero <= len(self.mesas):
            raise DadosInvalidosError(f"A mesa {numero} não existe.")
        return self.mesas[numero - 1]

    def abrir_pedido(self, numero_mesa: int, itens=None) -> Pedido:
        mesa = self.mesa(numero_mesa)
        lista = [(self.cardapio.buscar_item(item)[0], qtd) for item, qtd in (itens or [])]
        return mesa.abrir_pedido(lista)

    def adicionar_item(self, numero_mesa: int, item: ItemPedido, quantidade: int = 1) -> None:
        item_cardapio, _ = self.cardapio.buscar_item(item)
        self._pedido_aberto(numero_mesa).adicionar_item(item_cardapio, quantidade)

    def remover_item(self, numero_mesa: int, item: ItemPedido, quantidade: int = None) -> None:
        self._pedido_aberto(numero_mesa).remover_item(item, quantidade)

    def fechar_conta(self, numero_mesa: int, desconto: Desconto = None) -> Conta:
        return self.mesa(numero_mesa).fechar_conta(desconto)

    def _pedido_aberto(self, numero_mesa: int) -> Pedido:
        mesa = self.mesa(numero_mesa)
        if mesa.livre:
            raise DadosInvalidosError(f"A mesa {numero_mesa} não tem pedido aberto.")
        return mesa.pedido

    # ---- relatório do dia (F6) ----
    def contas_do_dia(self, dia: date = None) -> list[Conta]:
        dia = dia or date.today()
        contas = [c for m in self.mesas for c in m.contas_fechadas if c.fechada_em.date() == dia]
        return sorted(contas, key=lambda c: c.fechada_em)

    def faturamento_por_categoria(self, dia: date = None) -> dict:
        """categoria -> {'bruto', 'desconto', 'liquido'} (sempre com as 3 categorias)."""
        total = {cat: {"bruto": 0.0, "desconto": 0.0, "liquido": 0.0} for cat in Cardapio.CATEGORIAS}
        for conta in self.contas_do_dia(dia):
            for cat, v in conta.faturamento_por_categoria().items():
                for chave in v:
                    total[cat][chave] = round(total[cat][chave] + v[chave], 2)
        return total

    def total_recebido(self, dia: date = None) -> float:
        """Soma dos totais a pagar (já com desconto e taxa de serviço)."""
        return round(sum(c.total for c in self.contas_do_dia(dia)), 2)
