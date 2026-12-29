"""UUID: genera identificativi UUID."""

from __future__ import annotations

import uuid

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


class UuidTool(BaseTool):
    VERSIONI = [
        ("UUID4 (casuale)", uuid.uuid4),
        ("UUID1 (tempo + MAC)", uuid.uuid1),
        ("UUID3 (DNS namespace)", lambda: uuid.uuid3(uuid.NAMESPACE_DNS, "esempio.dominio.it")),
        ("UUID5 (DNS namespace)", lambda: uuid.uuid5(uuid.NAMESPACE_DNS, "esempio.dominio.it")),
    ]

    def __init__(self):
        super().__init__("UUID", "Genera identificativi UUID")

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("L'UUID apparirà qui...")
        self.output.setStyleSheet(self.stile_output())

        self.btn = QPushButton("Genera UUID")
        self.btn.setStyleSheet(self.stile_pulsante())
        self.btn.clicked.connect(self.esegui)

        self.selettore = None  # placeholder per coerenza con gli altri tool

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(14)
        layout.addWidget(QLabel("Identificativo generato"))
        layout.addWidget(self.output, 1)
        layout.addWidget(self.btn)
        layout.addStretch()
        self.setLayout(layout)

        self.esegui()

    def esegui(self):
        # Genera un UUID4 a ogni pressione
        risultato = str(uuid.uuid4())
        self.output.setPlainText(risultato)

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
            "padding: 8px 16px; font-size: 13px; }"
            "QPushButton:pressed { background: #4a86e8; }"
        )
