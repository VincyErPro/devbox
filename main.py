"""Developer Toolbox v2 — finestra principale.

Utility desktop moderna per chi scrive codice: JSON validator, regex tester,
Base64, hash, timestamp, UUID, JWT decoder, convertitore colori e altro.

Si avvia con: python main.py
"""

from __future__ import annotations

import sys

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QFont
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

from styles import (
    BG_PRIMARY,
    ACCENT,
    BORDER,
    ombra_card,
    stile_card,
)
from tools.base import BaseTool
from tools.color_tool import ColorTool
from tools.hash_tool import HashTool
from tools.jwt_tool import JwtTool
from tools.json_tool import JsonTool
from tools.regex_tool import RegexTool
from tools.timestamp_tool import TimestampTool
from tools.url_tool import UrlTool
from tools.uuid_tool import UuidTool

STILE_GLOBALE = f"""
QMainWindow {{ background: {BG_PRIMARY}; }}
QFrame#sidebar {{ background: #0f172a; border-right: 1px solid #1e293b; }}
QListWidget {{ background: transparent; border: none; outline: none; }}
QListWidget::item {{
    background: transparent;
    color: #94a3b8;
    padding: 12px 16px;
    border-radius: 10px;
    font-size: 14px;
    min-height: 44px;
}}
QListWidget::item:selected {{
    background: #1e293b;
    color: #3b82f6;
    border-left: 4px solid #3b82f6;
}}
QListWidget::item:hover:!selected {{
    background: #161e2e;
    color: #cbd5e1;
}}
QLabel#titoloApp {{
    color: #f8fafc;
    font-size: 20px;
    font-weight: 800;
    letter-spacing: 1px;
}}
QLabel#sottotitoloPagina {{ color: #94a3b8; font-size: 13px; }}
QLabel#titoloPagina {{
    color: #f8fafc;
    font-size: 24px;
    font-weight: 800;
}}
QWidget#pagina {{ background: {BG_PRIMARY}; }}
"""

# (titolo, descrizione, emoji, classe)
TOOLS = [
    ("JSON", "Valida e formatta JSON", "📋", JsonTool),
    ("Regex", "Testa espressioni regolari", "🔍", RegexTool),
    ("URL / Base64", "Encode/decode URL e Base64", "🔗", UrlTool),
    ("Hash", "Genera hash crittografici", "🔐", HashTool),
    ("UUID", "Genera identificativi UUID", "🆔", UuidTool),
    ("Timestamp", "Converti data ↔ Unix", "⏱️", TimestampTool),
    ("JWT", "Decodifica token JWT", "🎫", JwtTool),
    ("Colore", "HEX ↔ RGB ↔ HSL", "🎨", ColorTool),
]


class PaginaTool(QFrame):
    """Wrapper che aggiunge header con titolo e descrizione a ogni tool."""

    def __init__(self, tool: BaseTool):
        super().__init__()
        self.setObjectName("pagina")
        self.setStyleSheet(stile_card())
        self.setGraphicsEffect(ombra_card())

        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        layout.setSpacing(16)

        self.titolo = QLabel()
        self.titolo.setObjectName("titoloPagina")
        self.titolo.setStyleSheet(
            "color: #f8fafc; font-size: 24px; font-weight: 800;"
        )
        layout.addWidget(self.titolo)

        self.sottotitolo = QLabel()
        self.sottotitolo.setObjectName("sottotitoloPagina")
        self.sottotitolo.setStyleSheet(
            "color: #94a3b8; font-size: 13px; margin-bottom: 4px;"
        )
        layout.addWidget(self.sottotitolo)

        separatore = QFrame()
        separatore.setFrameShape(QFrame.HLine)
        separatore.setStyleSheet("background: #1e293b; border: none; max-height: 1px;")
        layout.addWidget(separatore)

        layout.addWidget(tool, 1)

    def imposta_testo(self, titolo: str, descrizione: str):
        self.titolo.setText(titolo)
        self.sottotitolo.setText(descrizione)


class Finestra(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Developer Toolbox")
        self.resize(1100, 750)
        self.setMinimumSize(900, 650)

        centrale = QWidget()
        self.setCentralWidget(centrale)
        layout_principale = QHBoxLayout(centrale)
        layout_principale.setContentsMargins(0, 0, 0, 0)
        layout_principale.setSpacing(0)

        # Sidebar
        self.sidebar = QFrame()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setFixedWidth(230)
        layout_sidebar = QVBoxLayout(self.sidebar)
        layout_sidebar.setContentsMargins(16, 20, 16, 20)
        layout_sidebar.setSpacing(6)

        brand = QLabel("DEVBOX")
        brand.setObjectName("titoloApp")
        brand.setStyleSheet(
            "color: #3b82f6; font-size: 18px; font-weight: 800; "
            "letter-spacing: 1px; margin-bottom: 26px;"
        )
        layout_sidebar.addWidget(brand)

        self.lista = QListWidget()
        self.lista.setCurrentRow(0)
        layout_sidebar.addWidget(self.lista, 1)

        # Area contenuto
        self.stack = QStackedWidget()
        self.stack.setObjectName("pagina")

        for titolo, descrizione, emoji, classe in TOOLS:
            tool = classe()
            pagina = PaginaTool(tool)
            pagina.imposta_testo(f"{emoji} {titolo}", descrizione)
            self.lista.addItem(titolo)
            self.stack.addWidget(pagina)

        self.lista.currentRowChanged.connect(self.stack.setCurrentIndex)

        layout_principale.addWidget(self.sidebar)
        layout_principale.addWidget(self.stack, 1)

        self.setStyleSheet(STILE_GLOBALE)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    finestra = Finestra()
    finestra.show()
    sys.exit(app.exec())
