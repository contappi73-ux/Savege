"""
Página de Configurações do Savege Helper.
IA gerenciada internamente — sem necessidade de API key do usuário.
"""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QCheckBox, QMessageBox,
    QSpacerItem, QSizePolicy
)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont

from ui.styles import COLORS
from modules.config_manager import get_config, save_config, set_start_with_windows


# Thread para testar a IA sem travar a UI
class AITestThread(QThread):
    result = Signal(bool, str)

    def run(self):
        try:
            from modules.ai_handler import _call_gemini, IDENTITY_BLOCK
            resp = _call_gemini(IDENTITY_BLOCK, "Diga apenas: OK", max_retries=3)
            if resp and "❌" not in resp:
                self.result.emit(True, resp)
            else:
                self.result.emit(False, resp)
        except Exception as e:
            self.result.emit(False, str(e))


class SettingsPage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._test_thread = None
        self._build_ui()
        self._load_config()

    def _make_card(self, title: str, subtitle: str = "") -> tuple[QFrame, QVBoxLayout]:
        card = QFrame()
        card.setObjectName("card")
        card.setStyleSheet(
            f"background: {COLORS['card']}; border: 1px solid {COLORS['border']}; border-radius: 12px;"
        )
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(10)

        t = QLabel(title)
        t.setStyleSheet(f"font-size: 15px; font-weight: 700; color: {COLORS['text']};")
        layout.addWidget(t)

        if subtitle:
            s = QLabel(subtitle)
            s.setStyleSheet(f"font-size: 12px; color: {COLORS['text2']};")
            s.setWordWrap(True)
            layout.addWidget(s)

        return card, layout

    def _build_ui(self):
        main = QVBoxLayout(self)
        main.setContentsMargins(40, 32, 40, 32)
        main.setSpacing(20)

        # ── Título ──
        title = QLabel("⚙️  Configurações")
        title.setStyleSheet(f"font-size: 22px; font-weight: 700; color: {COLORS['text']};")
        main.addWidget(title)

        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet(f"color: {COLORS['border']};")
        main.addWidget(sep)

        # ── Card: Savegezinho AI ──
        ai_card, ai_layout = self._make_card(
            "🤖 Savegezinho AI",
            "A inteligência artificial está integrada ao aplicativo e não requer nenhuma configuração manual."
        )

        # Status da IA
        status_row = QHBoxLayout()
        status_icon = QLabel("✅")
        status_icon.setStyleSheet("font-size: 18px;")
        status_row.addWidget(status_icon)

        status_text = QLabel("Savegezinho AI ativo e pronto para uso")
        status_text.setStyleSheet(f"color: {COLORS['success']}; font-size: 13px; font-weight: 600;")
        status_row.addWidget(status_text)
        status_row.addStretch()
        ai_layout.addLayout(status_row)

        # Info de failover
        failover_label = QLabel(
            "🔄  Sistema com múltiplas conexões redundantes — troca automática em caso de falha."
        )
        failover_label.setStyleSheet(f"color: {COLORS['text2']}; font-size: 12px;")
        failover_label.setWordWrap(True)
        ai_layout.addWidget(failover_label)

        # Botão testar
        btn_row = QHBoxLayout()
        btn_row.addStretch()
        self.btn_test = QPushButton("🧪  Testar Savegezinho AI")
        self.btn_test.setProperty("class", "secondary")
        self.btn_test.setFixedWidth(200)
        self.btn_test.clicked.connect(self._test_ai)
        btn_row.addWidget(self.btn_test)
        ai_layout.addLayout(btn_row)

        self.ai_status_label = QLabel("")
        self.ai_status_label.setStyleSheet(f"color: {COLORS['text2']}; font-size: 11px;")
        self.ai_status_label.setAlignment(Qt.AlignRight)
        ai_layout.addWidget(self.ai_status_label)

        main.addWidget(ai_card)

        # ── Card: Sistema ──
        sys_card, sys_layout = self._make_card(
            "🖥️ Configurações do Sistema",
            "Opções de inicialização e comportamento do aplicativo"
        )

        self.chk_start_windows = QCheckBox("Iniciar com o Windows")
        self.chk_start_windows.setStyleSheet(f"color: {COLORS['text']}; font-size: 13px;")
        sys_layout.addWidget(self.chk_start_windows)

        self.chk_start_admin = QCheckBox("Iniciar como Administrador")
        self.chk_start_admin.setStyleSheet(f"color: {COLORS['text']}; font-size: 13px;")
        sys_layout.addWidget(self.chk_start_admin)

        sys_note = QLabel("⚠️ Iniciar como administrador solicita UAC na próxima abertura.")
        sys_note.setStyleSheet(f"color: {COLORS['warning']}; font-size: 11px;")
        sys_layout.addWidget(sys_note)

        main.addWidget(sys_card)

        # ── Card: Sobre ──
        info_card, info_layout = self._make_card("ℹ️ Sobre o Aplicativo")

        info_items = [
            ("Aplicativo",      "Savege Helper PD"),
            ("Versão",          "1.1.0"),
            ("Tecnologia",      "Python + PySide6"),
            ("IA Integrada",    "Savegezinho AI"),
            ("Desenvolvido por","Savege Team"),
        ]

        for label, value in info_items:
            row = QHBoxLayout()
            l = QLabel(label + ":")
            l.setStyleSheet(f"color: {COLORS['text2']}; font-size: 12px; min-width: 140px;")
            v = QLabel(value)
            v.setStyleSheet(
                f"color: {COLORS['accent2'] if label == 'IA Integrada' else COLORS['text']}; font-size: 12px; font-weight: {'700' if label == 'IA Integrada' else '400'};"
            )
            row.addWidget(l)
            row.addWidget(v)
            row.addStretch()
            info_layout.addLayout(row)

        main.addWidget(info_card)

        # ── Botão Salvar ──
        save_row = QHBoxLayout()
        save_row.addStretch()

        self.status_label = QLabel("")
        self.status_label.setStyleSheet(f"color: {COLORS['success']}; font-size: 12px;")
        save_row.addWidget(self.status_label)

        btn_save = QPushButton("💾  Salvar Configurações")
        btn_save.setFixedWidth(200)
        btn_save.clicked.connect(self._save)
        save_row.addWidget(btn_save)

        main.addLayout(save_row)
        main.addStretch()

    def _load_config(self):
        config = get_config()
        self.chk_start_windows.setChecked(config.get("start_with_windows", False))
        self.chk_start_admin.setChecked(config.get("start_as_admin", False))

    def _save(self):
        config = get_config()
        config["start_with_windows"] = self.chk_start_windows.isChecked()
        config["start_as_admin"]     = self.chk_start_admin.isChecked()
        save_config(config)

        try:
            set_start_with_windows(config["start_with_windows"])
        except Exception:
            pass

        self.status_label.setText("✅ Configurações salvas!")
        from PySide6.QtCore import QTimer
        QTimer.singleShot(3000, lambda: self.status_label.setText(""))

    def _test_ai(self):
        self.btn_test.setEnabled(False)
        self.ai_status_label.setText("⏳ Testando Savegezinho AI...")

        self._test_thread = AITestThread()
        self._test_thread.result.connect(self._on_test_result)
        self._test_thread.start()

    def _on_test_result(self, success: bool, message: str):
        self.btn_test.setEnabled(True)
        if success:
            self.ai_status_label.setText("✅ Savegezinho AI respondendo normalmente!")
            QMessageBox.information(
                self, "Teste bem-sucedido",
                "✅ Savegezinho AI está ativo e respondendo!\nTodas as funções de IA estão disponíveis."
            )
        else:
            self.ai_status_label.setText("❌ Savegezinho AI indisponível no momento")
            QMessageBox.warning(
                self, "Falha no teste",
                f"❌ Não foi possível conectar ao Savegezinho AI.\n\nVerifique sua conexão com a internet.\n\nDetalhe: {message}"
            )
        from PySide6.QtCore import QTimer
        QTimer.singleShot(5000, lambda: self.ai_status_label.setText(""))
