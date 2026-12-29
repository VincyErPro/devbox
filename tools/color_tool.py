"""Colore: converte HEX ↔ RGB ↔ HSL con anteprima visiva."""

from __future__ import annotations

import colorsys

from PySide6.QtGui import QColor, QGuiApplication
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QPlainTextEdit, QPushButton, QVBoxLayout

from styles import (
    stile_input,
    stile_output,
    stile_pulsante_copia,
    stile_etichetta,
)
from tools.base import BaseTool


class ColorTool(BaseTool):
    def __init__(self):
        super().__init__("Colore", "HEX ↔ RGB ↔ HSL")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        titolo = QLabel("Colore")
        titolo.setStyleSheet(stile_etichetta())
        layout.addWidget(titolo)

        riga_input = QHBoxLayout()
        riga_input.setSpacing(16)

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("#2d6cdf")
        self.input.setFixedHeight(52)
        self.input.setStyleSheet(stile_input())
        self.input.textChanged.connect(self.esegui)
        riga_input.addWidget(self.input, 1)

        self.anteprima = QFrame()
        self.anteprima.setFixedSize(96, 96)
        self.anteprima.setStyleSheet(
            "background: #3b82f6; border: 1px solid #334155; border-radius: 12px;"
        )
        riga_input.addWidget(self.anteprima)

        layout.addLayout(riga_input)

        self.hex_out = self._campo_output_con_copia("HEX")
        self.rgb_out = self._campo_output_con_copia("RGB")
        self.hsl_out = self._campo_output_con_copia("HSL")

        for lbl, _, row in (self.hex_out, self.rgb_out, self.hsl_out):
            layout.addWidget(lbl)
            layout.addLayout(row)

        layout.addStretch()

        self.esegui()

    def _campo_output_con_copia(self, etichetta_testo):
        lbl = QLabel(etichetta_testo)
        lbl.setStyleSheet(stile_etichetta(testo_secondario=True))

        campo = QPlainTextEdit()
        campo.setReadOnly(True)
        campo.setFixedHeight(40)
        campo.setStyleSheet(stile_output())

        btn_copia = QPushButton("Copia")
        btn_copia.setStyleSheet(stile_pulsante_copia())
        btn_copia.setFixedWidth(64)
        btn_copia.clicked.connect(lambda: self._copia_campo(campo))

        row = QHBoxLayout()
        row.setSpacing(8)
        row.addWidget(campo, 1)
        row.addWidget(btn_copia)

        return lbl, campo, row

    def esegui(self):
        testo = self.input.toPlainText().strip()
        colore = self._parsing(testo)
        if colore is None:
            self.hex_out[1].setPlainText("")
            self.rgb_out[1].setPlainText("")
            self.hsl_out[1].setPlainText("")
            self.anteprima.setStyleSheet(
                "background: #161e2e; border: 1px solid #334155; border-radius: 12px;"
            )
            return

        esadecimale = colore.name().upper()
        rgb = f"rgb({colore.red()}, {colore.green()}, {colore.blue()})"
        h, l, s = colorsys.rgb_to_hls(
            colore.red() / 255, colore.green() / 255, colore.blue() / 255
        )
        hsl_testo = f"hsl({int(h * 360)}, {int(s * 100)}%, {int(l * 100)}%)"

        self.hex_out[1].setPlainText(esadecimale)
        self.rgb_out[1].setPlainText(rgb)
        self.hsl_out[1].setPlainText(hsl_testo)
        self.anteprima.setStyleSheet(
            f"background: {esadecimale}; border: 1px solid #334155; border-radius: 12px;"
        )

    @staticmethod
    def _copia_campo(campo):
        testo = campo.toPlainText()
        if testo:
            QGuiApplication.clipboard().setText(testo)

    @staticmethod
    def _parsing(testo: str) -> QColor | None:
        if not testo:
            return QColor("#3b82f6")
        c = QColor(testo)
        return c if c.isValid() else None
