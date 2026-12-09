"""Widget que exibe uma Conta: itens, subtotal, desconto, taxa de serviço e total."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView,
                               QGridLayout, QLabel, QAbstractItemView)

from interface.formatacao import moeda


class ResumoConta(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.tabela = QTableWidget(0, 4)
        self.tabela.setHorizontalHeaderLabels(["Item", "Qtd", "Valor unit.", "Total do item"])
        self.tabela.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabela.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.tabela.verticalHeader().setVisible(False)
        self.tabela.setAlternatingRowColors(True)
        cab = self.tabela.horizontalHeader()
        cab.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for c in (1, 2, 3):
            cab.setSectionResizeMode(c, QHeaderView.ResizeMode.ResizeToContents)

        self._valores = {}
        grade = QGridLayout()
        grade.setColumnStretch(0, 1)
        for linha, (chave, rotulo) in enumerate([
                ("subtotal", "Subtotal"), ("desconto", "Desconto"),
                ("taxa", "Taxa de serviço (10%)"), ("total", "TOTAL A PAGAR")]):
            esq, dir_ = QLabel(rotulo), QLabel()
            dir_.setAlignment(Qt.AlignmentFlag.AlignRight)
            if chave == "total":
                esq.setObjectName("total")
                dir_.setObjectName("total")
            grade.addWidget(esq, linha, 0)
            grade.addWidget(dir_, linha, 1)
            self._valores[chave] = (esq, dir_)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.tabela, 1)
        layout.addLayout(grade)

    def mostrar(self, conta) -> None:
        self.tabela.setRowCount(len(conta.linhas))
        for i, linha in enumerate(conta.linhas):
            textos = [linha.nome, str(linha.quantidade), moeda(linha.valor_unitario), moeda(linha.total)]
            for c, texto in enumerate(textos):
                celula = QTableWidgetItem(texto)
                if c:
                    celula.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.tabela.setItem(i, c, celula)
        self._valores["subtotal"][1].setText(moeda(conta.subtotal))
        self._valores["desconto"][0].setText(f"Desconto — {conta.descricao_desconto}")
        self._valores["desconto"][1].setText("− " + moeda(conta.desconto) if conta.desconto else moeda(0))
        self._valores["taxa"][1].setText(moeda(conta.taxa_servico))
        self._valores["total"][1].setText(moeda(conta.total))
