import sys

from PySide6.QtCore import QLocale
from PySide6.QtWidgets import QApplication

from dados.carga_inicial import criar_restaurante
from interface.estilo import ESTILO
from interface.janela_principal import JanelaPrincipal


def main() -> int:
    QLocale.setDefault(QLocale(QLocale.Language.Portuguese, QLocale.Country.Brazil))
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(ESTILO)

    janela = JanelaPrincipal(criar_restaurante(8))
    janela.show()
    return app.exec()   # laço de eventos


if __name__ == "__main__":
    sys.exit(main())
