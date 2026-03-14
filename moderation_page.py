"""
Página de Moderação IA — análise de situações e sugestão de punições.
"""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTextEdit, QScrollArea, QFrame,
    QSizePolicy, QApplication, QTableWidget,
    QTableWidgetItem, QComboBox, QLineEdit,
    QDialog, QDialogButtonBox, QHeaderView, QMessageBox
)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont

from ui.styles import COLORS
from modules.ai_handler import analisar_moderacao
from modules.history_manager import add_to_history
from modules.file_system import load_json, save_json


# ──────────────── Worker Thread ────────────────
class ModerationWorker(QThread):
    finished = Signal(str, str)

    def __init__(self, situacao: str):
        super().__init__()
        self.situacao = situacao

    def run(self):
        result = analisar_moderacao(self.situacao)
        self.finished.emit(self.situacao, result)


# ──────────────── Chat Bubble ────────────────
class ChatBubble(QFrame):
    def __init__(self, text: str, is_user: bool, parent=None):
        super().__init__(parent)
        outer = QHBoxLayout(self)
        outer.setContentsMargins(0, 4, 0, 4)
        bubble = QLabel(text)
        bubble.setWordWrap(True)
        bubble.setTextInteractionFlags(Qt.TextSelectableByMouse)
        bubble.setMaximumWidth(580)
        bubble.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Minimum)
        if is_user:
            bubble.setStyleSheet(f"""
                background-color: {COLORS['accent3']};
                color: white;
                border-radius: 14px 14px 4px 14px;
                padding: 12px 16px; font-size: 13px;
            """)
            outer.addStretch()
            outer.addWidget(bubble)
        else:
            bubble.setStyleSheet(f"""
                background-color: {COLORS['card2']};
                color: {COLORS['text']};
                border-radius: 14px 14px 14px 4px;
                border: 1px solid {COLORS['border']};
                padding: 12px 16px; font-size: 13px;
            """)
            outer.addWidget(bubble)
            outer.addStretch()


# ──────────────── Dialog de Regra ────────────────
class RuleDialog(QDialog):
    def __init__(self, parent=None, tipo="", punicao=""):
        super().__init__(parent)
        self.setWindowTitle("Adicionar / Editar Regra")
        self.setFixedSize(400, 220)
        self.setStyleSheet(f"background: {COLORS['bg']}; color: {COLORS['text']};")

        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(20, 20, 20, 20)

        layout.addWidget(QLabel("Tipo de infração:"))
        self.tipo_input = QLineEdit(tipo)
        self.tipo_input.setPlaceholderText("ex: spam, insulto leve, racismo...")
        layout.addWidget(self.tipo_input)

        layout.addWidget(QLabel("Punição:"))
        self.punicao_input = QLineEdit(punicao)
        self.punicao_input.setPlaceholderText("ex: mute 1h, ban permanente, aviso...")
        layout.addWidget(self.punicao_input)

        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        layout.addWidget(btns)

    def get_values(self):
        return self.tipo_input.text().strip(), self.punicao_input.text().strip()


# ──────────────── Página ────────────────
class ModerationPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._worker = None
        self._loading_bubble = None
        self._build_ui()

    def _build_ui(self):
        main = QHBoxLayout(self)
        main.setContentsMargins(0, 0, 0, 0)
        main.setSpacing(0)

        # ── Painel Esquerdo (Chat) ──
        left = QWidget()
        left_layout = QVBoxLayout(left)
        left_layout.setContentsMargins(28, 28, 14, 20)
        left_layout.setSpacing(14)

        title = QLabel("🛡️  Moderação com IA")
        title.setStyleSheet(f"font-size: 20px; font-weight: 700; color: {COLORS['text']};")
        left_layout.addWidget(title)

        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet(f"color: {COLORS['border']};")
        left_layout.addWidget(sep)

        # Chat scroll
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setFrameShape(QFrame.NoFrame)

        self.chat_container = QWidget()
        self.chat_layout = QVBoxLayout(self.chat_container)
        self.chat_layout.setContentsMargins(8, 8, 8, 8)
        self.chat_layout.setSpacing(4)
        self.chat_layout.addStretch()
        self.scroll_area.setWidget(self.chat_container)
        left_layout.addWidget(self.scroll_area, stretch=1)

        self._add_ai_message(
            "Olá! 🛡️ Sou o Savegezinho AI! Descreva uma situação de moderação e receba uma sugestão de punição "
            "baseada nas regras configuradas.\n\n"
            "Exemplo: \"Um jogador ficou xingando outros jogadores no chat público.\"\n\n"
            "⚠️ Só respondo perguntas relacionadas à moderação de servidores."
        )

        # Input
        input_card = QFrame()
        input_card.setStyleSheet(
            f"background: {COLORS['card']}; border: 1px solid {COLORS['border']}; border-radius: 12px;"
        )
        il = QVBoxLayout(input_card)
        il.setContentsMargins(14, 14, 14, 14)
        il.setSpacing(10)

        self.input_field = QTextEdit()
        self.input_field.setPlaceholderText("Descreva a situação de moderação...")
        self.input_field.setMaximumHeight(100)
        self.input_field.setMinimumHeight(70)
        il.addWidget(self.input_field)

        btn_row = QHBoxLayout()
        self.btn_clear = QPushButton("Limpar")
        self.btn_clear.setProperty("class", "secondary")
        self.btn_clear.setFixedWidth(100)
        self.btn_clear.clicked.connect(self._clear_chat)
        btn_row.addWidget(self.btn_clear)
        btn_row.addStretch()

        self.btn_send = QPushButton("🛡️  Analisar")
        self.btn_send.setFixedWidth(130)
        self.btn_send.clicked.connect(self._send)
        btn_row.addWidget(self.btn_send)
        il.addLayout(btn_row)
        left_layout.addWidget(input_card)

        self.status_label = QLabel("")
        self.status_label.setStyleSheet(f"color: {COLORS['text2']}; font-size: 11px;")
        self.status_label.setAlignment(Qt.AlignRight)
        left_layout.addWidget(self.status_label)

        main.addWidget(left, stretch=3)

        # ── Painel Direito (Regras) ──
        right = QWidget()
        right.setStyleSheet(f"background: {COLORS['panel']}; border-left: 1px solid {COLORS['border']};")
        right_layout = QVBoxLayout(right)
        right_layout.setContentsMargins(16, 28, 20, 20)
        right_layout.setSpacing(12)

        rl_title = QLabel("📋  Regras do Servidor")
        rl_title.setStyleSheet(f"font-size: 15px; font-weight: 700; color: {COLORS['accent2']};")
        right_layout.addWidget(rl_title)

        rl_sub = QLabel("Gerencie as regras usadas pela IA")
        rl_sub.setStyleSheet(f"color: {COLORS['text2']}; font-size: 11px;")
        right_layout.addWidget(rl_sub)

        # Tabela de regras
        self.rules_table = QTableWidget()
        self.rules_table.setColumnCount(2)
        self.rules_table.setHorizontalHeaderLabels(["Infração", "Punição"])
        self.rules_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.rules_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.rules_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.rules_table.verticalHeader().setVisible(False)
        self.rules_table.setEditTriggers(QTableWidget.NoEditTriggers)
        right_layout.addWidget(self.rules_table, stretch=1)

        # Botões de gerenciar regras
        rb_row = QHBoxLayout()
        rb_row.setSpacing(8)

        btn_add = QPushButton("+ Adicionar")
        btn_add.setFixedHeight(32)
        btn_add.clicked.connect(self._add_rule)
        rb_row.addWidget(btn_add)

        btn_edit = QPushButton("✏️ Editar")
        btn_edit.setProperty("class", "secondary")
        btn_edit.setFixedHeight(32)
        btn_edit.clicked.connect(self._edit_rule)
        rb_row.addWidget(btn_edit)

        btn_del = QPushButton("🗑️ Remover")
        btn_del.setProperty("class", "danger")
        btn_del.setFixedHeight(32)
        btn_del.clicked.connect(self._delete_rule)
        rb_row.addWidget(btn_del)

        right_layout.addLayout(rb_row)

        # Texto livre
        rl_txt = QLabel("Regras em texto livre (complementar):")
        rl_txt.setStyleSheet(f"color: {COLORS['text2']}; font-size: 11px; margin-top: 8px;")
        right_layout.addWidget(rl_txt)

        self.rules_text = QTextEdit()
        self.rules_text.setMaximumHeight(100)
        self.rules_text.setPlaceholderText("Escreva regras adicionais em texto livre...")
        right_layout.addWidget(self.rules_text)

        btn_save_txt = QPushButton("💾  Salvar Regras")
        btn_save_txt.clicked.connect(self._save_rules_text)
        right_layout.addWidget(btn_save_txt)

        main.addWidget(right, stretch=2)

        # Carrega dados iniciais
        self._load_rules()
        self._load_rules_text()

    # ──────── Chat ────────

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

        self._loading_bubble = ChatBubble("⏳ Savegezinho AI analisando situação...", is_user=False)
        self.chat_layout.insertWidget(self.chat_layout.count() - 1, self._loading_bubble)
        self._scroll_to_bottom()

        self.btn_send.setEnabled(False)
        self.status_label.setText("Consultando Savegezinho AI...")

        self._worker = ModerationWorker(text)
        self._worker.finished.connect(self._on_done)
        self._worker.start()

    def _on_done(self, entrada: str, saida: str):
        if self._loading_bubble:
            self._loading_bubble.setParent(None)
            self._loading_bubble.deleteLater()
            self._loading_bubble = None

        self._add_ai_message(saida)
        self.btn_send.setEnabled(True)
        self.status_label.setText("")
        add_to_history("moderacao", entrada, saida)

    def _clear_chat(self):
        while self.chat_layout.count() > 1:
            item = self.chat_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
        self._add_ai_message("Chat limpo. Sou o Savegezinho AI — descreva uma nova situação de moderação.")

    # ──────── Regras ────────

    def _load_rules(self):
        rules = load_json("regras_est")
        if not isinstance(rules, list):
            rules = []
        self.rules_table.setRowCount(0)
        for r in rules:
            row = self.rules_table.rowCount()
            self.rules_table.insertRow(row)
            self.rules_table.setItem(row, 0, QTableWidgetItem(r.get("tipo", "")))
            self.rules_table.setItem(row, 1, QTableWidgetItem(r.get("punicao", "")))

    def _save_rules(self):
        rules = []
        for row in range(self.rules_table.rowCount()):
            t = self.rules_table.item(row, 0)
            p = self.rules_table.item(row, 1)
            if t and p:
                rules.append({"tipo": t.text(), "punicao": p.text()})
        save_json("regras_est", rules)

    def _add_rule(self):
        dlg = RuleDialog(self)
        if dlg.exec() == QDialog.Accepted:
            tipo, punicao = dlg.get_values()
            if tipo and punicao:
                row = self.rules_table.rowCount()
                self.rules_table.insertRow(row)
                self.rules_table.setItem(row, 0, QTableWidgetItem(tipo))
                self.rules_table.setItem(row, 1, QTableWidgetItem(punicao))
                self._save_rules()

    def _edit_rule(self):
        row = self.rules_table.currentRow()
        if row < 0:
            QMessageBox.information(self, "Info", "Selecione uma regra para editar.")
            return
        t = self.rules_table.item(row, 0)
        p = self.rules_table.item(row, 1)
        dlg = RuleDialog(self, t.text() if t else "", p.text() if p else "")
        if dlg.exec() == QDialog.Accepted:
            tipo, punicao = dlg.get_values()
            if tipo and punicao:
                self.rules_table.setItem(row, 0, QTableWidgetItem(tipo))
                self.rules_table.setItem(row, 1, QTableWidgetItem(punicao))
                self._save_rules()

    def _delete_rule(self):
        row = self.rules_table.currentRow()
        if row < 0:
            QMessageBox.information(self, "Info", "Selecione uma regra para remover.")
            return
        self.rules_table.removeRow(row)
        self._save_rules()

    def _load_rules_text(self):
        from modules.file_system import load_txt
        self.rules_text.setPlainText(load_txt("regras_txt"))

    def _save_rules_text(self):
        from modules.file_system import save_txt
        save_txt("regras_txt", self.rules_text.toPlainText())
        self.status_label.setText("✅ Regras salvas!")
