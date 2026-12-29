"""Classe base per tutti gli strumenti della Developer Toolbox v2."""

from __future__ import annotations

from PySide6.QtWidgets import QWidget


class BaseTool(QWidget):
    """Widget base con titolo e descrizione."""

    def __init__(self, titolo: str, descrizione: str):
        super().__init__()
        self.titolo = titolo
        self.descrizione = descrizione
