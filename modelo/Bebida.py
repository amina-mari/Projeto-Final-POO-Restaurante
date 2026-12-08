from modelo.ItemPedido import ItemPedido


class Bebida(ItemPedido):
    def tempo_preparo_minutos(self):
        return 3
