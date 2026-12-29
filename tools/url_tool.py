"""URL / Base64: encode e decode."""

from __future__ import annotations

import base64
from urllib.parse import quote, unquote

from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
)
from PySide6.QtGui import QGuiApplication

from styles import (
    stile_input,
    stile_output,
    stile_pulsante_copia,
    stile_pulsante_primario,
    stile_etichetta,
)
from tools.base import BaseTool


class UrlTool(BaseTool):
    def __init__(self):
        super().__init__("URL / Base64", "Encode/decode URL e Base64")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        titolo = QLabel("Testo")
        titolo.setStyleSheet(stile_etichetta())
        layout.addWidget(titolo)

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("Inserisci il testo da codificare o decodificare…")
        self.input.setStyleSheet(stile_input())
        layout.addWidget(self.input, 1)

        barra = QHBoxLayout()
        barra.setSpacing(8)

        self.btn_url = QPushButton("URL encode")
        self.btn_urld = QPushButton("URL decode")
        self.btn_b64e = QPushButton("Base64 encode")
        self.btn_b64d = QPushButton("Base64 decode")

        for b in (self.btn_url, self.btn_urld, self.btn_b64e, self.btn_b64d):
            b.setStyleSheet(stile_pulsante_primario())

        self.btn_url.clicked.connect(lambda: self.esegui("url_encode"))
        self.btn_urld.clicked.connect(lambda: self.esegui("url_decode"))
        self.btn_b64e.clicked.connect(lambda: self.esegui("b64_encode"))
        self.btn_b64d.clicked.connect(lambda: self.esegui("b64_decode"))

        barra.addWidget(self.btn_url)
        barra.addWidget(self.btn_urld)
        barra.addWidget(self.btn_b64e)
        barra.addWidget(self.btn_b64d)
        barra.addStretch()
        layout.addLayout(barra)

        out_lbl = QLabel("Risultato")
        out_lbl.setStyleSheet(stile_etichetta())
        layout.addWidget(out_lbl)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("Il risultato apparirà qui…")
        self.output.setStyleSheet(stile_output())

        output_row = QHBoxLayout()
        output_row.setSpacing(8)
        output_row.addWidget(self.output, 1)

        btn_copia = QPushButton("Copia")
        btn_copia.setStyleSheet(stile_pulsante_copia())
        btn_copia.setFixedWidth(64)
        btn_copia.clicked.connect(self._copia_output)
        output_row.addWidget(btn_copia)

        layout.addLayout(output_row)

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

    def _copia_output(self):
        testo = self.output.toPlainText()
        if testo:
            QGuiApplication.clipboard().setText(testo)
