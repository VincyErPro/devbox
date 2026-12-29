"""Hash: genera hash da una stringa."""

from __future__ import annotations

import hashlib

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from tools.base import BaseTool


class HashTool(BaseTool):
    ALGORITMI = [
        ("MD5", "md5"),
        ("SHA-1", "sha1"),
        ("SHA-256", "sha256"),
        ("SHA-512", "sha512"),
        ("SHA3-256", "sha3_256"),
        ("BLAKE2s", "blake2s"),
        ("BLAKE2b", "blake2b"),
    ]

    def __init__(self):
        super().__init__("Hash", "Genera hash crittografici")

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("Testo da hashare...")
        self.input.setStyleSheet(self.stile_input())

        self.selettore = QComboBox()
        for nome, _ in self.ALGORITMI:
            self.selettore.addItem(nome)
        self.selettore.setStyleSheet(self.stile_combo())

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("L'hash apparirà qui...")
        self.output.setStyleSheet(self.stile_output())

        self.btn = QPushButton("Genera hash")
        self.btn.setStyleSheet(self.stile_pulsante())
        self.btn.clicked.connect(self.esegui)

        for widget in (self.input, self.selettore):
            if isinstance(widget, QPlainTextEdit):
                widget.textChanged.connect(self.esegui)
            else:
                widget.currentIndexChanged.connect(self.esegui)

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(10)
        layout.addWidget(QLabel("Testo"))
        layout.addWidget(self.input, 1)
        riga = QHBoxLayout()
        riga.addWidget(QLabel("Algoritmo"))
        riga.addWidget(self.selettore)
        riga.addStretch()
        layout.addLayout(riga)
        layout.addWidget(self.btn)
        layout.addWidget(QLabel("Risultato"))
        layout.addWidget(self.output, 1)
        self.setLayout(layout)

    def esegui(self):
        testo = self.input.toPlainText()
        if not testo:
            self.output.setPlainText("")
            return
        indice = self.selettore.currentIndex()
        _, nome_modulo = self.ALGORITMI[indice]
        h = hashlib.new(nome_modulo)
        h.update(testo.encode("utf-8"))
        self.output.setPlainText(h.hexdigest())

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
    def stile_combo():
        return (
            "QComboBox { background: #16181d; border: 1px solid #2a303a; border-radius: 6px; "
            "color: #e8e8e8; padding: 6px 10px; min-width: 120px; }"
        )

    @staticmethod
    def stile_pulsante():
        return (
            "QPushButton { background: #2d6cdf; border: none; border-radius: 6px; color: white; "
            "padding: 8px 16px; font-size: 13px; }"
            "QPushButton:pressed { background: #4a86e8; }"
        )
