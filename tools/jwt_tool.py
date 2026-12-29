"""JWT: decodifica header e payload di un token JWT."""

from __future__ import annotations

import base64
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


def _b64url_decode(s: str) -> bytes:
    padding = "=" * (-len(s) % 4)
    return base64.urlsafe_b64decode(s + padding)


class JwtTool(BaseTool):
    def __init__(self):
        super().__init__("JWT", "Decodifica token JWT")

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("Incolla qui il token JWT...")
        self.input.setStyleSheet(self.stile_input())

        self.btn = QPushButton("Decodifica")
        self.btn.setStyleSheet(self.stile_pulsante())
        self.btn.clicked.connect(self.esegui)

        self.header = QPlainTextEdit()
        self.header.setReadOnly(True)
        self.header.setPlaceholderText("Header...")
        self.header.setStyleSheet(self.stile_output())

        self.payload = QPlainTextEdit()
        self.payload.setReadOnly(True)
        self.payload.setPlaceholderText("Payload...")
        self.payload.setStyleSheet(self.stile_output())

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(10)
        layout.addWidget(QLabel("Token JWT"))
        layout.addWidget(self.input, 1)
        layout.addWidget(self.btn)
        layout.addWidget(QLabel("Header"))
        layout.addWidget(self.header, 1)
        layout.addWidget(QLabel("Payload"))
        layout.addWidget(self.payload, 1)
        self.setLayout(layout)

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
    def stile_input():
        return (
            "QPlainTextEdit { background: #16181d; border: 1px solid #2a303a; border-radius: 8px; "
            "color: #e8e8e8; padding: 10px; font-family: 'Consolas', monospace; font-size: 13px; }"
        )

    @staticmethod
    def stile_output():
        return (
            "QPlainTextEdit { background: #0d0f13; border: 1px solid #2a303a; border-radius: 8px; "
            "color: #4ade80; padding: 10px; font-family: 'Consolas', monospace; font-size: 13px; }"
        )

    @staticmethod
    def stile_pulsante():
        return (
            "QPushButton { background: #2d6cdf; border: none; border-radius: 6px; color: white; "
            "padding: 8px 16px; font-size: 13px; }"
            "QPushButton:pressed { background: #4a86e8; }"
        )
