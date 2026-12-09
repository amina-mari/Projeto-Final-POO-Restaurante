"""Fechamento de conta (F5): escolha do desconto, pré-visualização e confirmação; e detalhe de conta fechada."""
from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QRadioButton, QButtonGroup,
                               QDoubleSpinBox, QLabel, QPushButton, QGroupBox)

from interface.resumo_conta import ResumoConta
from modelo.Conta import Conta
from modelo.RestauranteError import RestauranteError
from modelo.DescontoCombo import DescontoCombo
from modelo.DescontoPercentual import DescontoPercentual
from modelo.SemDesconto import SemDesconto


class DialogoConta(QDialog):
    """Mostra a conta do pedido com o desconto escolhido. Ao confirmar, `desconto` fica disponível."""

    def __init__(self, numero_mesa: int, pedido, parent=None):
        super().__init__(parent)
        self.numero_mesa, self.pedido = numero_mesa, pedido
        self.desconto = None
        self.setWindowTitle(f"Fechar conta — Mesa {numero_mesa}")
        self.setMinimumSize(560, 600)

        self.r_sem = QRadioButton("Sem desconto")
        self.r_combo = QRadioButton("Combo — 10% sobre o subtotal")
        self.r_cupom = QRadioButton("Cupom percentual:")
        self.cupom = QDoubleSpinBox()
        self.cupom.setRange(0.01, 100.0)
        self.cupom.setDecimals(2)
        self.cupom.setSuffix(" %")
        self.cupom.setValue(10.0)
        self.aviso_combo = QLabel("Requer ao menos 1 prato, 1 bebida e 1 sobremesa no pedido.")
        self.aviso_combo.setObjectName("subtitulo")

        grupo = QButtonGroup(self)
        for r in (self.r_sem, self.r_combo, self.r_cupom):
            grupo.addButton(r)
            r.toggled.connect(self._atualizar)
        self.cupom.valueChanged.connect(self._atualizar)

        elegivel = pedido.tem_combo
        self.r_combo.setEnabled(elegivel)
        self.aviso_combo.setVisible(not elegivel)

        caixa = QGroupBox("Desconto (apenas um por conta)")
        v = QVBoxLayout(caixa)
        v.addWidget(self.r_sem)
        v.addWidget(self.r_combo)
        v.addWidget(self.aviso_combo)
        linha = QHBoxLayout()
        linha.addWidget(self.r_cupom)
        linha.addWidget(self.cupom)
        linha.addStretch(1)
        v.addLayout(linha)

        self.resumo = ResumoConta()
        self.erro = QLabel()
        self.erro.setObjectName("erro")
        self.btn_ok = QPushButton("Fechar conta")
        self.btn_ok.setObjectName("primario")
        btn_cancelar = QPushButton("Cancelar")
        self.btn_ok.clicked.connect(self.accept)
        btn_cancelar.clicked.connect(self.reject)
        botoes = QHBoxLayout()
        botoes.addStretch(1)
        botoes.addWidget(btn_cancelar)
        botoes.addWidget(self.btn_ok)

        layout = QVBoxLayout(self)
        layout.addWidget(caixa)
        layout.addWidget(self.resumo, 1)
        layout.addWidget(self.erro)
        layout.addLayout(botoes)
        (self.r_combo if elegivel else self.r_sem).setChecked(True)   # dispara _atualizar()
        self._atualizar()

    def _desconto_escolhido(self):
        if self.r_combo.isChecked():
            return DescontoCombo()
        if self.r_cupom.isChecked():
            return DescontoPercentual(self.cupom.value())
        return SemDesconto()

    def _atualizar(self) -> None:
        self.cupom.setEnabled(self.r_cupom.isChecked())
        try:
            desconto = self._desconto_escolhido()
            self.resumo.mostrar(Conta(self.numero_mesa, self.pedido, desconto))
        except RestauranteError as erro:  # mantém o botão bloqueado e informa
            self.erro.setText("⚠ " + str(erro))
            self.btn_ok.setEnabled(False)
            return
        self.desconto = desconto
        self.erro.clear()
        self.btn_ok.setEnabled(True)


class DialogoDetalheConta(QDialog):
    """Visualização somente leitura de uma conta já fechada."""

    def __init__(self, conta, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f"Conta — Mesa {conta.numero_mesa} · {conta.fechada_em:%H:%M}")
        self.setMinimumSize(520, 460)
        resumo = ResumoConta()
        resumo.mostrar(conta)
        fechar = QPushButton("Fechar")
        fechar.clicked.connect(self.accept)
        layout = QVBoxLayout(self)
        layout.addWidget(resumo)
        layout.addWidget(fechar)
