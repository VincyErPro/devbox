"""Timestamp: converte data ↔ timestamp Unix."""

from __future__ import annotations

from datetime import datetime, timezone

from PySide6.QtCore import QDate, Qt
from PySide6.QtWidgets import (
    QDateEdit,
    QHBoxLayout,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from tools.base import BaseTool


class TimestampTool(BaseTool):
    def __init__(self):
        super().__init__("Timestamp", "Converti data ↔ timestamp Unix")

        self.data = QDateEdit()
        self.data.setCalendarPopup(True)
        self.data.setDate(QDate.currentDate())
        self.data.setStyleSheet(self.stile_data())

        self.input = QPlainTextEdit()
        self.input.setPlaceholderText("O incolla un timestamp Unix (secondi)...")
        self.input.setStyleSheet(self.stile_input())

        self.btn_data = QPushButton("Data → Timestamp")
        self.btn_ts = QPushButton("Timestamp → Data")
        for b in (self.btn_data, self.btn_ts):
            b.setStyleSheet(self.stile_pulsante())
        self.btn_data.clicked.connect(self.data_a_timestamp)
        self.btn_ts.clicked.connect(self.timestamp_a_data)

        self.output = QPlainTextEdit()
        self.output.setReadOnly(True)
        self.output.setPlaceholderText("Risultato...")
        self.output.setStyleSheet(self.stile_output())

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(10)
        layout.addWidget(QLabel("Data"))
        layout.addWidget(self.data)
        layout.addWidget(QLabel("Oppure timestamp Unix"))
        layout.addWidget(self.input, 1)
        barra = QHBoxLayout()
        barra.addWidget(self.btn_data)
        barra.addWidget(self.btn_ts)
        barra.addStretch()
        layout.addLayout(barra)
        layout.addWidget(QLabel("Risultato"))
        layout.addWidget(self.output, 1)
        self.setLayout(layout)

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

    @staticmethod
    def stile_data():
        return (
            "QDateEdit { background: #16181d; border: 1px solid #2a303a; border-radius: 6px; "
            "color: #e8e8e8; padding: 6px 10px; font-size: 13px; }"
        )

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
