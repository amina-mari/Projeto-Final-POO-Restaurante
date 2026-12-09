from dataclasses import dataclass
from datetime import datetime

from modelo.Desconto import Desconto
from modelo.Pedido import Pedido
from modelo.SemDesconto import SemDesconto
from modelo.dinheiro import arredondar


@dataclass(frozen=True)
class LinhaConta:
    nome: str
    categoria: str
    quantidade: int
    valor_unitario: float
    total: float


class Conta():
    """Conta imutável (fotografia do pedido no momento do cálculo).

    Total = (subtotal - desconto) × 1,10  (taxa de serviço de 10% sobre o valor já com desconto).
    """
    TAXA_SERVICO = 0.10

    def __init__(self, numero_mesa: int, pedido: Pedido, desconto: Desconto = None,
                 fechada_em: datetime = None) -> None:
        desconto = desconto or SemDesconto()
        self.numero_mesa = numero_mesa
        self.fechada_em = fechada_em or datetime.now()
        self.descricao_desconto = str(desconto)

        self.linhas = tuple(
            LinhaConta(item.nome, item.categoria, qtd, item.valor, arredondar(item.valor * qtd))
            for item, qtd in pedido.itens_pedido)

        self.subtotal = arredondar(sum(l.total for l in self.linhas))
        self.desconto = min(arredondar(desconto.calcular(pedido)), self.subtotal)
        self.subtotal_com_desconto = arredondar(self.subtotal - self.desconto)
        self.taxa_servico = arredondar(self.subtotal_com_desconto * self.TAXA_SERVICO)
        self.total = arredondar(self.subtotal_com_desconto + self.taxa_servico)
        self._rateio = self._ratear_por_categoria()

    @property
    def quantidade_itens(self) -> int:
        return sum(l.quantidade for l in self.linhas)

    def _ratear_por_categoria(self) -> dict:
        """categoria -> {'bruto', 'desconto', 'liquido'}; o desconto é rateado
        proporcionalmente ao bruto e o resíduo de centavos vai para a última categoria."""
        bruto = {}
        for l in self.linhas:
            bruto[l.categoria] = arredondar(bruto.get(l.categoria, 0.0) + l.total)

        resultado, restante = {}, self.desconto
        categorias = list(bruto)
        for i, cat in enumerate(categorias):
            if i == len(categorias) - 1:
                parte = restante
            else:
                parte = arredondar(self.desconto * bruto[cat] / self.subtotal) if self.subtotal else 0.0
                restante = arredondar(restante - parte)
            resultado[cat] = {"bruto": bruto[cat], "desconto": parte,
                              "liquido": arredondar(bruto[cat] - parte)}
        return resultado

    def faturamento_por_categoria(self) -> dict:
        return {cat: dict(v) for cat, v in self._rateio.items()}
