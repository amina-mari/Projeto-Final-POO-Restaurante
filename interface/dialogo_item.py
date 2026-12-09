"""Diálogo de inclusão/edição de item do cardápio (F1) com validação inline."""
from typing import Callable

from PySide6.QtWidgets import (QDialog, QFormLayout, QLineEdit, QComboBox, QDoubleSpinBox,
                               QPlainTextEdit, QDialogButtonBox, QVBoxLayout, QLabel)

from modelo.Cardapio import Cardapio
from modelo.RestauranteError import RestauranteError

TEMPOS = {"Prato": 20, "Bebida": 3, "Sobremesa": 8}


class DialogoItem(QDialog):
    """Coleta os dados do item e delega a gravação a `executar(dados)`.

    `executar` pode levantar RestauranteError: o erro aparece no próprio diálogo,
    que continua aberto para o usuário corrigir.
    """

    def __init__(self, executar: Callable[[dict], None], item=None, parent=None):
        super().__init__(parent)
        self._executar = executar
        self.setWindowTitle("Editar item" if item else "Novo item do cardápio")
        self.setMinimumWidth(420)

        self.nome = QLineEdit()
        self.nome.setPlaceholderText("Ex.: Risoto de cogumelos")
        self.categoria = QComboBox()
        self.categoria.addItems(list(Cardapio.CATEGORIAS))
        self.dica_tempo = QLabel()
        self.dica_tempo.setObjectName("subtitulo")
        self.valor = QDoubleSpinBox()
        self.valor.setPrefix("R$ ")
        self.valor.setDecimals(2)
        self.valor.setRange(0.0, 99999.99)
        self.valor.setSingleStep(1.0)
        self.descricao = QPlainTextEdit()
        self.descricao.setFixedHeight(70)
        self.descricao.setPlaceholderText("Opcional")
        self.erro = QLabel()
        self.erro.setObjectName("erro")
        self.erro.setWordWrap(True)

        form = QFormLayout()
        form.addRow("Nome *", self.nome)
        form.addRow("Categoria *", self.categoria)
        form.addRow("", self.dica_tempo)
        form.addRow("Valor *", self.valor)
        form.addRow("Descrição", self.descricao)

        botoes = QDialogButtonBox()
        self.btn_salvar = botoes.addButton("Salvar", QDialogButtonBox.ButtonRole.AcceptRole)
        self.btn_salvar.setObjectName("primario")
        botoes.addButton("Cancelar", QDialogButtonBox.ButtonRole.RejectRole)
        botoes.accepted.connect(self._salvar)
        botoes.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(self.erro)
        layout.addWidget(botoes)

        self.categoria.currentTextChanged.connect(self._atualizar_dica)
        if item:
            self.nome.setText(item.nome)
            self.categoria.setCurrentText(item.categoria)
            self.valor.setValue(item.valor)
            self.descricao.setPlainText(item.descricao)
        self._atualizar_dica(self.categoria.currentText())

    def _atualizar_dica(self, categoria: str) -> None:
        self.dica_tempo.setText(f"Tempo de preparo: {TEMPOS[categoria]} minutos")

    def _salvar(self) -> None:
        nome = self.nome.text().strip()
        if not nome:
            return self._mostrar_erro("Informe o nome do item.", self.nome)
        if self.valor.value() <= 0:
            return self._mostrar_erro("O valor deve ser maior que zero.", self.valor)
        dados = {"nome": nome, "categoria": self.categoria.currentText(),
                 "valor": round(self.valor.value(), 2),
                 "descricao": self.descricao.toPlainText().strip()}
        try:
            self._executar(dados)
        except RestauranteError as erro:
            return self._mostrar_erro(str(erro), self.nome)
        self.accept()

    def _mostrar_erro(self, mensagem: str, campo) -> None:
        self.erro.setText("⚠ " + mensagem)
        campo.setFocus()
