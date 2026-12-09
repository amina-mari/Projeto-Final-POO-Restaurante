from modelo.ItemPedido import ItemPedido
from modelo.Prato import Prato
from modelo.Bebida import Bebida
from modelo.Sobremesa import Sobremesa
from modelo.PedidoVazioError import PedidoVazioError
from modelo.PedidoFechadoError import PedidoFechadoError
from modelo.QuantidadeInvalidaError import QuantidadeInvalidaError
from modelo.ItemNaoEncontradoError import ItemNaoEncontradoError


def _validar_quantidade(quantidade) -> None:
    if isinstance(quantidade, bool) or not isinstance(quantidade, int) or quantidade < 1:
        raise QuantidadeInvalidaError("A quantidade de cada item deve ser um número inteiro maior ou igual a 1.")


class Pedido():
    """Pedido de uma mesa. Compõe linhas [item, quantidade]."""

    def __init__(self, itens: list = None):
        self.itens_pedido: list[list] = []
        self.aberto = True
        if itens:
            self.adicionar_itens(itens)

    def _exigir_aberto(self) -> None:
        if not self.aberto:
            raise PedidoFechadoError("Este pedido já está fechado e não pode ser alterado.")

    @property
    def valor(self) -> float:
        """Subtotal (soma de valor × quantidade)."""
        return sum(item.valor * qtd for item, qtd in self.itens_pedido)

    @property
    def quantidade_total(self) -> int:
        return sum(qtd for _, qtd in self.itens_pedido)

    def adicionar_item(self, item: ItemPedido, quantidade: int = 1) -> None:
        self.adicionar_itens([(item, quantidade)])

    def adicionar_itens(self, lista_itens) -> None:
        self._exigir_aberto()
        for _, quantidade in lista_itens:   # valida tudo antes de alterar
            _validar_quantidade(quantidade)
        for item, quantidade in lista_itens:
            for linha in self.itens_pedido:
                if linha[0] == item:
                    linha[1] += quantidade
                    break
            else:
                self.itens_pedido.append([item, quantidade])

    def remover_item(self, item_a_remover: ItemPedido, quantidade: int = None) -> None:
        """Remove `quantidade` unidades do item (None = remove a linha inteira)."""
        self._exigir_aberto()
        for indice, linha in enumerate(self.itens_pedido):
            if linha[0] == item_a_remover:
                if quantidade is None:
                    quantidade = linha[1]
                _validar_quantidade(quantidade)
                if quantidade > linha[1]:
                    raise QuantidadeInvalidaError(
                        f"O pedido tem apenas {linha[1]} unidade(s) de '{linha[0].nome}'.")
                if quantidade == linha[1]:
                    self.itens_pedido.pop(indice)
                else:
                    linha[1] -= quantidade
                return
        raise ItemNaoEncontradoError(f"O item '{item_a_remover.nome}' não está neste pedido.")

    def fechar_pedido(self):
        self._exigir_aberto()
        if len(self.itens_pedido) == 0:
            raise PedidoVazioError("Não é possível fechar um pedido sem itens.")
        self.aberto = False

    @property
    def tempo_estimado_pedido(self) -> int:
        """Maior tempo de preparo entre os itens (0 se vazio)."""
        return max((item.tempo_preparo_minutos() for item, _ in self.itens_pedido), default=0)

    @property
    def tem_combo(self) -> bool:
        """True se o pedido tem ao menos 1 prato, 1 bebida e 1 sobremesa."""
        itens = [item for item, _ in self.itens_pedido]
        return all(any(isinstance(i, tipo) for i in itens) for tipo in (Prato, Bebida, Sobremesa))

    def __str__(self):
        lista_itens_str = "Itens do Pedido: \n"
        for item, qtd in self.itens_pedido:
            lista_itens_str += str(item) + " - Quantidade: " + str(qtd) + "\n"
        return lista_itens_str
