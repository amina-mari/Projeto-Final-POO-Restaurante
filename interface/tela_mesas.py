"""F3: mesas do salão; abertura de pedido para mesa livre e acesso ao pedido aberto."""
from PySide6.QtCore import Signal
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QGridLayout, QLabel, QPushButton, QStackedWidget,
                               QMessageBox, QHBoxLayout)

from interface.formatacao import moeda
from interface.tela_pedido import TelaPedido
from modelo.RestauranteError import RestauranteError

COLUNAS = 4


class TelaMesas(QWidget):
    """Contém duas páginas: grade de mesas e tela do pedido (navegação interna com 'Voltar')."""

    mensagem = Signal(str, bool)

    def __init__(self, restaurante, parent=None):
        super().__init__(parent)
        self.restaurante = restaurante
        self.botoes = {}

        titulo = QLabel("Mesas")
        titulo.setObjectName("titulo")
        sub = QLabel("Clique em uma mesa livre para abrir um pedido, ou em uma ocupada para ver/alterar o pedido.")
        sub.setObjectName("subtitulo")
        legenda = QLabel("🟩 livre   🟥 ocupada (pedido aberto)")
        legenda.setObjectName("subtitulo")

        grade = QGridLayout()
        grade.setSpacing(14)
        for i, mesa in enumerate(restaurante.mesas):
            b = QPushButton()
            b.setObjectName("mesa")
            b.clicked.connect(lambda _=False, n=mesa.numero: self._clicou_mesa(n))
            grade.addWidget(b, i // COLUNAS, i % COLUNAS)
            self.botoes[mesa.numero] = b

        pagina_grade = QWidget()
        pg = QVBoxLayout(pagina_grade)
        pg.setContentsMargins(24, 20, 24, 16)
        pg.addWidget(titulo)
        pg.addWidget(sub)
        pg.addWidget(legenda)
        pg.addSpacing(10)
        linha = QHBoxLayout()
        linha.addLayout(grade)
        linha.addStretch(1)
        pg.addLayout(linha)
        pg.addStretch(1)

        self.pedido = TelaPedido(restaurante)
        self.pedido.voltar.connect(self.mostrar_grade)
        self.pedido.conta_fechada.connect(self.mostrar_grade)
        self.pedido.mensagem.connect(self.mensagem)

        self.pilha = QStackedWidget()
        self.pilha.addWidget(pagina_grade)
        self.pilha.addWidget(self.pedido)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.pilha)
        self.atualizar()

    def mostrar_grade(self) -> None:
        self.atualizar()
        self.pilha.setCurrentIndex(0)

    def atualizar(self) -> None:
        for mesa in self.restaurante.mesas:
            b = self.botoes[mesa.numero]
            if mesa.livre:
                b.setText(f"Mesa {mesa.numero}\nLivre")
            else:
                b.setText(f"Mesa {mesa.numero}\nOcupada · {moeda(mesa.pedido.valor)}")
            b.setProperty("ocupada", not mesa.livre)
            b.style().unpolish(b)
            b.style().polish(b)
        if self.pilha.currentIndex() == 1:
            self.pedido.atualizar()

    def _clicou_mesa(self, numero: int) -> None:
        mesa = self.restaurante.mesa(numero)
        if mesa.livre:
            resp = QMessageBox.question(self, "Abrir pedido", f"Abrir um novo pedido para a mesa {numero}?")
            if resp != QMessageBox.StandardButton.Yes:
                return
            try:
                self.restaurante.abrir_pedido(numero)
            except RestauranteError as erro:   # ex.: MesaOcupadaError
                QMessageBox.warning(self, "Não foi possível abrir o pedido", str(erro))
                self.atualizar()
                return
            self.mensagem.emit(f"Pedido aberto para a mesa {numero}.", False)
        self.pedido.abrir(numero)
        self.pilha.setCurrentIndex(1)
