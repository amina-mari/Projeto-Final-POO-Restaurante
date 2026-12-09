"""Folha de estilo (QSS) da aplicação."""

ESTILO = """
* { font-size: 13px; }
QMainWindow, QDialog { background: #f6f4f0; }
QWidget#conteudo { background: #f6f4f0; }

QListWidget#menu { background: #2b2a33; border: none; padding-top: 12px; outline: 0; }
QListWidget#menu::item { color: #cfcdd8; padding: 12px 18px; border-left: 4px solid transparent; }
QListWidget#menu::item:selected { background: #3a3946; color: #ffffff; border-left: 4px solid #e0883a; }
QListWidget#menu::item:hover:!selected { background: #34333e; }
QLabel#marca { background: #2b2a33; color: #ffffff; font-size: 17px; font-weight: bold; padding: 18px 18px 6px 18px; }

QLabel#titulo { font-size: 22px; font-weight: bold; color: #2b2a33; }
QLabel#subtitulo { color: #6b6a75; }
QLabel#erro { color: #b3261e; }
QLabel#total { font-size: 20px; font-weight: bold; color: #2b2a33; }

QGroupBox { background: #ffffff; border: 1px solid #e2dfd8; border-radius: 8px; margin-top: 14px; padding: 14px 10px 10px 10px; font-weight: bold; }
QGroupBox::title { subcontrol-origin: margin; left: 12px; padding: 0 4px; color: #2b2a33; }

QTreeWidget, QTableWidget { background: #ffffff; border: 1px solid #e2dfd8; border-radius: 6px; alternate-background-color: #faf8f5; gridline-color: #eeeae3; }
QHeaderView::section { background: #efece6; border: none; border-bottom: 1px solid #e2dfd8; padding: 6px; font-weight: bold; }
QTreeWidget::item, QTableWidget::item { padding: 4px; }
QTreeWidget::item:selected, QTableWidget::item:selected { background: #fbe3cc; color: #2b2a33; }

QPushButton { background: #ffffff; border: 1px solid #cfcbc2; border-radius: 6px; padding: 7px 16px; }
QPushButton:hover { background: #f0ede7; }
QPushButton:disabled { color: #a5a3ab; background: #f1efea; }
QPushButton#primario { background: #d9722a; color: white; border: 1px solid #c4631f; font-weight: bold; }
QPushButton#primario:hover { background: #c4631f; }
QPushButton#primario:disabled { background: #e7c9b1; border-color: #e7c9b1; color: #fff; }
QPushButton#perigo { color: #b3261e; }

QLineEdit, QComboBox, QPlainTextEdit { background: #ffffff; border: 1px solid #cfcbc2; border-radius: 6px; padding: 5px 8px; }
QLineEdit:focus, QComboBox:focus, QPlainTextEdit:focus { border: 1px solid #d9722a; }

QPushButton#mesa { min-width: 150px; min-height: 96px; font-size: 15px; font-weight: bold; border-radius: 10px; }
QPushButton#mesa[ocupada="false"] { background: #e6f4ea; border: 2px solid #5aa874; color: #1e5b34; }
QPushButton#mesa[ocupada="false"]:hover { background: #d5ecdc; }
QPushButton#mesa[ocupada="true"] { background: #fdeaea; border: 2px solid #d46a6a; color: #8a2222; }
QPushButton#mesa[ocupada="true"]:hover { background: #f9d8d8; }

QStatusBar { background: #ffffff; border-top: 1px solid #e2dfd8; }
QStatusBar QLabel { padding: 2px 8px; }
"""
