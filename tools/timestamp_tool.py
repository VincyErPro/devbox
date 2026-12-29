"""Timestamp: converte data ↔ timestamp Unix."""

from __future__ import annotations

from datetime import datetime, timezone

from PySide6.QtCore import QDate
from PySide6.QtWidgets import (
    QDateEdit,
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


class TimestampTool(BaseTool):
    def __init__(self):
        super().__init__("Timestamp", "Converti data ↔ timestamp Unix")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        data_lbl = QLabel("Data")
        data_lbl.setStyleSheet(stile_etichetta())
        layout.addWidget(data_lbl)

        self.data = QDateEdit()
        self.data.setCalendarPopup(True)
        self.data.setDate(QDate.currentDate())
        self.data.setStyleSheet(
            "QDateEdit {"
            "  background: #0f172a; border: 1px solid #334155; border-radius: 8px;"
            f"  color: #f8fafc; padding: 8px 12px; font-size: 13px;"
            "}"
        )
        layout.addWidget(self.data)

        ts_lbl = QLabel("Oppure incolla un timestamp Unix (secondi)")
        ts_lbl.setStyleSheet(stile_etichetta(testo_secondario=True))
        layout.addWidget(ts_lbl)

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("Es. 1704067200")
        self.input.setFixedHeight(52)
        self.input.setStyleSheet(stile_input())
        layout.addWidget(self.input)

        barra = QHBoxLayout()
        barra.setSpacing(10)

        self.btn_data = QPushButton("Data → Timestamp")
        self.btn_ts = QPushButton("Timestamp → Data")
        for b in (self.btn_data, self.btn_ts):
            b.setStyleSheet(stile_pulsante_primario())
        self.btn_data.clicked.connect(self.data_a_timestamp)
        self.btn_ts.clicked.connect(self.timestamp_a_data)

        barra.addWidget(self.btn_data)
        barra.addWidget(self.btn_ts)
        barra.addStretch()
        layout.addLayout(barra)

        out_lbl = QLabel("Risultato")
        out_lbl.setStyleSheet(stile_etichetta())
        layout.addWidget(out_lbl)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("Il risultato apparirà qui…")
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

    def data_a_timestamp(self):
        q = self.data.date()
        dt = datetime(q.year(), q.month(), q.day(), tzinfo=timezone.utc)
        self.output.setPlainText(str(int(dt.timestamp())))

    def timestamp_a_data(self):
        testo = self.input.toPlainText().strip()
        if not testo:
            self.output.setPlainText("")
            return
        try:
            ts = int(testo)
            dt = datetime.fromtimestamp(ts, tz=timezone.utc)
            self.output.setPlainText(dt.strftime("%Y-%m-%d %H:%M:%S UTC"))
        except ValueError:
            self.output.setPlainText("Timestamp non valido (usa numeri interi).")
        except OverflowError:
            self.output.setPlainText("Timestamp fuori range: valore troppo grande.")
        except OSError:
            self.output.setPlainText("Timestamp fuori range supportato dalla piattaforma.")

    def _copia_output(self):
        testo = self.output.toPlainText()
        if testo:
            QGuiApplication.clipboard().setText(testo)
