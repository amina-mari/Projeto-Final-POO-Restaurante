from modelo.ItemPedido import ItemPedido
from modelo.ItemNaoEncontradoError import ItemNaoEncontradoError


class Cardapio():
    def __init__(self):
        self.itens_cardapio: list = []

    def incluir_item(self, item: ItemPedido):
        self.itens_cardapio.append(item)

    def editar_item(self, item: ItemPedido, nome: str = "", descricao: str = "", valor: float = -1):
        item_cardapio, indice = self.buscar_item(item)

        if (nome != ""):
            item_cardapio.nome = nome
        if (descricao != ""):
            item_cardapio.descricao = descricao
        if (valor > 0):
            item_cardapio.valor = valor

    def excluir_item(self, item: ItemPedido):
        item_cardapio, indice = self.buscar_item(item)
        self.itens_cardapio.pop(indice)

    def listar_itens(self) -> str:
        lista_string = "Itens Cardápio\n\n"
        itens_por_categoria = {}

        for item in self.itens_cardapio:
            if (item.__class__ in itens_por_categoria.keys()):
                itens_por_categoria[item.__class__].append(item)
            else:
                itens_por_categoria[item.__class__] = []
                itens_por_categoria[item.__class__].append(item)

        for categoria in itens_por_categoria.keys():
            lista_string += "\n" + categoria.__name__ + "\n"

            for item in itens_por_categoria[categoria]:
                lista_string += str(item) + "\n"

        return lista_string

    def buscar_item(self, item_buscado):
        for index, item in enumerate(self.itens_cardapio):
            if (item == item_buscado):
                return (item, index)
        raise ItemNaoEncontradoError(f"O item {item_buscado} não está cadastrado no cardápio")
