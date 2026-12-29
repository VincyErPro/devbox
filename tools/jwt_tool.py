"""JWT: decodifica header e payload di un token JWT."""

from __future__ import annotations

import base64
import json

from PySide6.QtWidgets import QHBoxLayout, QLabel, QPlainTextEdit, QPushButton, QVBoxLayout
from PySide6.QtGui import QGuiApplication

from styles import (
    stile_input,
    stile_output,
    stile_pulsante_copia,
    stile_pulsante_primario,
    stile_etichetta,
)
from tools.base import BaseTool


def _b64url_decode(s: str) -> bytes:
    padding = "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s + padding)


class JwtTool(BaseTool):
    def __init__(self):
        super().__init__("JWT", "Decodifica token JWT")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        titolo = QLabel("Token JWT")
        titolo.setStyleSheet(stile_etichetta())
        layout.addWidget(titolo)

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("Incolla qui il token JWT…")
        self.input.setStyleSheet(stile_input())
        layout.addWidget(self.input, 1)

        self.btn = QPushButton("Decodifica")
        self.btn.setStyleSheet(stile_pulsante_primario())
        self.btn.clicked.connect(self.esegui)
        layout.addWidget(self.btn)

        h_lbl = QLabel("Header")
        h_lbl.setStyleSheet(stile_etichetta())
        layout.addWidget(h_lbl)

        self.header = QPlainTextEdit()
        self.header.setReadOnly(True)
        self.header.setPlaceholderText("Header del token…")
        self.header.setStyleSheet(stile_output())

        header_row = QHBoxLayout()
        header_row.setSpacing(8)
        header_row.addWidget(self.header, 1)

        btn_copia_h = QPushButton("Copia")
        btn_copia_h.setStyleSheet(stile_pulsante_copia())
        btn_copia_h.setFixedWidth(64)
        btn_copia_h.clicked.connect(lambda: self._copia_testo(self.header))
        header_row.addWidget(btn_copia_h)

        layout.addLayout(header_row)

        p_lbl = QLabel("Payload")
        p_lbl.setStyleSheet(stile_etichetta())
        layout.addWidget(p_lbl)

        self.payload = QPlainTextEdit()
        self.payload.setReadOnly(True)
        self.payload.setPlaceholderText("Payload del token…")
        self.payload.setStyleSheet(stile_output())

        payload_row = QHBoxLayout()
        payload_row.setSpacing(8)
        payload_row.addWidget(self.payload, 1)

        btn_copia_p = QPushButton("Copia")
        btn_copia_p.setStyleSheet(stile_pulsante_copia())
        btn_copia_p.setFixedWidth(64)
        btn_copia_p.clicked.connect(lambda: self._copia_testo(self.payload))
        payload_row.addWidget(btn_copia_p)

        layout.addLayout(payload_row)

    def esegui(self):
        token = self.input.toPlainText().strip()
        if not token:
            self.header.setPlainText("")
            self.payload.setPlainText("")
            return
        parti = token.split(".")
        if len(parti) < 2:
            self.header.setPlainText("Token JWT non valido.")
            self.payload.setPlainText("")
            return
        try:
            header = json.loads(_b64url_decode(parti[0]))
            payload = json.loads(_b64url_decode(parti[1]))
            self.header.setPlainText(json.dumps(header, ensure_ascii=False, indent=2))
            self.payload.setPlainText(json.dumps(payload, ensure_ascii=False, indent=2))
        except Exception as e:  # noqa: BLE001
            self.header.setPlainText(f"Errore di decodifica:\n{e}")
            self.payload.setPlainText("")

    @staticmethod
    def _copia_testo(widget):
        testo = widget.toPlainText()
        if testo:
            QGuiApplication.clipboard().setText(testo)
