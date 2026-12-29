"""JSON: valida e formatta."""

from __future__ import annotations

import json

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


class JsonTool(BaseTool):
    def __init__(self):
        super().__init__("JSON", "Valida e formatta JSON")

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("Incolla qui il JSON da validare e formattare...")
        self.input.setStyleSheet(self.stile_input())

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("Il JSON formattato apparirà qui...")
        self.output.setStyleSheet(self.stile_output())

        self.btn = QPushButton("Formatta / Valida")
        self.btn.setStyleSheet(self.stile_pulsante())
        self.btn.clicked.connect(self.esegui)

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)
        layout.addWidget(self.input, 1)
        layout.addWidget(self.btn)
        layout.addWidget(self.output, 1)
        self.setLayout(layout)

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
            "padding: 8px 16px; font-size: 13px; }"
            "QPushButton:pressed { background: #4a86e8; }"
        )
