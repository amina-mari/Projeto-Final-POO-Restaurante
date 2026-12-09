from modelo.Pedido import Pedido
from modelo.Desconto import Desconto
from modelo.DescontoCombo import DescontoCombo
from modelo.DescontoPercentual import DescontoPercentual
from modelo.SemDesconto import SemDesconto
from modelo.Prato import Prato
from modelo.Bebida import Bebida
from modelo.Sobremesa import Sobremesa
from modelo.PedidoFechadoError import PedidoFechadoError


class Mesa():
    def __init__(self):
        self.livre = True
        self.pedido: Pedido = None
        self.contas_fechadas = []

    def adicionar_pedido(self, novos_itens):
        self.livre = False
        if(self.pedido):    
            if (self.pedido.aberto):
                self.pedido.adicionar_itens(novos_itens)
                return
            else: 
                raise PedidoFechadoError("O pedido se encontra fechado: {self.pedido}")
        else:
            self.pedido = Pedido(novos_itens)
            self.pedido.aberto = True

    def conta_final(self, desconto_atendente: int = 0):
        subtotal = 0
        taxa_servico = 10
        bebida = False
        prato = False
        sobremesa = False
        desconto_conta = None
        itens = {}

        subtotal += self.pedido.valor



        for item in self.pedido.itens_pedido:
            if (item[0].nome in itens.keys()):
                itens[item[0].nome] = {
                    "categoria": item[0].__class__.__name__,
                    "quantidade": itens[item[0].nome]["quantidade"] + item[1],
                    "valor": itens[item[0].nome]["valor"] + item[1] * item[0].valor
                }
            else:
                itens[item[0].nome] = {
                    "categoria": item[0].__class__.__name__,
                    "quantidade": item[1],
                    "valor": item[1] * item[0].valor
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
            desconto_conta = SemDesconto()

        desconto = 0.0
        desconto = desconto_conta.calcular(self.pedido)
        percentual_desconto = desconto/subtotal

        for item in itens:
            itens[item]["valor_com_desconto"] = (itens[item]["valor"] - itens[item]["valor"] * percentual_desconto) + itens[item]["valor"] * taxa_servico/100

        subtotal_com_desconto = subtotal - desconto
        total = subtotal_com_desconto + subtotal_com_desconto * taxa_servico/100

        self.livre = True

        fechamento = (itens, subtotal, desconto, taxa_servico, total)
        self.contas_fechadas.append(fechamento)

        string_fechamento = "Conta"
        string_fechamento += "\nItens do Pedido: \n"

        for item in itens:
            string_fechamento += item + " - Quantidade: " + str(itens[item]["quantidade"]) + " - Valor: " + str(itens[item]["valor"])
            string_fechamento += "\n"
        
        string_fechamento += "\n"
        string_fechamento += "Subtotal: "
        string_fechamento += str(subtotal)

        string_fechamento += "\nDesconto: "
        string_fechamento += str(desconto)

        string_fechamento += "\nTaxa de Serviço: "
        string_fechamento += str(taxa_servico) + "%"

        string_fechamento += "\nTotal: "
        string_fechamento += str(total)

        return string_fechamento
