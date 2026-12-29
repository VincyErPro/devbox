"""URL: encode/decode e Base64."""

from __future__ import annotations

import base64
from urllib.parse import quote, unquote

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from tools.base import BaseTool


class UrlTool(BaseTool):
    def __init__(self):
        super().__init__("URL / Base64", "Encode/decode URL e Base64")

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("Testo da codificare/decodificare...")
        self.input.setStyleSheet(self.stile_input())

        self.btn_url = QPushButton("URL encode")
        self.btn_urld = QPushButton("URL decode")
        self.btn_b64e = QPushButton("Base64 encode")
        self.btn_b64d = QPushButton("Base64 decode")

        for b in (self.btn_url, self.btn_urld, self.btn_b64e, self.btn_b64d):
            b.setStyleSheet(self.stile_pulsante())

        self.btn_url.clicked.connect(lambda: self.esegui("url_encode"))
        self.btn_urld.clicked.connect(lambda: self.esegui("url_decode"))
        self.btn_b64e.clicked.connect(lambda: self.esegui("b64_encode"))
        self.btn_b64d.clicked.connect(lambda: self.esegui("b64_decode"))

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("Risultato...")
        self.output.setStyleSheet(self.stile_output())

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(10)
        layout.addWidget(QLabel("Testo"))
        layout.addWidget(self.input, 1)

        barra = QHBoxLayout()
        barra.addWidget(self.btn_url)
        barra.addWidget(self.btn_urld)
        barra.addWidget(self.btn_b64e)
        barra.addWidget(self.btn_b64d)
        barra.addStretch()
        layout.addLayout(barra)

        layout.addWidget(QLabel("Risultato"))
        layout.addWidget(self.output, 1)
        self.setLayout(layout)

    def esegui(self, modalita):
        testo = self.input.toPlainText()
        if not testo:
            self.output.setPlainText("")
            return
        try:
            if modalita == "url_encode":
                risultato = quote(testo, safe="")
            elif modalita == "url_decode":
                risultato = unquote(testo)
            elif modalita == "b64_encode":
                risultato = base64.b64encode(testo.encode("utf-8")).decode("ascii")
            elif modalita == "b64_decode":
                risultato = base64.b64decode(testo).decode("utf-8")
            else:
                risultato = "Modalità non riconosciuta"
        except Exception as e:  # noqa: BLE001
            risultato = f"Errore: {e}"
        self.output.setPlainText(risultato)

    @staticmethod
    def stile_input():
        return (
            "QPlainTextEdit { background: #16181d; border: 1px solid #2a303a; "
            "border-radius: 8px; color: #e8e8e8; padding: 10px; font-family: 'Consolas', monospace; font-size: 13px; }"
        )

    @staticmethod
    def stile_output():
        return (
            "QPlainTextEdit { background: #0d0f13; border: 1px solid #2a303a; "
            "border-radius: 8px; color: #4ade80; padding: 10px; font-family: 'Consolas', monospace; font-size: 13px; }"
        )

    @staticmethod
    def stile_pulsante():
        return (
            "QPushButton { background: #2d6cdf; border: none; border-radius: 6px; color: white; "
            "padding: 6px 12px; font-size: 12px; }"
            "QPushButton:pressed { background: #4a86e8; }"
        )
