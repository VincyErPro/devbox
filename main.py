"""Developer Toolbox — finestra principale.

Utility desktop per chi scrive codice: JSON validator, regex tester,
Base64, hash, timestamp, UUID, JWT decoder, convertitore colori e altro.

Si avvia con: python main.py
"""

from __future__ import annotations

import sys

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QFont, QIcon, QPixmap
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from tools.color_tool import ColorTool
from tools.hash_tool import HashTool
from tools.jwt_tool import JwtTool
from tools.json_tool import JsonTool
from tools.regex_tool import RegexTool
from tools.timestamp_tool import TimestampTool
from tools.url_tool import UrlTool
from tools.uuid_tool import UuidTool
from tools.base import BaseTool


STILE = """
QMainWindow { background: #0f1115; }
QFrame#sidebar { background: #16181d; border-right: 1px solid #22262e; }
QListWidget { background: transparent; border: none; outline: none; }
QListWidget::item {
    background: transparent;
    color: #b9c0cc;
    padding: 10px 14px;
    border-radius: 8px;
    font-size: 13px;
}
QListWidget::item:selected {
    background: #2d6cdf;
    color: #ffffff;
}
QListWidget::item:hover:!selected {
    background: #1e222a;
    color: #e8e8e8;
}
QLabel#titolo { color: #e8e8e8; font-size: 20px; font-weight: 700; }
QLabel#sottotitolo { color: #8a93a0; font-size: 13px; margin-bottom: 16px; }
QWidget#pagina { background: #0f1115; }
"""


class ToolItem:
    def __init__(self, titolo: str, descrizione: str, widget: QWidget):
        self.titolo = titolo
        self.descrizione = descrizione
        self.widget = widget


class Finestra(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Developer Toolbox")
        self.resize(1000, 700)
        self.setMinimumSize(800, 600)

        centrale = QWidget()
        self.setCentralWidget(centrale)
        layout_principale = QHBoxLayout(centrale)
        layout_principale.setContentsMargins(0, 0, 0, 0)
        layout_principale.setSpacing(0)

        # Sidebar
        self.sidebar = QFrame()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setFixedWidth(220)
        layout_sidebar = QVBoxLayout(self.sidebar)
        layout_sidebar.setContentsMargins(12, 16, 12, 16)
        layout_sidebar.setSpacing(4)

        logo = QLabel("DEVBOX")
        logo.setStyleSheet(
            "color: #2d6cdf; font-size: 18px; font-weight: 800; letter-spacing: 2px; margin-bottom: 24px;"
        )
        layout_sidebar.addWidget(logo)

        self.lista = QListWidget()
        self.lista.setCurrentRow(0)
        layout_sidebar.addWidget(self.lista, 1)

        # Area contenuto
        self.stack = QStackedWidget()
        self.stack.setObjectName("pagina")

        self._aggiungi_tool("JSON", "Valida e formatta JSON", JsonTool())
        self._aggiungi_tool("Regex", "Testa espressioni regolari", RegexTool())
        self._aggiungi_tool("Base64", "Encodifica e decodifica Base64", UrlTool())
        self._aggiungi_tool("Hash", "Genera hash (MD5, SHA…)", HashTool())
        self._aggiungi_tool("URL", "Encode/decode URL", UrlTool())
        self._aggiungi_tool("UUID", "Genera identificativi UUID", UuidTool())
        self._aggiungi_tool("Timestamp", "Converti data ↔ Unix", TimestampTool())
        self._aggiungi_tool("JWT", "Decodifica token JWT", JwtTool())
        self._aggiungi_tool("Colore", "HEX ↔ RGB ↔ HSL", ColorTool())

        self.lista.currentRowChanged.connect(self.stack.setCurrentIndex)

        layout_principale.addWidget(self.sidebar)
        layout_principale.addWidget(self.stack, 1)

        self.setStyleSheet(STILE)

    def _aggiungi_tool(self, titolo: str, descrizione: str, widget: QWidget):
        item = QListWidgetItem(titolo)
        item.setData(Qt.UserRole, descrizione)
        self.lista.addItem(item)
        self.stack.addWidget(widget)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(STILE)
    finestra = Finestra()
    finestra.show()
    sys.exit(app.exec())
