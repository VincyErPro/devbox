"""Regex: testa espressioni regolari in tempo reale."""

from __future__ import annotations

import re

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


class RegexTool(BaseTool):
    def __init__(self):
        super().__init__("Regex", "Testa espressioni regolari")

        self.pattern = QPlainTextEdit()
        self.pattern.setPlaceholderText("Espressione regolare...")
        self.pattern.setFixedHeight(44)
        self.pattern.setStyleSheet(self.stile_input())

        self.testo = QPlainTextEdit()
        self.testo.setPlaceholderText("Testo su cui testare la regex...")
        self.testo.setStyleSheet(self.stile_input())

        self.risultato = QPlainTextEdit()
        self.risultato.setReadOnly(True)
        self.risultato.setPlaceholderText("Risultati...")
        self.risultato.setStyleSheet(self.stile_output())

        self.btn = QPushButton("Testa")
        self.btn.setStyleSheet(self.stile_pulsante())
        self.btn.clicked.connect(self.esegui)

        for widget in (self.pattern, self.testo):
            widget.textChanged.connect(self.esegui)

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(10)
        layout.addWidget(QLabel("Pattern"))
        layout.addWidget(self.pattern)
        layout.addWidget(QLabel("Testo"))
        layout.addWidget(self.testo, 1)
        layout.addWidget(self.btn)
        layout.addWidget(QLabel("Risultati"))
        layout.addWidget(self.risultato, 1)
        self.setLayout(layout)

    def esegui(self):
        pattern = self.pattern.toPlainText()
        testo = self.testo.toPlainText()
        if not pattern:
            self.risultato.setPlainText("")
            return
        try:
            coincidenze = re.findall(pattern, testo)
            if not coincidenze:
                self.risultato.setPlainText("Nessuna corrispondenza.")
                return
            righe = [f"{i+1}. {c}" for i, c in enumerate(coincidenze[:50])]
            if len(coincidenze) > 50:
                righe.append(f"...e altre {len(coincidenze) - 50}")
            self.risultato.setPlainText("\n".join(righe))
        except re.error as e:
            self.risultato.setPlainText(f"Regex non valida:\n{e}")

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
