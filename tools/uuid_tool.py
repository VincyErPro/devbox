"""UUID: genera identificativi UUID."""

from __future__ import annotations

import uuid

from PySide6.QtWidgets import QHBoxLayout, QLabel, QPlainTextEdit, QPushButton, QVBoxLayout
from PySide6.QtGui import QGuiApplication

from styles import (
    stile_output,
    stile_pulsante_copia,
    stile_pulsante_primario,
    stile_etichetta,
)
from tools.base import BaseTool


class UuidTool(BaseTool):
    def __init__(self):
        super().__init__("UUID", "Genera identificativi UUID")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        titolo = QLabel("Identificativo generato")
        titolo.setStyleSheet(stile_etichetta())
        layout.addWidget(titolo)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("L'UUID apparirà qui…")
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

        self.btn = QPushButton("Genera UUID")
        self.btn.setStyleSheet(stile_pulsante_primario())
        self.btn.clicked.connect(self.esegui)
        layout.addWidget(self.btn)

        layout.addStretch()

        self.esegui()

    def esegui(self):
        risultato = str(uuid.uuid4())
        self.output.setPlainText(risultato)

    def _copia_output(self):
        testo = self.output.toPlainText()
        if testo:
            QGuiApplication.clipboard().setText(testo)
