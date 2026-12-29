"""Colore: converte HEX ↔ RGB ↔ HSL e mostra l'anteprima."""

from __future__ import annotations

import colorsys

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from tools.base import BaseTool


class ColorTool(BaseTool):
    def __init__(self):
        super().__init__("Colore", "HEX ↔ RGB ↔ HSL")

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("Inserisci un colore (es. #2d6cdf o rgb(45,108,223))...")
        self.input.setFixedHeight(44)
        self.input.setStyleSheet(self.stile_input())
        self.input.textChanged.connect(self.esegui)

        self.anteprima = QFrame()
        self.anteprima.setFixedSize(80, 80)
        self.anteprima.setStyleSheet("background: #2d6cdf; border: 1px solid #333a46; border-radius: 8px;")

        self.hex_out = QPlainTextEdit()
        self.hex_out.setReadOnly(True)
        self.hex_out.setPlaceholderText("HEX...")
        self.hex_out.setFixedHeight(40)
        self.hex_out.setStyleSheet(self.stile_output())

        self.rgb_out = QPlainTextEdit()
        self.rgb_out.setReadOnly(True)
        self.rgb_out.setPlaceholderText("RGB...")
        self.rgb_out.setFixedHeight(40)
        self.rgb_out.setStyleSheet(self.stile_output())

        self.hsl_out = QPlainTextEdit()
        self.hsl_out.setReadOnly(True)
        self.hsl_out.setPlaceholderText("HSL...")
        self.hsl_out.setFixedHeight(40)
        self.hsl_out.setStyleSheet(self.stile_output())

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)
        layout.addWidget(QLabel("Colore"))
        riga_input = QHBoxLayout()
        riga_input.addWidget(self.input, 1)
        riga_input.addWidget(self.anteprima)
        layout.addLayout(riga_input)
        layout.addWidget(QLabel("HEX"))
        layout.addWidget(self.hex_out)
        layout.addWidget(QLabel("RGB"))
        layout.addWidget(self.rgb_out)
        layout.addWidget(QLabel("HSL"))
        layout.addWidget(self.hsl_out)
        layout.addStretch()
        self.setLayout(layout)

        self.esegui()

    def esegui(self):
        testo = self.input.toPlainText().strip()
        colore = self._parsing(testo)
        if colore is None:
            self.hex_out.setPlainText("")
            self.rgb_out.setPlainText("")
            self.hsl_out.setPlainText("")
            self.anteprima.setStyleSheet(
                "background: #16181d; border: 1px solid #333a46; border-radius: 8px;"
            )
            return

        h, s, v, a = colore.getHsvF()
        esadecimale = colore.name().upper()
        rgb = f"rgb({colore.red()}, {colore.green()}, {colore.blue()})"
        hsl = colorsys.rgb_to_hls(colore.red() / 255, colore.green() / 255, colore.blue() / 255)
        hsl_testo = f"hsl({int(hsl[0] * 360)}, {int(hsl[2] * 100)}%, {int(hsl[1] * 100)}%)"

        self.hex_out.setPlainText(esadecimale)
        self.rgb_out.setPlainText(rgb)
        self.hsl_out.setPlainText(hsl_testo)
        self.anteprima.setStyleSheet(
            f"background: {esadecimale}; border: 1px solid #333a46; border-radius: 8px;"
        )

    @staticmethod
    def _parsing(testo: str) -> QColor | None:
        if not testo:
            return QColor("#2d6cdf")
        c = QColor(testo)
        if c.isValid():
            return c
        # Accetta anche "rgb(r, g, b)"
        return None

    @staticmethod
    def stile_input():
        return (
            "QPlainTextEdit { background: #16181d; border: 1px solid #2a303a; border-radius: 8px; "
            "color: #e8e8e8; padding: 10px; font-family: 'Consolas', monospace; font-size: 13px; }"
        )

    @staticmethod
    def stile_output():
        return (
            "QPlainTextEdit { background: #0d0f13; border: 1px solid #2a303a; border-radius: 6px; "
            "color: #4ade80; padding: 6px 10px; font-family: 'Consolas', monospace; font-size: 13px; }"
        )
