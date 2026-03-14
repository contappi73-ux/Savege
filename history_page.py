"""
Página de Histórico — exibe interações anteriores com a IA.
"""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QListWidget, QListWidgetItem,
    QFrame, QTextEdit, QSplitter, QMessageBox,
    QComboBox
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont

from ui.styles import COLORS
from modules.history_manager import get_history, clear_history


class HistoryPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._history = []
        self._build_ui()

    def _build_ui(self):
        main = QVBoxLayout(self)
        main.setContentsMargins(28, 28, 28, 20)
        main.setSpacing(14)

        # ── Cabeçalho ──
        header = QHBoxLayout()

        title = QLabel("📋  Histórico")
        title.setStyleSheet(f"font-size: 20px; font-weight: 700; color: {COLORS['text']};")
        header.addWidget(title)
        header.addStretch()

        # Filtro
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["Todos", "Correção de Texto", "Moderação"])
        self.filter_combo.setFixedWidth(160)
        self.filter_combo.currentIndexChanged.connect(self._apply_filter)
        header.addWidget(self.filter_combo)

        btn_refresh = QPushButton("🔄 Atualizar")
        btn_refresh.setProperty("class", "secondary")
        btn_refresh.setFixedWidth(110)
        btn_refresh.clicked.connect(self.refresh)
        header.addWidget(btn_refresh)

        btn_clear = QPushButton("🗑️ Limpar Tudo")
        btn_clear.setProperty("class", "danger")
        btn_clear.setFixedWidth(130)
        btn_clear.clicked.connect(self._confirm_clear)
        header.addWidget(btn_clear)

        main.addLayout(header)

        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet(f"color: {COLORS['border']};")
        main.addWidget(sep)

        # ── Splitter ──
        splitter = QSplitter(Qt.Horizontal)
        splitter.setStyleSheet(f"""
            QSplitter::handle {{
                background: {COLORS['border']};
                width: 1px;
            }}
        """)

        # Lista de entradas
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 8, 0)

        list_title = QLabel("Entradas")
        list_title.setStyleSheet(f"color: {COLORS['text2']}; font-size: 12px; font-weight: 600; margin-bottom: 4px;")
        left_layout.addWidget(list_title)

        self.list_widget = QListWidget()
        self.list_widget.setStyleSheet(f"""
            QListWidget {{
                background: {COLORS['card']};
                border: 1px solid {COLORS['border']};
                border-radius: 10px;
            }}
            QListWidget::item {{
                background: {COLORS['card2']};
                border-radius: 8px;
                padding: 10px 12px;
                margin: 3px 4px;
                color: {COLORS['text']};
            }}
            QListWidget::item:selected {{ background: {COLORS['accent']}; color: white; }}
            QListWidget::item:hover {{ background: {COLORS['border']}; }}
        """)
        self.list_widget.currentItemChanged.connect(self._on_item_changed)
        left_layout.addWidget(self.list_widget, stretch=1)
        splitter.addWidget(left_widget)

        # Detalhe
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(8, 0, 0, 0)
        right_layout.setSpacing(10)

        detail_title = QLabel("Detalhes")
        detail_title.setStyleSheet(f"color: {COLORS['text2']}; font-size: 12px; font-weight: 600; margin-bottom: 4px;")
        right_layout.addWidget(detail_title)

        # Entrada
        lbl_in = QLabel("📥 Entrada:")
        lbl_in.setStyleSheet(f"color: {COLORS['accent2']}; font-weight: 600;")
        right_layout.addWidget(lbl_in)

        self.input_view = QTextEdit()
        self.input_view.setReadOnly(True)
        self.input_view.setMaximumHeight(130)
        right_layout.addWidget(self.input_view)

        # Saída
        lbl_out = QLabel("📤 Resposta da IA:")
        lbl_out.setStyleSheet(f"color: {COLORS['accent2']}; font-weight: 600;")
        right_layout.addWidget(lbl_out)

        self.output_view = QTextEdit()
        self.output_view.setReadOnly(True)
        right_layout.addWidget(self.output_view, stretch=1)

        # Botão copiar
        copy_row = QHBoxLayout()
        copy_row.addStretch()
        btn_copy = QPushButton("📋 Copiar Resposta")
        btn_copy.setProperty("class", "secondary")
        btn_copy.setFixedWidth(160)
        btn_copy.clicked.connect(self._copy_output)
        copy_row.addWidget(btn_copy)
        right_layout.addLayout(copy_row)

        splitter.addWidget(right_widget)
        splitter.setSizes([300, 500])
        main.addWidget(splitter, stretch=1)

        # Status
        self.status_label = QLabel("Carregando...")
        self.status_label.setStyleSheet(f"color: {COLORS['text2']}; font-size: 11px;")
        main.addWidget(self.status_label)

        self.refresh()

    def refresh(self):
        self._history = get_history()
        self._apply_filter()

    def _apply_filter(self):
        filt = self.filter_combo.currentText()
        self.list_widget.clear()
        self.input_view.clear()
        self.output_view.clear()

        filtered = []
        for entry in self._history:
            tipo = entry.get("tipo", "")
            if filt == "Correção de Texto" and tipo != "correcao":
                continue
            if filt == "Moderação" and tipo != "moderacao":
                continue
            filtered.append(entry)

        for entry in filtered:
            tipo = entry.get("tipo", "?")
            icon = "✍️" if tipo == "correcao" else "🛡️"
            data = entry.get("data", "")
            text = entry.get("entrada", "")
            preview = text[:50] + "..." if len(text) > 50 else text
            item = QListWidgetItem(f"{icon} [{data}]\n{preview}")
            item.setData(Qt.UserRole, entry)
            self.list_widget.addItem(item)

        self.status_label.setText(f"{len(filtered)} registro(s) encontrado(s)")

    def _on_item_changed(self, current, previous):
        if not current:
            return
        entry = current.data(Qt.UserRole)
        if entry:
            self.input_view.setPlainText(entry.get("entrada", ""))
            self.output_view.setPlainText(entry.get("saida", ""))

    def _copy_output(self):
        from PySide6.QtWidgets import QApplication
        text = self.output_view.toPlainText()
        if text:
            QApplication.clipboard().setText(text)
            self.status_label.setText("✅ Copiado!")

    def _confirm_clear(self):
        reply = QMessageBox.question(
            self, "Limpar Histórico",
            "Tem certeza que deseja apagar todo o histórico?\nEsta ação não pode ser desfeita.",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            clear_history()
            self.refresh()
