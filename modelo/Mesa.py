from Pedido import Pedido
from Desconto import Desconto

class Mesa(): 
    def __init__(self):
        self.livre = True
        self.pedidos: list[Pedido] = []
        self.desconto: Desconto
        self.contas_fechadas = []
    
    def adicionar_pedido(self, pedido_adicionado: Pedido):
        self.livre = False
            
        for pedido in self.pedidos:
            if(pedido.aberto):
                pedido.adicionar_itens(pedido_adicionado.itens_pedido)
                return
            
        self.pedidos.append(pedido_adicionado)
    
    @property
    def conta_final(self, desconto_atendente: int = 0):
        subtotal = 0
        taxa_servico = 1.1
        bebida = False
        prato = False
        sobremesa = False
        itens = {}

        for pedido in self.pedidos: 
            subtotal += pedido.valor

            for item_pedido in pedido.itens_pedido:
                if(item_pedido.nome in itens.keys()):
                    itens[item_pedido.nome] = {
                        "categoria": item_pedido.__class__,
                        "quantidade": itens[item_pedido.nome].quantidade + item_pedido.quantidade,
                        "valor": itens[item_pedido.nome].valor + item_pedido.quantidade * item_pedido.valor
                    }
                else:
                    itens[item_pedido.nome] = {
                        "categoria": item_pedido.__class__,
                        "quantidade": item_pedido.quantidade,
                        "valor": item_pedido.quantidade * item_pedido.valor
                    }

            if (isinstance(pedido, Prato)):
                prato = True
            if (isinstance(pedido, Sobremesa)):
                sobremesa = True
            if (isinstance(pedido, Bebida)):
                bebida = True
        
        if(desconto_atendente > 0):
            self.desconto = DescontoPercentual(desconto_atendente)

        elif(bebida and prato and sobremesa):
            self.desconto = DescontoCombo()
        
        else:
            self.desconto = SemDesconto()

        subtotal_com_desconto = self.desconto.calcular(subtotal)

        desconto = self.desconto.calcular(1)
        
        total = subtotal_com_desconto * taxa_servico

        self.livre = True

        self.contas_fechadas.append((itens, subtotal, desconto, taxa_servico, total))