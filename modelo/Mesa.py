from modelo.Pedido import Pedido
from modelo.Desconto import Desconto
from modelo.DescontoCombo import DescontoCombo
from modelo.DescontoPercentual import DescontoPercentual
from modelo.Prato import Prato
from modelo.Bebida import Bebida
from modelo.Sobremesa import Sobremesa


class Mesa():
    def __init__(self):
        self.livre = True
        self.pedidos: list[Pedido] = []
        self.desconto: Desconto = None
        self.contas_fechadas = []

    def adicionar_pedido(self, pedido_adicionado: Pedido):
        self.livre = False

        for pedido in self.pedidos:
            if (pedido.aberto):
                pedido.adicionar_itens(pedido_adicionado.itens_pedido)
                return

        self.pedidos.append(pedido_adicionado)

    def conta_final(self, desconto_atendente: int = 0):
        subtotal = 0
        taxa_servico = 1.1
        bebida = False
        prato = False
        sobremesa = False
        itens = {}

        for pedido in self.pedidos:
            subtotal += pedido.valor

            for item, quantidade in pedido.itens_pedido:
                if (item.nome in itens.keys()):
                    itens[item.nome] = {
                        "categoria": item.__class__,
                        "quantidade": itens[item.nome]["quantidade"] + quantidade,
                        "valor": itens[item.nome]["valor"] + quantidade * item.valor
                    }
                else:
                    itens[item.nome] = {
                        "categoria": item.__class__,
                        "quantidade": quantidade,
                        "valor": quantidade * item.valor
                    }

                if (isinstance(item, Prato)):
                    prato = True
                if (isinstance(item, Sobremesa)):
                    sobremesa = True
                if (isinstance(item, Bebida)):
                    bebida = True

        if (desconto_atendente > 0):
            self.desconto = DescontoPercentual(desconto_atendente)
        elif (bebida and prato and sobremesa):
            self.desconto = DescontoCombo()
        else:
            self.desconto = None

        desconto = 0.0
        if (self.desconto is not None):
            for pedido in self.pedidos:
                desconto += self.desconto.calcular(pedido)

        subtotal_com_desconto = subtotal - desconto
        total = subtotal_com_desconto * taxa_servico

        self.livre = True
        self.pedidos = []

        fechamento = (itens, subtotal, desconto, taxa_servico, total)
        self.contas_fechadas.append(fechamento)
        return fechamento
