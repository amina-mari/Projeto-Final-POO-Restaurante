from modelo.Cardapio import Cardapio
from modelo.Mesa import Mesa
from modelo.ItemPedido import ItemPedido
from modelo.Pedido import Pedido

class Restaurante():
    def __init__(self, cardapio: Cardapio, quantidade_mesas):
        self.cardapio = cardapio
        self.mesas: list[Mesa] = []
        for x in range(quantidade_mesas):
            self.mesas.append(Mesa())

    def abrir_pedido(self, numeroMesa: int, itens: list[tuple[ItemPedido, int]]):
        lista_cardapio = []

        for item in itens:
            item_encontrado, indice = self.cardapio.buscar_item(item[0])
            lista_cardapio.append((item_encontrado, item[1]))
        
        self.mesas[numeroMesa].adicionar_pedido(lista_cardapio)

    @property
    def faturamento(self): 
        pedidos_restaurante: list[Pedido] = []
        faturamento_por_categoria = {}
        for mesa in self.mesas:
            pedidos_restaurante.append(mesa.pedido)
            for conta in mesa.contas_fechadas:
                for item in conta[0]:
                    if(item["categoria"] in faturamento_por_categoria.keys()):
                        faturamento_por_categoria[item["categoria"]] += item["valor"]
                    else:
                        faturamento_por_categoria[item["categoria"]] = item["valor"]
                for categoria_valor in faturamento_por_categoria:
                    categoria_valor *= conta[2]
        
        return (pedidos_restaurante, faturamento_por_categoria)
