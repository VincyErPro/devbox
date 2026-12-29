"""Palette colori e stili condivisi per la Developer Toolbox v2."""

from __future__ import annotations

from PySide6.QtGui import QColor
from PySide6.QtWidgets import QGraphicsDropShadowEffect

# Palette moderna dark
BG_PRIMARY = "#0b0f19"      # sfondo principale
BG_SIDEBAR = "#0f172a"      # sidebar
BG_CARD = "#161e2e"         # carte contenitore
BORDER = "#1e2a3a"          # bordi
BORDER_FOCUS = "#3b82f6"    # bordo focus

TEXT_PRIMARY = "#f8fafc"    # testo principale
TEXT_SECONDARY = "#94a3b8"  # testo secondario
TEXT_MUTED = "#64748b"      # testo muto

ACCENT = "#3b82f6"          # blu primario
ACCENT_HOVER = "#60a5fa"
ACCENT_ACTIVE = "#2563eb"

SUCCESS = "#22c55e"
DANGER = "#ef4444"
WARNING = "#f59e0b"


def ombra_card():
    """Effetto ombra moderno per le carte."""
    effetto = QGraphicsDropShadowEffect()
    effetto.setBlurRadius(28)
    effetto.setXOffset(0)
    effetto.setYOffset(8)
    effetto.setColor(QColor(0, 0, 0, 90))
    return effetto


def stile_pulsante_primario():
    return (
        "QPushButton {"
        f"  background: {ACCENT}; border: none; border-radius: 8px;"
        f"  color: #ffffff; padding: 10px 18px; font-weight: 600; font-size: 13px;"
        "}"
        "QPushButton:hover {"
        f"  background: {ACCENT_HOVER};"
        "}"
        "QPushButton:pressed {"
        f"  background: {ACCENT_ACTIVE};"
        "}"
        "QPushButton:disabled {"
        f"  background: #334155; color: #94a3b8;"
        "}"
    )


def stile_pulsante_secondario():
    return (
        "QPushButton {"
        f"  background: transparent; border: 1px solid #334155; border-radius: 8px;"
        f"  color: #cbd5e1; padding: 10px 18px; font-weight: 600; font-size: 13px;"
        "}"
        "QPushButton:hover {"
        "  background: #1e293b; border-color: #475569; color: #f8fafc;"
        "}"
        "QPushButton:pressed {"
        "  background: #0f172a;"
        "}"
    )


def stile_input():
    return (
        "QPlainTextEdit {"
        f"  background: #0f172a; border: 1px solid #334155; border-radius: 8px;"
        f"  color: #f8fafc; padding: 12px;"
        "  font-family: 'Consolas', 'Monaco', 'Courier New', monospace; font-size: 13px;"
        "  selection-background-color: #3b82f6;"
        "}"
        "QPlainTextEdit:focus {"
        f"  border-color: {BORDER_FOCUS};"
        "}"
    )


def stile_output():
    return (
        "QPlainTextEdit {"
        f"  background: #0b0f19; border: 1px solid #334155; border-radius: 8px;"
        f"  color: #22c55e; padding: 12px;"
        "  font-family: 'Consolas', 'Monaco', 'Courier New', monospace; font-size: 13px;"
        "}"
    )


def stile_etichetta(testo_secondario=False):
    colore = TEXT_SECONDARY if testo_secondario else TEXT_PRIMARY
    peso = "500" if testo_secondario else "600"
    dimensione = "12px" if testo_secondario else "13px"
    return (
        f"QLabel {{ color: {colore}; font-size: {dimensione}; font-weight: {peso}; }}"
    )


def stile_card():
    return (
        "QFrame#card {"
        f"  background: {BG_CARD}; border: 1px solid {BORDER}; border-radius: 12px;"
        "}"
    )


def stile_pulsante_copia():
    """Piccolo pulsante 'Copia' da affiancare agli output."""
    return (
        "QPushButton {"
        "  background: transparent; border: 1px solid #334155; border-radius: 6px;"
        f"  color: #94a3b8; padding: 4px 10px; font-size: 11px; font-weight: 600;"
        "}"
        "QPushButton:hover {"
        "  background: #1e293b; border-color: #475569; color: #f8fafc;"
        "}"
        "QPushButton:pressed {"
        "  background: #0f172a;"
        "}"
    )
