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
        self.pedido: Pedido  = None
        self.contas_fechadas = []

    def adicionar_pedido(self, pedido_adicionado: Pedido):
        self.livre = False
        if (self.pedido.aberto):
            self.pedido.adicionar_itens(pedido_adicionado.itens_pedido)
            return

    def conta_final(self, desconto_atendente: int = 0):
        subtotal = 0
        taxa_servico = 1.1
        bebida = False
        prato = False
        sobremesa = False
        desconto_conta = None
        itens = {}


        subtotal += self.pedido.valor

        for item in self.pedido.itens_pedido:
            if (item[0].nome in itens.keys()):
                itens[item[0].nome] = {
                    "categoria": item[0].__class__,
                    "quantidade": itens[item[0].nome]["quantidade"] + item[1],
                    "valor": itens[item[0].nome]["valor"] + item[1] * item[0].valor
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
            desconto_conta = DescontoPercentual(desconto_atendente)
        elif (bebida and prato and sobremesa):
            desconto_conta = DescontoCombo()
        else:
            desconto_conta = None

        desconto = 0.0
        if (desconto_conta is not None):
            desconto += desconto_conta.calcular(self.pedido)

        subtotal_com_desconto = subtotal - desconto
        total = subtotal_com_desconto * taxa_servico

        self.livre = True

        fechamento = (itens, subtotal, desconto, taxa_servico, total)
        self.contas_fechadas.append(fechamento)
        return fechamento
