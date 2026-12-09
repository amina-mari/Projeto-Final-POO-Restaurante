"""Janela principal: menu lateral + páginas (Mesas/Pedidos, Cardápio, Relatório do dia)."""
from PySide6.QtWidgets import (QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QListWidget, QStackedWidget,
                               QLabel, QStatusBar)

from interface.tela_cardapio import TelaCardapio
from interface.tela_mesas import TelaMesas
from interface.tela_relatorio import TelaRelatorio


class JanelaPrincipal(QMainWindow):
    def __init__(self, restaurante):
        super().__init__()
        self.setWindowTitle("Restaurante — Gestão de Pedidos")
        self.resize(1280, 760)

        self.paginas = [
            ("🍽  Mesas e pedidos", TelaMesas(restaurante)),
            ("📖  Cardápio", TelaCardapio(restaurante)),
            ("📊  Relatório do dia", TelaRelatorio(restaurante)),
        ]

        self.menu = QListWidget()
        self.menu.setObjectName("menu")
        self.menu.setFixedWidth(210)
        self.pilha = QStackedWidget()
        for rotulo, pagina in self.paginas:
            self.menu.addItem(rotulo)
            self.pilha.addWidget(pagina)
            if hasattr(pagina, "mensagem"):
                pagina.mensagem.connect(self.mostrar_mensagem)
        self.menu.currentRowChanged.connect(self._trocar_pagina)

        marca = QLabel("Restaurante")
        marca.setObjectName("marca")
        lateral = QVBoxLayout()
        lateral.setSpacing(0)
        lateral.addWidget(marca)
        lateral.addWidget(self.menu, 1)
        painel = QWidget()
        painel.setObjectName("lateral")
        painel.setLayout(lateral)
        painel.setStyleSheet("#lateral { background: #2b2a33; }")

        conteudo = QWidget()
        conteudo.setObjectName("conteudo")
        raiz = QHBoxLayout(conteudo)
        raiz.setContentsMargins(0, 0, 0, 0)
        raiz.setSpacing(0)
        raiz.addWidget(painel)
        raiz.addWidget(self.pilha, 1)
        self.setCentralWidget(conteudo)

        self.barra = QStatusBar()
        self.rotulo_status = QLabel("Pronto.")
        self.barra.addWidget(self.rotulo_status, 1)
        self.setStatusBar(self.barra)
        self.menu.setCurrentRow(0)

    def _trocar_pagina(self, indice: int) -> None:
        self.pilha.setCurrentIndex(indice)
        pagina = self.paginas[indice][1]
        pagina.atualizar()

    def mostrar_mensagem(self, texto: str, erro: bool = False) -> None:
        self.rotulo_status.setStyleSheet("color: #b3261e;" if erro else "color: #1e5b34;")
        self.rotulo_status.setText(("⚠ " if erro else "✓ ") + texto)
