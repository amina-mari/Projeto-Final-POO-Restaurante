from Cardapio import Cardapio
from Mesa import Mesa
from ItemPedido import ItemPedido
from Pedido import Pedido

class Restaurante():
    def __init__(self, cardapio: Cardapio, quantidade_mesas):
        self.cardapio = cardapio
        self.mesas: list[Mesa] = []
        for x in range(quantidade_mesas):
            self.mesas.append(Mesa())

    def abrir_pedido(mesa: Mesa, itens: list[ItemPedido]):
        lista_cardapio = []

        for item in itens:
            item_encontrado, indice = self.cardapio.buscar_item(item)
            lista_cardapio.append(item_encontrado)
        
        pedido = Pedido(lista_cardapio)
        mesa.adicionar_pedido(pedido)

    @property
    def faturamento(): ...
