"""F1 (gestão) e F2 (exibição agrupada por categoria) do cardápio."""
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTreeWidget,
                               QTreeWidgetItem, QHeaderView, QMessageBox)

from interface.dialogo_item import DialogoItem
from interface.formatacao import moeda, minutos
from modelo.RestauranteError import RestauranteError

PAPEL_ITEM = Qt.ItemDataRole.UserRole
PLURAL = {"Prato": "Pratos", "Bebida": "Bebidas", "Sobremesa": "Sobremesas"}


def preencher_arvore_cardapio(arvore: QTreeWidget, cardapio) -> None:
    """Preenche a árvore com os itens agrupados por categoria (reutilizada na tela de pedido)."""
    arvore.clear()
    negrito = QFont()
    negrito.setBold(True)
    for categoria, itens in cardapio.itens_por_categoria().items():
        topo = QTreeWidgetItem([f"{PLURAL[categoria]} ({len(itens)})"])
        topo.setFont(0, negrito)
        topo.setFlags(Qt.ItemFlag.ItemIsEnabled)
        arvore.addTopLevelItem(topo)
        for item in itens:
            filho = QTreeWidgetItem([item.nome, item.descricao, moeda(item.valor),
                                     minutos(item.tempo_preparo_minutos())])
            filho.setData(0, PAPEL_ITEM, item)
            filho.setToolTip(0, item.descricao or item.nome)
            filho.setTextAlignment(2, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            topo.addChild(filho)
        topo.setExpanded(True)


class TelaCardapio(QWidget):
    mensagem = Signal(str, bool)   # (texto, é_erro)

    def __init__(self, restaurante, parent=None):
        super().__init__(parent)
        self.restaurante = restaurante

        titulo = QLabel("Cardápio")
        titulo.setObjectName("titulo")
        sub = QLabel("Itens agrupados por categoria. Selecione um item para editar ou excluir.")
        sub.setObjectName("subtitulo")

        self.arvore = QTreeWidget()
        self.arvore.setHeaderLabels(["Nome", "Descrição", "Valor", "Preparo"])
        self.arvore.setAlternatingRowColors(True)
        self.arvore.setRootIsDecorated(False)
        cab = self.arvore.header()
        cab.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        cab.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        cab.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        cab.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        self.arvore.itemSelectionChanged.connect(self._atualizar_botoes)
        self.arvore.itemDoubleClicked.connect(lambda *_: self._editar())

        self.btn_novo = QPushButton("＋ Novo item")
        self.btn_novo.setObjectName("primario")
        self.btn_editar = QPushButton("Editar")
        self.btn_excluir = QPushButton("Excluir")
        self.btn_excluir.setObjectName("perigo")
        self.btn_novo.clicked.connect(self._novo)
        self.btn_editar.clicked.connect(self._editar)
        self.btn_excluir.clicked.connect(self._excluir)

        barra = QHBoxLayout()
        barra.addWidget(self.btn_novo)
        barra.addWidget(self.btn_editar)
        barra.addWidget(self.btn_excluir)
        barra.addStretch(1)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 16)
        layout.addWidget(titulo)
        layout.addWidget(sub)
        layout.addLayout(barra)
        layout.addWidget(self.arvore, 1)
        self.atualizar()

    def atualizar(self) -> None:
        preencher_arvore_cardapio(self.arvore, self.restaurante.cardapio)
        self._atualizar_botoes()

    def _item_selecionado(self):
        atual = self.arvore.currentItem()
        return atual.data(0, PAPEL_ITEM) if atual else None

    def _atualizar_botoes(self) -> None:
        tem = self._item_selecionado() is not None
        self.btn_editar.setEnabled(tem)
        self.btn_excluir.setEnabled(tem)

    def _novo(self) -> None:
        def gravar(d):
            self.restaurante.cardapio.incluir_item(
                self.restaurante.cardapio.criar_item(d["categoria"], d["nome"], d["valor"], d["descricao"]))
        if DialogoItem(gravar, parent=self).exec():
            self.atualizar()
            self.mensagem.emit("Item incluído no cardápio.", False)

    def _editar(self) -> None:
        item = self._item_selecionado()
        if item is None:
            return
        def gravar(d):
            self.restaurante.cardapio.editar_item(item, d["nome"], d["descricao"], d["valor"], d["categoria"])
        if DialogoItem(gravar, item=item, parent=self).exec():
            self.atualizar()
            self.mensagem.emit("Item atualizado.", False)

    def _excluir(self) -> None:
        item = self._item_selecionado()
        if item is None:
            return
        resp = QMessageBox.question(
            self, "Excluir item", f"Excluir '{item.nome}' do cardápio?\n"
            "Pedidos que já contêm o item não são afetados.")
        if resp != QMessageBox.StandardButton.Yes:
            return
        try:
            self.restaurante.cardapio.excluir_item(item)
        except RestauranteError as erro:
            QMessageBox.warning(self, "Não foi possível excluir", str(erro))
            return
        self.atualizar()
        self.mensagem.emit(f"'{item.nome}' excluído do cardápio.", False)
