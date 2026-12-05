from item_pedido import ItemPedido


class Prato(ItemPedido):
    def tempo_preparo_minutos(self):
        return 20
