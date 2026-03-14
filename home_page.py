"""
Página inicial do Savege Helper.
"""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QFont

from ui.styles import COLORS
from modules.file_system import get_asset_path
import os


class HomePage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._build_ui()

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(24)
        layout.setAlignment(Qt.AlignCenter)

        # ── Logo ──
        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignCenter)
        logo_path = get_asset_path("Savege.png")
        if os.path.exists(logo_path):
            pix = QPixmap(logo_path).scaledToWidth(200, Qt.SmoothTransformation)
            logo_label.setPixmap(pix)
        else:
            logo_label.setText("🛡️")
            logo_label.setStyleSheet(f"font-size: 80px;")
        layout.addWidget(logo_label)

        # ── Nome do app ──
        name = QLabel("Savege Helper PD")
        name.setObjectName("title")
        name.setAlignment(Qt.AlignCenter)
        f = QFont()
        f.setPointSize(28)
        f.setBold(True)
        name.setFont(f)
        name.setStyleSheet(f"color: {COLORS['accent2']}; font-size: 28px; font-weight: 800;")
        layout.addWidget(name)

        # ── Versão ──
        ver = QLabel("v1.1.0  •  Powered by Savegezinho AI")
        ver.setAlignment(Qt.AlignCenter)
        ver.setStyleSheet(f"color: {COLORS['text2']}; font-size: 12px;")
        layout.addWidget(ver)

        # ── Separador ──
        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet(f"color: {COLORS['border']};")
        layout.addWidget(sep)

        # ── Texto de boas-vindas ──
        welcome_card = QFrame()
        welcome_card.setObjectName("card")
        welcome_card.setMaximumWidth(680)
        card_layout = QVBoxLayout(welcome_card)
        card_layout.setContentsMargins(28, 24, 28, 24)
        card_layout.setSpacing(12)

        title2 = QLabel("Bem-vindo ao Savege Helper!")
        title2.setObjectName("subtitle")
        title2.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(title2)

        desc = QLabel(
            "Savege Helper é um aplicativo feito para auxiliar moderadores e staffs na\n"
            "tomada de decisões, aprendizado e atendimento profissional.\n\n"
            "Use o menu lateral para navegar entre as funcionalidades:"
        )
        desc.setAlignment(Qt.AlignCenter)
        desc.setWordWrap(True)
        desc.setStyleSheet(f"color: {COLORS['text']}; font-size: 14px; line-height: 1.6;")
        card_layout.addWidget(desc)

        # ── Recursos ──
        features = [
            ("✍️", "Correção de Texto",  "IA que corrige e profissionaliza suas mensagens"),
            ("🛡️", "Moderação IA",        "Sugestões de punições baseadas nas regras do servidor"),
            ("📚", "Curso de Staff",       "Aprenda moderação do zero com nosso curso completo"),
            ("📋", "Histórico",            "Acesse todas as interações anteriores"),
        ]

        feats_layout = QHBoxLayout()
        feats_layout.setSpacing(12)
        for icon, feat_title, feat_desc in features:
            feat_widget = QFrame()
            feat_widget.setObjectName("card")
            feat_widget.setStyleSheet(
                f"background-color: {COLORS['card2']}; border-radius: 10px; padding: 8px;"
            )
            fl = QVBoxLayout(feat_widget)
            fl.setSpacing(4)
            fl.setContentsMargins(12, 12, 12, 12)

            ic = QLabel(icon)
            ic.setStyleSheet("font-size: 24px;")
            ic.setAlignment(Qt.AlignCenter)
            fl.addWidget(ic)

            t = QLabel(feat_title)
            t.setStyleSheet(f"color: {COLORS['accent2']}; font-weight: 700; font-size: 12px;")
            t.setAlignment(Qt.AlignCenter)
            fl.addWidget(t)

            d = QLabel(feat_desc)
            d.setStyleSheet(f"color: {COLORS['text2']}; font-size: 11px;")
            d.setAlignment(Qt.AlignCenter)
            d.setWordWrap(True)
            fl.addWidget(d)

            feats_layout.addWidget(feat_widget)

        card_layout.addLayout(feats_layout)

        # Centralizar card
        center = QHBoxLayout()
        center.addStretch()
        center.addWidget(welcome_card)
        center.addStretch()
        layout.addLayout(center)
        layout.addStretch()
