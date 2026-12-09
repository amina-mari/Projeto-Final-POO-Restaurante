from modelo.ItemPedido import ItemPedido


class Prato(ItemPedido):
    def __init__(self, nome, valor, descricao=""):
        self.super().__init__(nome, valor, descricao)

    def tempo_preparo_minutos(self):
        return 20
