from modelo.ItemPedido import ItemPedido
from modelo.Prato import Prato
from modelo.Bebida import Bebida
from modelo.Sobremesa import Sobremesa
from modelo.ItemNaoEncontradoError import ItemNaoEncontradoError
from modelo.DadosInvalidosError import DadosInvalidosError


class Cardapio():
    CATEGORIAS = {"Prato": Prato, "Bebida": Bebida, "Sobremesa": Sobremesa}

    def __init__(self):
        self.itens_cardapio: list = []

    @classmethod
    def criar_item(cls, categoria: str, nome: str, valor: float, descricao: str = "") -> ItemPedido:
        """Fábrica: cria o item da subclasse correspondente à categoria."""
        if categoria not in cls.CATEGORIAS:
            raise DadosInvalidosError(f"Categoria inválida: {categoria!r}.")
        return cls.CATEGORIAS[categoria](nome, valor, descricao)

    def _verificar_duplicado(self, nome: str, ignorar: ItemPedido = None) -> None:
        for item in self.itens_cardapio:
            if item is not ignorar and item.nome.casefold() == nome.strip().casefold():
                raise DadosInvalidosError(f"Já existe um item chamado '{item.nome}' no cardápio.")

    def incluir_item(self, item: ItemPedido):
        self._verificar_duplicado(item.nome)
        self.itens_cardapio.append(item)

    def editar_item(self, item: ItemPedido, nome: str = None, descricao: str = None,
                    valor: float = None, categoria: str = None) -> ItemPedido:
        """Edita o item e devolve o item resultante.

        Se a categoria mudar, o objeto é substituído por uma instância da nova
        subclasse (a categoria define o tempo de preparo), na mesma posição.
        """
        item_cardapio, indice = self.buscar_item(item)

        novo_nome = item_cardapio.nome if nome is None else nome
        novo_valor = item_cardapio.valor if valor is None else valor
        nova_desc = item_cardapio.descricao if descricao is None else descricao
        nova_cat = item_cardapio.categoria if categoria is None else categoria

        # valida tudo antes de alterar (edição atômica)
        self._verificar_duplicado(novo_nome, ignorar=item_cardapio)
        candidato = self.criar_item(nova_cat, novo_nome, novo_valor, nova_desc)

        if nova_cat == item_cardapio.categoria:
            item_cardapio.nome = candidato.nome
            item_cardapio.valor = candidato.valor
            item_cardapio.descricao = candidato.descricao
            return item_cardapio

        self.itens_cardapio[indice] = candidato
        return candidato

    def excluir_item(self, item: ItemPedido):
        item_cardapio, indice = self.buscar_item(item)
        self.itens_cardapio.pop(indice)

    def itens_por_categoria(self) -> dict:
        """Itens agrupados por categoria, na ordem Prato, Bebida, Sobremesa."""
        return {nome: [i for i in self.itens_cardapio if i.categoria == nome]
                for nome in self.CATEGORIAS}

    def listar_itens(self) -> str:
        lista_string = "Itens Cardápio\n"
        for categoria, itens in self.itens_por_categoria().items():
            if not itens:
                continue
            lista_string += "\n" + categoria + "\n"
            for item in itens:
                lista_string += str(item) + "\n"
        return lista_string

    def buscar_item(self, item_buscado):
        for index, item in enumerate(self.itens_cardapio):
            if (item is item_buscado or item == item_buscado):
                return (item, index)
        raise ItemNaoEncontradoError(f"O item {item_buscado} não está cadastrado no cardápio")
