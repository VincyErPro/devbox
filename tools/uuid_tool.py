"""UUID: genera identificativi UUID."""

from __future__ import annotations

import uuid

from PySide6.QtWidgets import QLabel, QPlainTextEdit, QPushButton, QVBoxLayout

from styles import (
    stile_output,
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
        layout.setSpacing(14)

        titolo = QLabel("Identificativo generato")
        titolo.setStyleSheet(stile_etichetta())
        layout.addWidget(titolo)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("L'UUID apparirà qui…")
        self.output.setStyleSheet(stile_output())
        layout.addWidget(self.output, 1)

        self.btn = QPushButton("Genera UUID")
        self.btn.setStyleSheet(stile_pulsante_primario())
        self.btn.clicked.connect(self.esegui)
        layout.addWidget(self.btn)

        layout.addStretch()

        self.esegui()

    def esegui(self):
        risultato = str(uuid.uuid4())
        self.output.setPlainText(risultato)
