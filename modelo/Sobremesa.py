from modelo.ItemPedido import ItemPedido


class Sobremesa(ItemPedido):
    def tempo_preparo_minutos(self):
        return 5
