"""JSON: valida e formatta con stile moderno."""

from __future__ import annotations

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


class JsonTool(BaseTool):
    def __init__(self):
        super().__init__("JSON", "Valida e formatta JSON")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        titolo = QLabel("Input JSON")
        titolo.setStyleSheet(stile_etichetta())
        layout.addWidget(titolo)

        sottotitolo = QLabel("Incolla il JSON da validare e formattare.")
        sottotitolo.setStyleSheet(stile_etichetta(testo_secondario=True))
        layout.addWidget(sottotitolo)

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText('{\n  "nome": "valore"\n}')
        self.input.setStyleSheet(stile_input())
        layout.addWidget(self.input, 1)

        self.btn = QPushButton("Formatta / Valida")
        self.btn.setStyleSheet(stile_pulsante_primario())
        self.btn.clicked.connect(self.esegui)
        layout.addWidget(self.btn)

        out_titolo = QLabel("Output")
        out_titolo.setStyleSheet(stile_etichetta())
        layout.addWidget(out_titolo)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("Il JSON formattato apparirà qui…")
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

    def esegui(self):
        testo = self.input.toPlainText().strip()
        if not testo:
            self.output.setPlainText("")
            return
        try:
            parsed = json.loads(testo)
            formattato = json.dumps(parsed, ensure_ascii=False, indent=2)
            self.output.setPlainText(formattato)
        except json.JSONDecodeError as e:
            self.output.setPlainText(f"Errore di validazione JSON:\n{e}")

    def _copia_output(self):
        testo = self.output.toPlainText()
        if testo:
            QGuiApplication.clipboard().setText(testo)
