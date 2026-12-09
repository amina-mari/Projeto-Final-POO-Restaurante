"""F6: relatório do dia — pedidos fechados e faturamento por categoria."""
from datetime import date

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QTableWidget, QTableWidgetItem,
                               QHeaderView, QGroupBox, QAbstractItemView, QGridLayout)

from interface.dialogo_conta import DialogoDetalheConta
from interface.formatacao import moeda

DIREITA = Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter


def _tabela(colunas):
    t = QTableWidget(0, len(colunas))
    t.setHorizontalHeaderLabels(colunas)
    t.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    t.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    t.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    t.verticalHeader().setVisible(False)
    t.setAlternatingRowColors(True)
    cab = t.horizontalHeader()
    cab.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
    cab.setStretchLastSection(False)
    return t


class TelaRelatorio(QWidget):
    def __init__(self, restaurante, parent=None):
        super().__init__(parent)
        self.restaurante = restaurante
        self._contas = []

        titulo = QLabel("Relatório do dia")
        titulo.setObjectName("titulo")
        self.sub = QLabel()
        self.sub.setObjectName("subtitulo")

        self.tab_pedidos = _tabela(["Hora", "Mesa", "Itens", "Desconto", "Subtotal", "Total pago"])
        self.tab_pedidos.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        self.tab_pedidos.cellDoubleClicked.connect(self._detalhar)
        dica = QLabel("Dê um duplo clique em um pedido para ver a conta completa.")
        dica.setObjectName("subtitulo")
        cx1 = QGroupBox("Pedidos fechados")
        v1 = QVBoxLayout(cx1)
        v1.addWidget(self.tab_pedidos)
        v1.addWidget(dica)

        self.tab_fat = _tabela(["Categoria", "Vendido (bruto)", "Descontos", "Faturamento"])
        self.tab_fat.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tab_fat.setFixedHeight(32 + 3 * 30)
        self.lbl_liquido, self.lbl_taxa, self.lbl_total = QLabel(), QLabel(), QLabel()
        self.lbl_total.setObjectName("total")
        grade = QGridLayout()
        for i, (rot, lbl) in enumerate([("Faturamento (após descontos)", self.lbl_liquido),
                                        ("Taxa de serviço (10%)", self.lbl_taxa),
                                        ("Total recebido", self.lbl_total)]):
            grade.addWidget(QLabel(rot), i, 0)
            lbl.setAlignment(Qt.AlignmentFlag.AlignRight)
            grade.addWidget(lbl, i, 1)
        grade.setColumnStretch(0, 1)
        grade.setColumnMinimumWidth(1, 130)
        cx2 = QGroupBox("Faturamento por categoria")
        h2 = QHBoxLayout(cx2)
        h2.addWidget(self.tab_fat, 3)
        h2.addSpacing(24)
        h2.addLayout(grade, 2)

        corpo = QVBoxLayout()
        corpo.addWidget(cx1, 1)
        corpo.addWidget(cx2)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 16)
        layout.addWidget(titulo)
        layout.addWidget(self.sub)
        layout.addLayout(corpo, 1)
        self.atualizar()

    def atualizar(self) -> None:
        self._contas = self.restaurante.contas_do_dia()
        self.sub.setText(f"{date.today():%d/%m/%Y} · {len(self._contas)} pedido(s) fechado(s)")

        self.tab_pedidos.setRowCount(len(self._contas))
        for i, c in enumerate(self._contas):
            vals = [f"{c.fechada_em:%H:%M}", f"Mesa {c.numero_mesa}",
                    str(c.quantidade_itens), c.descricao_desconto, moeda(c.subtotal), moeda(c.total)]
            for col, texto in enumerate(vals):
                cel = QTableWidgetItem(texto)
                if col >= 4:
                    cel.setTextAlignment(DIREITA)
                self.tab_pedidos.setItem(i, col, cel)

        fat = self.restaurante.faturamento_por_categoria()
        self.tab_fat.setRowCount(len(fat))
        for i, (cat, v) in enumerate(fat.items()):
            for col, texto in enumerate([cat, moeda(v["bruto"]), "− " + moeda(v["desconto"]) if v["desconto"] else moeda(0),
                                         moeda(v["liquido"])]):
                cel = QTableWidgetItem(texto)
                if col:
                    cel.setTextAlignment(DIREITA)
                self.tab_fat.setItem(i, col, cel)
        liquido = round(sum(v["liquido"] for v in fat.values()), 2)
        total = self.restaurante.total_recebido()
        self.lbl_liquido.setText(moeda(liquido))
        self.lbl_taxa.setText(moeda(round(total - liquido, 2)))
        self.lbl_total.setText(moeda(total))

    def _detalhar(self, linha: int, _coluna: int) -> None:
        if 0 <= linha < len(self._contas):
            DialogoDetalheConta(self._contas[linha], self).exec()
