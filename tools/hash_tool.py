"""Hash: genera hash crittografici da una stringa."""

from __future__ import annotations

import hashlib

from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
)
from PySide6.QtGui import QGuiApplication

from styles import (
    stile_input,
    stile_output,
    stile_pulsante_copia,
    stile_pulsante_primario,
    stile_etichetta,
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
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        titolo = QLabel("Testo")
        titolo.setStyleSheet(stile_etichetta())
        layout.addWidget(titolo)

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("Inserisci il testo da hashare…")
        self.input.setStyleSheet(stile_input())
        layout.addWidget(self.input, 1)

        riga = QHBoxLayout()
        riga.setSpacing(10)
        lbl = QLabel("Algoritmo")
        lbl.setStyleSheet(stile_etichetta(testo_secondario=True))
        riga.addWidget(lbl)

        self.selettore = QComboBox()
        for nome, _ in self.ALGORITMI:
            self.selettore.addItem(nome)
        self.selettore.setStyleSheet(
            "QComboBox {"
            "  background: #0f172a; border: 1px solid #334155; border-radius: 8px;"
            f"  color: #f8fafc; padding: 8px 12px; min-width: 140px;"
            "}"
        )
        riga.addWidget(self.selettore)
        riga.addStretch()
        layout.addLayout(riga)

        self.btn = QPushButton("Genera hash")
        self.btn.setStyleSheet(stile_pulsante_primario())
        self.btn.clicked.connect(self.esegui)
        layout.addWidget(self.btn)

        out_lbl = QLabel("Risultato")
        out_lbl.setStyleSheet(stile_etichetta())
        layout.addWidget(out_lbl)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("L'hash apparirà qui…")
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

        for widget in (self.input, self.selettore):
            if isinstance(widget, QPlainTextEdit):
                widget.textChanged.connect(self.esegui)
            else:
                widget.currentIndexChanged.connect(self.esegui)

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

    def _copia_output(self):
        testo = self.output.toPlainText()
        if testo:
            QGuiApplication.clipboard().setText(testo)
