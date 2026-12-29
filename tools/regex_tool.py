"""Regex: testa espressioni regolari in tempo reale."""

from __future__ import annotations

import re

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


class RegexTool(BaseTool):
    def __init__(self):
        super().__init__("Regex", "Testa espressioni regolari")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        titolo = QLabel("Pattern")
        titolo.setStyleSheet(stile_etichetta())
        layout.addWidget(titolo)

        self.pattern = QPlainTextEdit()
        self.pattern.setPlaceholderText(r"\d{2,3}-\d{3}-\d{4}")
        self.pattern.setFixedHeight(52)
        self.pattern.setStyleSheet(stile_input())
        layout.addWidget(self.pattern)

        testo_lbl = QLabel("Testo da analizzare")
        testo_lbl.setStyleSheet(stile_etichetta())
        layout.addWidget(testo_lbl)

        self.testo = QPlainTextEdit()
        self.testo.setPlaceholderText("Incolla qui il testo su cui testare la regex…")
        self.testo.setStyleSheet(stile_input())
        layout.addWidget(self.testo, 1)

        self.btn = QPushButton("Esegui test")
        self.btn.setStyleSheet(stile_pulsante_primario())
        self.btn.clicked.connect(self.esegui)
        layout.addWidget(self.btn)

        out_lbl = QLabel("Risultati")
        out_lbl.setStyleSheet(stile_etichetta())
        layout.addWidget(out_lbl)

        self.risultato = QPlainTextEdit()
        self.risultato.setReadOnly(True)
        self.risultato.setPlaceholderText("Le corrispondenze appariranno qui…")
        self.risultato.setStyleSheet(stile_output())

        output_row = QHBoxLayout()
        output_row.setSpacing(8)
        output_row.addWidget(self.risultato, 1)

        btn_copia = QPushButton("Copia")
        btn_copia.setStyleSheet(stile_pulsante_copia())
        btn_copia.setFixedWidth(64)
        btn_copia.clicked.connect(self._copia_output)
        output_row.addWidget(btn_copia)

        layout.addLayout(output_row)

        for widget in (self.pattern, self.testo):
            widget.textChanged.connect(self.esegui)

    def _copia_output(self):
        testo = self.risultato.toPlainText()
        if testo:
            QGuiApplication.clipboard().setText(testo)

    def esegui(self):
        pattern = self.pattern.toPlainText()
        testo = self.testo.toPlainText()
        if not pattern:
            self.risultato.setPlainText("")
            return
        try:
            coincidenze = re.findall(pattern, testo)
            if not coincidenze:
                self.risultato.setPlainText("Nessuna corrispondenza trovata.")
                return
            righe = [f"{i + 1}. {c}" for i, c in enumerate(coincidenze[:50])]
            if len(coincidenze) > 50:
                righe.append(f"\n…e altre {len(coincidenze) - 50}")
            self.risultato.setPlainText("\n".join(righe))
        except re.error as e:
            self.risultato.setPlainText(f"Regex non valida:\n{e}")
