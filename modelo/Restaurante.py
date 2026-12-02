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

    def abrir_pedido(self, mesa: Mesa, itens: list[(ItemPedido, int)]):
        lista_cardapio = []

        for item in itens:
            item_encontrado, indice = self.cardapio.buscar_item(item[0])
            lista_cardapio.append((item_encontrado, item[1]))
        
        pedido = Pedido(lista_cardapio)
        mesa.adicionar_pedido(pedido)

    @property
    def faturamento(self): 
        pedidos_restaurante: list[Pedido] = []
        faturamento_por_categoria = {}
        for mesa in self.mesas:
            pedidos_restaurante += mesa.pedidos
            for conta in mesa.contas_fechadas:
                for item in conta[0]:
                    # itens[item_pedido.nome] = {
                    #     "categoria": item_pedido.__class__,
                    #     "quantidade": itens[item_pedido.nome].quantidade + item_pedido.quantidade,
                    #     "valor": itens[item_pedido.nome].valor + item_pedido.quantidade * item_pedido.valor
                    # }
                    if(item["categoria"] in faturamento_por_categoria.keys()):
                        faturamento_por_categoria[item["categoria"]] += item["valor"]
                    else:
                        faturamento_por_categoria[item["categoria"]] = item["valor"]
                for categoria_valor in faturamento_por_categoria:
                    categoria_valor *= conta[2]
        
        return (pedidos_restaurante, faturamento_por_categoria)
