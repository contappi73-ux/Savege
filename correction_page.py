"""
Página de Correção de Texto — chat com IA corretora.
"""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTextEdit, QScrollArea, QFrame,
    QSizePolicy, QApplication
)
from PySide6.QtCore import Qt, QThread, Signal, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QFont

from ui.styles import COLORS
from modules.ai_handler import corrigir_texto
from modules.history_manager import add_to_history


# ──────────────── Worker Thread ────────────────
class CorrectWorker(QThread):
    finished = Signal(str, str)   # (entrada, saída)
    error    = Signal(str)

    def __init__(self, texto: str):
        super().__init__()
        self.texto = texto

    def run(self):
        result = corrigir_texto(self.texto)
        self.finished.emit(self.texto, result)


# ──────────────── Chat Bubble ────────────────
class ChatBubble(QFrame):
    def __init__(self, text: str, is_user: bool, parent=None):
        super().__init__(parent)
        self.is_user = is_user
        self._setup(text, is_user)

    def _setup(self, text: str, is_user: bool):
        outer = QHBoxLayout(self)
        outer.setContentsMargins(0, 4, 0, 4)

        bubble = QLabel(text)
        bubble.setWordWrap(True)
        bubble.setTextInteractionFlags(Qt.TextSelectableByMouse)
        bubble.setMaximumWidth(580)
        bubble.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)

        if is_user:
            bubble.setStyleSheet(f"""
                background-color: {COLORS['accent']};
                color: white;
                border-radius: 14px 14px 4px 14px;
                padding: 12px 16px;
                font-size: 13px;
            """)
            outer.addStretch()
            outer.addWidget(bubble)
        else:
            bubble.setStyleSheet(f"""
                background-color: {COLORS['card2']};
                color: {COLORS['text']};
                border-radius: 14px 14px 14px 4px;
                border: 1px solid {COLORS['border']};
                padding: 12px 16px;
                font-size: 13px;
            """)
            outer.addWidget(bubble)
            outer.addStretch()


# ──────────────── Página ────────────────
class CorrectionPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._last_input = ""
        self._last_output = ""
        self._worker = None
        self._build_ui()

    def _build_ui(self):
        main = QVBoxLayout(self)
        main.setContentsMargins(28, 28, 28, 20)
        main.setSpacing(16)

        # ── Cabeçalho ──
        header = QHBoxLayout()
        title = QLabel("✍️  Correção de Texto")
        title.setObjectName("title")
        title.setStyleSheet(f"font-size: 20px; font-weight: 700; color: {COLORS['text']};")
        header.addWidget(title)
        header.addStretch()

        subtitle = QLabel("IA que corrige e profissionaliza suas mensagens")
        subtitle.setStyleSheet(f"color: {COLORS['text2']}; font-size: 12px;")
        header.addWidget(subtitle)
        main.addLayout(header)

        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet(f"color: {COLORS['border']};")
        main.addWidget(sep)

        # ── Área de chat ──
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.NoFrame)
        self.scroll_area.setStyleSheet(f"background: transparent;")

        self.chat_container = QWidget()
        self.chat_layout = QVBoxLayout(self.chat_container)
        self.chat_layout.setContentsMargins(8, 8, 8, 8)
        self.chat_layout.setSpacing(4)
        self.chat_layout.addStretch()

        self.scroll_area.setWidget(self.chat_container)
        main.addWidget(self.scroll_area, stretch=1)

        # ── Mensagem de boas-vindas ──
        self._add_ai_message(
            "Olá! 👋 Sou o Savegezinho AI! Cole ou escreva abaixo qualquer texto que deseja corrigir e tornar mais profissional.\n\n"
            "Exemplos: mensagens de chat, respostas a tickets, avisos de moderação..."
        )

        # ── Área de input ──
        input_card = QFrame()
        input_card.setObjectName("card")
        input_card.setStyleSheet(
            f"background-color: {COLORS['card']}; border: 1px solid {COLORS['border']}; border-radius: 12px;"
        )
        input_layout = QVBoxLayout(input_card)
        input_layout.setContentsMargins(14, 14, 14, 14)
        input_layout.setSpacing(10)

        self.input_field = QTextEdit()
        self.input_field.setPlaceholderText("Digite ou cole o texto que deseja corrigir...")
        self.input_field.setMaximumHeight(110)
        self.input_field.setMinimumHeight(80)
        input_layout.addWidget(self.input_field)

        # Botões
        btn_row = QHBoxLayout()
        btn_row.setSpacing(10)

        self.btn_clear = QPushButton("Limpar Chat")
        self.btn_clear.setProperty("class", "secondary")
        self.btn_clear.setFixedWidth(120)
        self.btn_clear.clicked.connect(self._clear_chat)
        btn_row.addWidget(self.btn_clear)

        btn_row.addStretch()

        self.btn_copy = QPushButton("📋  Copiar Última")
        self.btn_copy.setProperty("class", "secondary")
        self.btn_copy.setFixedWidth(150)
        self.btn_copy.clicked.connect(self._copy_last)
        btn_row.addWidget(self.btn_copy)

        self.btn_send = QPushButton("✍️  Corrigir")
        self.btn_send.setFixedWidth(130)
        self.btn_send.clicked.connect(self._send)
        btn_row.addWidget(self.btn_send)

        input_layout.addLayout(btn_row)
        main.addWidget(input_card)

        # ── Status ──
        self.status_label = QLabel("")
        self.status_label.setStyleSheet(f"color: {COLORS['text2']}; font-size: 11px;")
        self.status_label.setAlignment(Qt.AlignRight)
        main.addWidget(self.status_label)

    def _add_user_message(self, text: str):
        bubble = ChatBubble(text, is_user=True)
        self.chat_layout.insertWidget(self.chat_layout.count() - 1, bubble)
        self._scroll_to_bottom()

    def _add_ai_message(self, text: str):
        bubble = ChatBubble(text, is_user=False)
        self.chat_layout.insertWidget(self.chat_layout.count() - 1, bubble)
        self._scroll_to_bottom()

    def _scroll_to_bottom(self):
        from PySide6.QtCore import QTimer
        QTimer.singleShot(50, lambda: self.scroll_area.verticalScrollBar().setValue(
            self.scroll_area.verticalScrollBar().maximum()
        ))

    def _send(self):
        text = self.input_field.toPlainText().strip()
        if not text:
            return

        self.input_field.clear()
        self._add_user_message(text)

        # Loading indicator
        self._loading_bubble = ChatBubble("⏳ Savegezinho AI corrigindo...", is_user=False)
        self.chat_layout.insertWidget(self.chat_layout.count() - 1, self._loading_bubble)
        self._scroll_to_bottom()

        self.btn_send.setEnabled(False)
        self.status_label.setText("Processando...")

        self._worker = CorrectWorker(text)
        self._worker.finished.connect(self._on_done)
        self._worker.start()

    def _on_done(self, entrada: str, saida: str):
        self._last_input = entrada
        self._last_output = saida

        # Remove loading
        self._loading_bubble.setParent(None)
        self._loading_bubble.deleteLater()

        self._add_ai_message(saida)
        self.btn_send.setEnabled(True)
        self.status_label.setText("")

        # Salva no histórico
        add_to_history("correcao", entrada, saida)

    def _copy_last(self):
        if self._last_output:
            QApplication.clipboard().setText(self._last_output)
            self.status_label.setText("✅ Copiado para a área de transferência!")
        else:
            self.status_label.setText("Nenhuma resposta para copiar.")

    def _clear_chat(self):
        # Remove todos os widgets do chat, preservando o stretch
        while self.chat_layout.count() > 1:
            item = self.chat_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self._last_input = ""
        self._last_output = ""
        self._add_ai_message(
            "Chat limpo. ✨ Sou o Savegezinho AI — digite um novo texto para corrigir."
        )
