"""
Widget de Respostas Rápidas — pode ser embutido em qualquer página.
"""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QListWidget, QListWidgetItem,
    QFrame, QDialog, QLineEdit, QTextEdit,
    QDialogButtonBox, QMenu, QMessageBox, QApplication
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QAction

from ui.styles import COLORS
from modules.quick_responses import (
    get_quick_responses, add_quick_response,
    delete_quick_response, update_quick_response
)


class AddEditDialog(QDialog):
    def __init__(self, parent=None, titulo="", texto=""):
        super().__init__(parent)
        self.setWindowTitle("Resposta Rápida")
        self.setFixedSize(440, 280)
        self.setStyleSheet(f"background: {COLORS['bg']}; color: {COLORS['text']};")

        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(20, 20, 20, 20)

        layout.addWidget(QLabel("Título (identificador):"))
        self.titulo_input = QLineEdit(titulo)
        self.titulo_input.setPlaceholderText("ex: Boas-vindas ao ticket, Aviso de spam...")
        layout.addWidget(self.titulo_input)

        layout.addWidget(QLabel("Texto da resposta:"))
        self.texto_input = QTextEdit(texto)
        self.texto_input.setPlaceholderText("Digite o texto completo da resposta...")
        layout.addWidget(self.texto_input, stretch=1)

        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        layout.addWidget(btns)

    def get_values(self):
        return self.titulo_input.text().strip(), self.texto_input.toPlainText().strip()


class QuickResponsesWidget(QWidget):
    """Widget standalone de respostas rápidas."""

    response_selected = Signal(str)   # emite o texto ao selecionar

    def __init__(self, parent=None):
        super().__init__(parent)
        self._build_ui()
        self.refresh()

    def _build_ui(self):
        main = QVBoxLayout(self)
        main.setContentsMargins(28, 28, 28, 20)
        main.setSpacing(14)

        # Cabeçalho
        header = QHBoxLayout()
        title = QLabel("⚡  Respostas Rápidas")
        title.setStyleSheet(f"font-size: 20px; font-weight: 700; color: {COLORS['text']};")
        header.addWidget(title)
        header.addStretch()

        btn_new = QPushButton("+ Nova Resposta")
        btn_new.setFixedWidth(150)
        btn_new.clicked.connect(self._add)
        header.addWidget(btn_new)

        main.addLayout(header)

        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet(f"color: {COLORS['border']};")
        main.addWidget(sep)

        info = QLabel("💡 Clique com o botão direito em uma resposta para editá-la ou excluí-la.")
        info.setStyleSheet(f"color: {COLORS['text2']}; font-size: 12px;")
        main.addWidget(info)

        # Split: lista + preview
        content = QHBoxLayout()
        content.setSpacing(16)

        # Lista
        left = QVBoxLayout()
        lbl = QLabel("Suas respostas:")
        lbl.setStyleSheet(f"color: {COLORS['text2']}; font-size: 12px; font-weight: 600;")
        left.addWidget(lbl)

        self.list_widget = QListWidget()
        self.list_widget.setContextMenuPolicy(Qt.CustomContextMenu)
        self.list_widget.customContextMenuRequested.connect(self._context_menu)
        self.list_widget.currentItemChanged.connect(self._on_select)
        left.addWidget(self.list_widget, stretch=1)

        btn_row = QHBoxLayout()
        btn_use = QPushButton("✅ Usar Resposta")
        btn_use.clicked.connect(self._use)
        btn_row.addWidget(btn_use)
        left.addLayout(btn_row)
        content.addLayout(left, stretch=1)

        # Preview
        right = QVBoxLayout()
        lbl2 = QLabel("Preview:")
        lbl2.setStyleSheet(f"color: {COLORS['text2']}; font-size: 12px; font-weight: 600;")
        right.addWidget(lbl2)

        self.preview = QTextEdit()
        self.preview.setReadOnly(True)
        self.preview.setPlaceholderText("Selecione uma resposta para visualizar...")
        right.addWidget(self.preview, stretch=1)

        btn_copy = QPushButton("📋 Copiar Texto")
        btn_copy.setProperty("class", "secondary")
        btn_copy.clicked.connect(self._copy)
        right.addWidget(btn_copy)

        content.addLayout(right, stretch=1)
        main.addLayout(content, stretch=1)

        self.status_label = QLabel("")
        self.status_label.setStyleSheet(f"color: {COLORS['success']}; font-size: 11px;")
        main.addWidget(self.status_label)

    def refresh(self):
        self.list_widget.clear()
        for resp in get_quick_responses():
            item = QListWidgetItem(resp.get("titulo", "Sem título"))
            item.setData(Qt.UserRole, resp)
            self.list_widget.addItem(item)

    def _on_select(self, current, previous):
        if current:
            resp = current.data(Qt.UserRole)
            self.preview.setPlainText(resp.get("texto", ""))

    def _add(self):
        dlg = AddEditDialog(self)
        if dlg.exec() == QDialog.Accepted:
            titulo, texto = dlg.get_values()
            if titulo and texto:
                add_quick_response(titulo, texto)
                self.refresh()
                self.status_label.setText("✅ Resposta adicionada!")

    def _context_menu(self, pos):
        item = self.list_widget.itemAt(pos)
        if not item:
            return

        idx = self.list_widget.row(item)
        menu = QMenu(self)
        menu.setStyleSheet(f"""
            QMenu {{
                background: {COLORS['card2']};
                border: 1px solid {COLORS['border']};
                border-radius: 8px;
                padding: 4px;
            }}
            QMenu::item {{
                padding: 8px 16px;
                border-radius: 6px;
                color: {COLORS['text']};
            }}
            QMenu::item:selected {{ background: {COLORS['accent']}; }}
        """)

        act_edit   = QAction("✏️  Editar", self)
        act_delete = QAction("🗑️  Excluir", self)

        act_edit.triggered.connect(lambda: self._edit(idx))
        act_delete.triggered.connect(lambda: self._delete(idx))

        menu.addAction(act_edit)
        menu.addSeparator()
        menu.addAction(act_delete)
        menu.exec(self.list_widget.viewport().mapToGlobal(pos))

    def _edit(self, idx: int):
        resps = get_quick_responses()
        if 0 <= idx < len(resps):
            r = resps[idx]
            dlg = AddEditDialog(self, r.get("titulo", ""), r.get("texto", ""))
            if dlg.exec() == QDialog.Accepted:
                titulo, texto = dlg.get_values()
                if titulo and texto:
                    update_quick_response(idx, titulo, texto)
                    self.refresh()
                    self.status_label.setText("✅ Resposta atualizada!")

    def _delete(self, idx: int):
        reply = QMessageBox.question(
            self, "Excluir", "Deseja excluir esta resposta rápida?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            delete_quick_response(idx)
            self.preview.clear()
            self.refresh()
            self.status_label.setText("🗑️ Resposta excluída.")

    def _use(self):
        item = self.list_widget.currentItem()
        if item:
            resp = item.data(Qt.UserRole)
            text = resp.get("texto", "")
            self.response_selected.emit(text)
            self.status_label.setText("✅ Resposta selecionada!")

    def _copy(self):
        text = self.preview.toPlainText()
        if text:
            QApplication.clipboard().setText(text)
            self.status_label.setText("📋 Copiado!")
