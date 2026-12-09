"""F4: itens do pedido de uma mesa (adicionar/remover, quantidade, tempo estimado) e início do fechamento (F5)."""
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTreeWidget,
                               QTableWidget, QTableWidgetItem, QHeaderView, QGroupBox, QSpinBox,
                               QMessageBox, QInputDialog, QAbstractItemView)

from interface.dialogo_conta import DialogoConta
from interface.formatacao import moeda, minutos
from interface.tela_cardapio import preencher_arvore_cardapio, PAPEL_ITEM
from modelo.RestauranteError import RestauranteError


class TelaPedido(QWidget):
    voltar = Signal()
    mensagem = Signal(str, bool)
    conta_fechada = Signal()

    def __init__(self, restaurante, parent=None):
        super().__init__(parent)
        self.restaurante = restaurante
        self.numero_mesa = None

        self.btn_voltar = QPushButton("← Mesas")
        self.btn_voltar.clicked.connect(self.voltar)
        self.titulo = QLabel()
        self.titulo.setObjectName("titulo")
        topo = QHBoxLayout()
        topo.addWidget(self.btn_voltar)
        topo.addWidget(self.titulo)
        topo.addStretch(1)

        # --- cardápio (esquerda)
        self.arvore = QTreeWidget()
        self.arvore.setHeaderLabels(["Item", "Descrição", "Valor", "Preparo"])
        self.arvore.setRootIsDecorated(False)
        self.arvore.setAlternatingRowColors(True)
        cab = self.arvore.header()
        cab.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        cab.setSectionResizeMode(1, QHeaderView.ResizeMode.Interactive)
        self.arvore.setColumnWidth(1, 105)
        cab.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        cab.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        self.arvore.itemDoubleClicked.connect(lambda *_: self._adicionar())
        self.arvore.setColumnHidden(1, True)   # descrição aparece como tooltip

        self.qtd = QSpinBox()
        self.qtd.setRange(1, 99)
        self.qtd.setPrefix("Qtd: ")
        self.btn_add = QPushButton("Adicionar ao pedido")
        self.btn_add.setObjectName("primario")
        self.btn_add.clicked.connect(self._adicionar)
        linha_add = QHBoxLayout()
        linha_add.addWidget(self.qtd)
        linha_add.addWidget(self.btn_add, 1)

        caixa_cardapio = QGroupBox("Cardápio")
        v1 = QVBoxLayout(caixa_cardapio)
        v1.addWidget(self.arvore, 1)
        v1.addLayout(linha_add)

        # --- itens do pedido (direita)
        self.tabela = QTableWidget(0, 5)
        self.tabela.setHorizontalHeaderLabels(["Item", "Categoria", "Qtd", "Unitário", "Total"])
        self.tabela.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabela.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabela.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tabela.verticalHeader().setVisible(False)
        self.tabela.setAlternatingRowColors(True)
        th = self.tabela.horizontalHeader()
        th.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        th.setMinimumSectionSize(60)
        for c in (1, 2, 3, 4):
            th.setSectionResizeMode(c, QHeaderView.ResizeMode.ResizeToContents)
        self.tabela.itemSelectionChanged.connect(self._atualizar_botoes)

        self.btn_remover = QPushButton("Remover selecionado")
        self.btn_remover.setObjectName("perigo")
        self.btn_remover.clicked.connect(self._remover)

        self.lbl_tempo = QLabel()
        self.lbl_subtotal = QLabel()
        self.lbl_subtotal.setObjectName("total")
        self.lbl_combo = QLabel()
        self.lbl_combo.setObjectName("subtitulo")
        self.btn_fechar = QPushButton("Fechar conta…")
        self.btn_fechar.setObjectName("primario")
        self.btn_fechar.clicked.connect(self._fechar_conta)

        self.lbl_subtotal.setAlignment(Qt.AlignmentFlag.AlignRight)
        rodape = QVBoxLayout()
        rodape.addWidget(self.lbl_tempo)
        rodape.addWidget(self.lbl_combo)
        rodape.addWidget(self.lbl_subtotal)

        caixa_pedido = QGroupBox("Itens do pedido")
        v2 = QVBoxLayout(caixa_pedido)
        v2.addWidget(self.tabela, 1)
        v2.addWidget(self.btn_remover, 0, Qt.AlignmentFlag.AlignLeft)
        v2.addLayout(rodape)
        v2.addWidget(self.btn_fechar)

        corpo = QHBoxLayout()
        corpo.addWidget(caixa_cardapio, 4)
        corpo.addWidget(caixa_pedido, 5)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 16)
        layout.addLayout(topo)
        layout.addLayout(corpo, 1)

    # ---- estado
    def abrir(self, numero_mesa: int) -> None:
        self.numero_mesa = numero_mesa
        self.titulo.setText(f"Mesa {numero_mesa} — pedido aberto")
        self.atualizar()

    @property
    def _pedido(self):
        return self.restaurante.mesa(self.numero_mesa).pedido

    def atualizar(self) -> None:
        if self.numero_mesa is None or self._pedido is None:
            return
        preencher_arvore_cardapio(self.arvore, self.restaurante.cardapio)
        pedido = self._pedido
        self.tabela.setRowCount(len(pedido.itens_pedido))
        for i, (item, qtd) in enumerate(pedido.itens_pedido):
            valores = [item.nome, item.categoria, str(qtd), moeda(item.valor), moeda(item.valor * qtd)]
            for c, texto in enumerate(valores):
                celula = QTableWidgetItem(texto)
                if c >= 2:
                    celula.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                if c == 0:
                    celula.setData(PAPEL_ITEM, item)
                self.tabela.setItem(i, c, celula)
        vazio = not pedido.itens_pedido
        self.lbl_tempo.setText("⏱ Tempo estimado de preparo: " +
                               ("— (pedido sem itens)" if vazio else minutos(pedido.tempo_estimado_pedido)))
        self.lbl_subtotal.setText("Subtotal:  " + moeda(pedido.valor))
        self.lbl_combo.setText("✓ Elegível ao desconto combo" if pedido.tem_combo else
                               "Combo: faltam prato, bebida ou sobremesa")
        self._atualizar_botoes()

    def _atualizar_botoes(self) -> None:
        self.btn_remover.setEnabled(bool(self.tabela.selectedItems()))

    # ---- ações
    def _erro(self, erro: Exception, titulo: str = "Operação não realizada") -> None:
        QMessageBox.warning(self, titulo, str(erro))

    def _adicionar(self) -> None:
        atual = self.arvore.currentItem()
        item = atual.data(0, PAPEL_ITEM) if atual else None
        if item is None:
            QMessageBox.information(self, "Selecione um item",
                                    "Selecione um item do cardápio (não uma categoria) para adicionar.")
            return
        quantidade = self.qtd.value()
        try:
            self.restaurante.adicionar_item(self.numero_mesa, item, quantidade)
        except RestauranteError as erro:
            return self._erro(erro, "Não foi possível adicionar")
        self.atualizar()
        self.qtd.setValue(1)
        self.mensagem.emit(f"{quantidade}× {item.nome} adicionado(s) à mesa {self.numero_mesa}.", False)

    def _remover(self) -> None:
        linha = self.tabela.currentRow()
        if linha < 0:
            return
        item, qtd_atual = self._pedido.itens_pedido[linha]
        quantidade = qtd_atual
        if qtd_atual > 1:
            quantidade, ok = QInputDialog.getInt(
                self, "Remover item", f"Quantas unidades de '{item.nome}' remover?", qtd_atual, 1, qtd_atual)
            if not ok:
                return
        try:
            self.restaurante.remover_item(self.numero_mesa, item, quantidade)
        except RestauranteError as erro:
            return self._erro(erro, "Não foi possível remover")
        self.atualizar()
        self.mensagem.emit(f"{quantidade}× {item.nome} removido(s) do pedido.", False)

    def _fechar_conta(self) -> None:
        pedido = self._pedido
        if not pedido.itens_pedido:
            QMessageBox.warning(self, "Pedido vazio",
                                "Não é possível fechar um pedido sem itens. Adicione ao menos um item.")
            return
        dialogo = DialogoConta(self.numero_mesa, pedido, self)
        if not dialogo.exec():
            return
        try:
            conta = self.restaurante.fechar_conta(self.numero_mesa, dialogo.desconto)
        except RestauranteError as erro:
            return self._erro(erro, "Não foi possível fechar a conta")
        self.mensagem.emit(f"Conta da mesa {conta.numero_mesa} fechada: {moeda(conta.total)}. Mesa liberada.", False)
        self.conta_fechada.emit()
