"""
Página do Curso de Staff — módulo educacional completo.
"""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QScrollArea, QFrame, QListWidget,
    QListWidgetItem, QSplitter, QTextBrowser
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont

from ui.styles import COLORS

# ══════════════════════════════════════════
# CONTEÚDO DO CURSO
# ══════════════════════════════════════════

COURSE_MODULES = [
    {
        "id": "intro",
        "titulo": "🎓 Inicialização — Boas-Vindas",
        "conteudo": """<h2 style="color:#9d5cf5">Bem-vindo ao Curso de Staff</h2>
<p style="font-size:14px; line-height:1.8">
Este material foi criado para ajudar principalmente quem ainda não tem muita experiência na área 
de moderação e atendimento dentro da comunidade.
</p>

<p style="font-size:14px; line-height:1.8">
Aqui você aprenderá:
</p>

<ul style="font-size:14px; line-height:2">
<li>📌 Regras básicas de staff</li>
<li>🎫 Atendimento de tickets</li>
<li>🔍 Análise de situações</li>
<li>⚖️ Aplicação correta de punições</li>
</ul>

<p style="font-size:14px; line-height:1.8; color:#9090b0">
<em>Use o menu lateral para navegar entre os módulos do curso. 
Recomendamos seguir a ordem para melhor aprendizado.</em>
</p>
"""
    },
    {
        "id": "pilar1",
        "titulo": "📌 Pilar 1 — Regras Básicas",
        "conteudo": """<h2 style="color:#9d5cf5">Pilar 1 — Regras Básicas de Staff</h2>

<h3 style="color:#e2e2f0">Princípios Fundamentais</h3>
<p style="font-size:14px; line-height:1.8">
Todo staff deve seguir princípios básicos que garantem uma moderação justa e eficiente:
</p>

<ul style="font-size:14px; line-height:2">
<li>🚫 <strong>Não abuse do poder de staff</strong> — Seu cargo é para servir a comunidade, não para benefício próprio.</li>
<li>🔍 <strong>Analise as situações antes de punir</strong> — Nunca tome decisões precipitadas. Colha informações antes de agir.</li>
<li>👔 <strong>Mantenha postura profissional</strong> — Você representa o servidor. Seja sempre educado e objetivo.</li>
<li>📸 <strong>Verifique as provas</strong> — Nunca puna alguém sem evidências concretas. Prints, logs e testemunhos são essenciais.</li>
</ul>

<hr style="border-color: #2a2a3d; margin: 20px 0">

<h3 style="color:#e2e2f0">Exemplo Prático — Reclamação de Ban Injusto</h3>

<p style="font-size:14px; line-height:1.8">
Um jogador entra em contato reclamando que foi banido injustamente.
</p>

<div style="background:#252535; border-radius:8px; padding:16px; margin:12px 0">
<p style="color:#9d5cf5; font-weight:bold; margin:0 0 8px 0">✅ Procedimento Correto:</p>
<ol style="font-size:14px; line-height:2; margin:0">
<li><strong>Cumprimente educadamente</strong> — "Olá! Como posso ajudá-lo?"</li>
<li><strong>Peça informações</strong> — "Qual é o seu nick? Em qual servidor ocorreu?"</li>
<li><strong>Verifique os registros</strong> — Consulte os logs de punição do sistema</li>
<li><strong>Analise as provas</strong> — Veja o que motivou o ban</li>
<li><strong>Tome a decisão correta</strong> — Mantenha ou reverta conforme os fatos</li>
</ol>
</div>

<div style="background:#1a1a2e; border-left: 3px solid #ef4444; padding:12px; border-radius:4px; margin:12px 0">
<p style="color:#ef4444; font-weight:bold; margin:0 0 6px 0">❌ Erros Comuns</p>
<p style="font-size:13px; color:#e2e2f0; margin:0">
Ignorar o jogador, banir por impulso sem provas, defender o staff que puniu sem verificar os fatos,
ou ser rude ao responder — tudo isso compromete a reputação do servidor.
</p>
</div>
"""
    },
    {
        "id": "pilar2",
        "titulo": "🎫 Pilar 2 — Tickets",
        "conteudo": """<h2 style="color:#9d5cf5">Pilar 2 — Atendimento de Tickets</h2>

<h3 style="color:#e2e2f0">Como Responder Tickets Corretamente</h3>
<ul style="font-size:14px; line-height:2">
<li>📝 <strong>Leia com atenção</strong> o ticket completo antes de responder</li>
<li>✍️ <strong>Use linguagem clara e profissional</strong> — sem gírias ou abreviações excessivas</li>
<li>⏱️ <strong>Seja objetivo</strong> — responda diretamente ao que foi solicitado</li>
<li>🚫 <strong>Não interfira em ticket de outro staff</strong> sem autorização</li>
<li>📸 <strong>Peça provas quando necessário</strong> — print, vídeo, logs</li>
</ul>

<hr style="border-color: #2a2a3d; margin: 20px 0">

<h3 style="color:#e2e2f0">Tipos de Tickets</h3>

<div style="display:grid; gap:10px; margin:12px 0">

<div style="background:#252535; border-radius:8px; padding:14px; margin-bottom:10px">
<p style="color:#22c55e; font-weight:bold; margin:0 0 6px 0">❓ Dúvidas</p>
<p style="font-size:13px; color:#e2e2f0; margin:0">
Responda de forma clara e completa. Se não souber a resposta, diga que vai verificar.
Nunca invente informações. <em>"Vou verificar isso e te retorno em breve."</em>
</p>
</div>

<div style="background:#252535; border-radius:8px; padding:14px; margin-bottom:10px">
<p style="color:#f59e0b; font-weight:bold; margin:0 0 6px 0">🐛 Bugs</p>
<p style="font-size:13px; color:#e2e2f0; margin:0">
Colete o máximo de informações: quando ocorreu, como reproduzir, prints.
Encaminhe para o setor técnico se necessário.
</p>
</div>

<div style="background:#252535; border-radius:8px; padding:14px; margin-bottom:10px">
<p style="color:#ef4444; font-weight:bold; margin:0 0 6px 0">🚨 Denúncias</p>
<p style="font-size:13px; color:#e2e2f0; margin:0">
Solicite provas (prints, vídeos). Investigue com calma. Não tome partido sem provas suficientes.
Comunique o denunciante sobre a decisão final.
</p>
</div>

<div style="background:#252535; border-radius:8px; padding:14px; margin-bottom:10px">
<p style="color:#9d5cf5; font-weight:bold; margin:0 0 6px 0">⚖️ Banimentos / Punições</p>
<p style="font-size:13px; color:#e2e2f0; margin:0">
Verifique os logs. Analise se a punição foi justa. Converse com o staff que puniu se necessário.
Escale para superiores em casos complexos.
</p>
</div>

</div>

<div style="background:#1a1a2e; border-left: 3px solid #9d5cf5; padding:12px; border-radius:4px">
<p style="color:#9d5cf5; font-weight:bold; margin:0 0 6px 0">💡 Dica Profissional</p>
<p style="font-size:13px; color:#e2e2f0; margin:0">
Sempre encerre o ticket informando o desfecho ao usuário. 
Nunca feche um ticket sem dar uma resposta satisfatória.
</p>
</div>
"""
    },
    {
        "id": "pilar3",
        "titulo": "👥 Pilar 3 — Conduta na Comunidade",
        "conteudo": """<h2 style="color:#9d5cf5">Pilar 3 — Conduta na Comunidade</h2>

<p style="font-size:14px; line-height:1.8">
Um staff é o rosto do servidor. Sua conduta dentro e fora dos canais oficiais impacta diretamente
a percepção que a comunidade tem da administração.
</p>

<h3 style="color:#e2e2f0">Regras de Conduta</h3>

<div style="background:#252535; border-radius:8px; padding:16px; margin:12px 0">
<ul style="font-size:14px; line-height:2.2; margin:0">
<li>🤝 <strong>Staff representa o servidor</strong> — Sua postura é reflexo da gestão</li>
<li>🚫 <strong>Evite discussões públicas</strong> — Nunca discuta com membros nos canais gerais</li>
<li>⚖️ <strong>Evite favoritismo</strong> — Trate todos igualmente, sejam amigos ou desconhecidos</li>
<li>📱 <strong>Mantenha postura no Discord</strong> — Não faça spam, não use memes inapropriados</li>
<li>🎮 <strong>Mantenha postura no jogo</strong> — Não vaze situações de moderação para outros jogadores</li>
<li>🔒 <strong>Respeite a confidencialidade</strong> — Não compartilhe logs e informações privadas</li>
</ul>
</div>

<h3 style="color:#e2e2f0">Situações Difíceis</h3>

<div style="background:#1a1a2e; border-left: 3px solid #f59e0b; padding:14px; border-radius:4px; margin:12px 0">
<p style="color:#f59e0b; font-weight:bold; margin:0 0 8px 0">⚠️ Quando um membro reclamar de você</p>
<ol style="font-size:13px; color:#e2e2f0; line-height:1.9; margin:0">
<li>Mantenha a calma. Não reaja defensivamente.</li>
<li>Peça que abra um ticket formal para análise imparcial.</li>
<li>Não se auto-julgue — deixe um staff superior avaliar.</li>
<li>Colabore com a investigação de forma transparente.</li>
</ol>
</div>

<div style="background:#1a1a2e; border-left: 3px solid #22c55e; padding:14px; border-radius:4px; margin:12px 0">
<p style="color:#22c55e; font-weight:bold; margin:0 0 8px 0">✅ Boa Convivência</p>
<p style="font-size:13px; color:#e2e2f0; margin:0; line-height:1.8">
Ajude outros staffs quando possível. Compartilhe conhecimento. 
Reporte problemas internos pelos canais corretos. 
Uma equipe unida faz um servidor forte.
</p>
</div>
"""
    },
    {
        "id": "pilar4",
        "titulo": "⚖️ Pilar 4 — Aplicação de Punições",
        "conteudo": """<h2 style="color:#9d5cf5">Pilar 4 — Aplicação de Punições</h2>

<p style="font-size:14px; line-height:1.8">
Aplicar punições é uma das responsabilidades mais sérias do staff. Uma punição injusta pode 
expulsar bons membros; uma punição omissa encoraja comportamentos tóxicos.
</p>

<h3 style="color:#e2e2f0">Princípios da Punição Justa</h3>

<ul style="font-size:14px; line-height:2.2">
<li>📸 <strong>Analise as provas</strong> — Nunca puna sem evidências concretas</li>
<li>🔄 <strong>Considere a reincidência</strong> — Primeira vez é diferente de quem reincide</li>
<li>📈 <strong>Siga a escada de punições</strong> — Aviso → Mute → Kick → Ban temporário → Ban permanente</li>
<li>👑 <strong>Escale quando necessário</strong> — Bans permanentes geralmente precisam de aprovação superior</li>
<li>📝 <strong>Documente tudo</strong> — Registre o motivo da punição no sistema</li>
</ul>

<hr style="border-color: #2a2a3d; margin: 20px 0">

<h3 style="color:#e2e2f0">Tabela de Referência de Punições</h3>

<div style="background:#252535; border-radius:8px; padding:16px; margin:12px 0">
<table style="width:100%; border-collapse:collapse; font-size:13px">
<tr style="border-bottom: 1px solid #2a2a3d">
<th style="text-align:left; padding:8px; color:#9d5cf5">Infração</th>
<th style="text-align:left; padding:8px; color:#9d5cf5">1ª vez</th>
<th style="text-align:left; padding:8px; color:#9d5cf5">Reincidência</th>
</tr>
<tr style="border-bottom: 1px solid #2a2a3d">
<td style="padding:8px; color:#e2e2f0">Spam no chat</td>
<td style="padding:8px; color:#f59e0b">Aviso</td>
<td style="padding:8px; color:#ef4444">Mute 1h</td>
</tr>
<tr style="border-bottom: 1px solid #2a2a3d">
<td style="padding:8px; color:#e2e2f0">Insulto leve</td>
<td style="padding:8px; color:#f59e0b">Aviso</td>
<td style="padding:8px; color:#ef4444">Mute 24h</td>
</tr>
<tr style="border-bottom: 1px solid #2a2a3d">
<td style="padding:8px; color:#e2e2f0">Insulto grave</td>
<td style="padding:8px; color:#ef4444">Mute 24h</td>
<td style="padding:8px; color:#ef4444">Mute 7 dias</td>
</tr>
<tr style="border-bottom: 1px solid #2a2a3d">
<td style="padding:8px; color:#e2e2f0">Flood / propaganda</td>
<td style="padding:8px; color:#ef4444">Kick</td>
<td style="padding:8px; color:#ef4444">Ban temp.</td>
</tr>
<tr>
<td style="padding:8px; color:#e2e2f0">Racismo / discurso de ódio</td>
<td style="padding:8px; color:#ef4444">Ban permanente</td>
<td style="padding:8px; color:#ef4444">Ban permanente</td>
</tr>
</table>
</div>

<div style="background:#1a1a2e; border-left: 3px solid #9d5cf5; padding:14px; border-radius:4px">
<p style="color:#9d5cf5; font-weight:bold; margin:0 0 6px 0">💡 Lembre-se</p>
<p style="font-size:13px; color:#e2e2f0; margin:0; line-height:1.8">
A tabela acima é um guia geral. Cada situação é única. Use seu julgamento e,
em caso de dúvida, consulte um staff superior antes de aplicar punições severas.
</p>
</div>
"""
    },
    {
        "id": "pilar5",
        "titulo": "🏆 Pilar 5 — Conclusão",
        "conteudo": """<h2 style="color:#9d5cf5">Pilar 5 — Conclusão do Curso</h2>

<p style="font-size:14px; line-height:1.8">
Parabéns por concluir o Curso de Staff do Savege Helper! 🎉
</p>

<h3 style="color:#e2e2f0">Resumo dos Pilares</h3>

<div style="display:grid; gap:10px; margin:16px 0">

<div style="background:#252535; border-radius:8px; padding:14px; border-left: 3px solid #9d5cf5; margin-bottom:8px">
<p style="color:#9d5cf5; font-weight:bold; margin:0 0 4px 0">📌 Pilar 1 — Regras Básicas</p>
<p style="font-size:13px; color:#9090b0; margin:0">Não abuse do poder, analise antes de agir, verifique provas.</p>
</div>

<div style="background:#252535; border-radius:8px; padding:14px; border-left: 3px solid #22c55e; margin-bottom:8px">
<p style="color:#22c55e; font-weight:bold; margin:0 0 4px 0">🎫 Pilar 2 — Tickets</p>
<p style="font-size:13px; color:#9090b0; margin:0">Responda com clareza, não interfira em tickets alheios, colete provas.</p>
</div>

<div style="background:#252535; border-radius:8px; padding:14px; border-left: 3px solid #f59e0b; margin-bottom:8px">
<p style="color:#f59e0b; font-weight:bold; margin:0 0 4px 0">👥 Pilar 3 — Conduta</p>
<p style="font-size:13px; color:#9090b0; margin:0">Profissionalismo, imparcialidade, sem favoritismo.</p>
</div>

<div style="background:#252535; border-radius:8px; padding:14px; border-left: 3px solid #ef4444; margin-bottom:8px">
<p style="color:#ef4444; font-weight:bold; margin:0 0 4px 0">⚖️ Pilar 4 — Punições</p>
<p style="font-size:13px; color:#9090b0; margin:0">Punições justas, progressivas, documentadas e com aprovação quando necessário.</p>
</div>

</div>

<hr style="border-color: #2a2a3d; margin: 20px 0">

<h3 style="color:#e2e2f0">Os 3 Valores do Staff</h3>

<div style="background:#1e1e2e; border-radius:12px; padding:24px; text-align:center; margin:16px 0">
<div style="display:flex; justify-content:space-around; flex-wrap:wrap">
<div style="text-align:center; padding:12px">
<p style="font-size:36px; margin:0">🤝</p>
<p style="color:#9d5cf5; font-weight:bold; font-size:16px">Respeito</p>
<p style="color:#9090b0; font-size:12px">Com todos os membros,<br>independente de cargo ou status</p>
</div>
<div style="text-align:center; padding:12px">
<p style="font-size:36px; margin:0">⚖️</p>
<p style="color:#22c55e; font-weight:bold; font-size:16px">Imparcialidade</p>
<p style="color:#9090b0; font-size:12px">Julgue pelos fatos,<br>não por amizades</p>
</div>
<div style="text-align:center; padding:12px">
<p style="font-size:36px; margin:0">💪</p>
<p style="color:#f59e0b; font-weight:bold; font-size:16px">Responsabilidade</p>
<p style="color:#9090b0; font-size:12px">Assuma seus erros e<br>aprenda com eles</p>
</div>
</div>
</div>

<p style="font-size:14px; line-height:1.8; text-align:center; color:#9090b0">
<em>Você agora tem as ferramentas para ser um excelente staff.<br>
Use o Savege Helper para continuar aprendendo e evoluindo!</em>
</p>
"""
    },
]


# ══════════════════════════════════════════
# WIDGET DA PÁGINA
# ══════════════════════════════════════════

class CoursePage(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._build_ui()

    def _build_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # ── Sidebar do curso ──
        sidebar = QWidget()
        sidebar.setFixedWidth(230)
        sidebar.setStyleSheet(f"background: {COLORS['panel']}; border-right: 1px solid {COLORS['border']};")
        sb_layout = QVBoxLayout(sidebar)
        sb_layout.setContentsMargins(12, 20, 12, 20)
        sb_layout.setSpacing(6)

        title = QLabel("📚 Curso de Staff")
        title.setStyleSheet(f"color: {COLORS['accent2']}; font-size: 14px; font-weight: 700; padding: 0 4px 8px 4px;")
        sb_layout.addWidget(title)

        self.module_list = QListWidget()
        self.module_list.setStyleSheet(f"""
            QListWidget {{
                background: transparent;
                border: none;
            }}
            QListWidget::item {{
                background: transparent;
                border-radius: 8px;
                padding: 10px 12px;
                margin: 2px 0;
                color: {COLORS['text2']};
                font-size: 12px;
            }}
            QListWidget::item:hover {{
                background: {COLORS['card']};
                color: {COLORS['text']};
            }}
            QListWidget::item:selected {{
                background: {COLORS['accent']};
                color: white;
                font-weight: 600;
            }}
        """)

        for mod in COURSE_MODULES:
            item = QListWidgetItem(mod["titulo"])
            item.setData(Qt.UserRole, mod["id"])
            self.module_list.addItem(item)

        self.module_list.currentItemChanged.connect(self._on_module_changed)
        sb_layout.addWidget(self.module_list, stretch=1)

        progress_label = QLabel(f"0 / {len(COURSE_MODULES)} módulos")
        progress_label.setObjectName("progress_label")
        progress_label.setStyleSheet(f"color: {COLORS['text2']}; font-size: 11px; padding: 8px 4px 0 4px;")
        sb_layout.addWidget(progress_label)
        self._progress_label = progress_label

        layout.addWidget(sidebar)

        # ── Conteúdo do módulo ──
        content_area = QWidget()
        content_area.setStyleSheet(f"background: {COLORS['bg']};")
        ca_layout = QVBoxLayout(content_area)
        ca_layout.setContentsMargins(0, 0, 0, 0)
        ca_layout.setSpacing(0)

        # Scroll para conteúdo
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: transparent;")

        self.content_browser = QTextBrowser()
        self.content_browser.setOpenExternalLinks(False)
        self.content_browser.setStyleSheet(f"""
            QTextBrowser {{
                background: transparent;
                border: none;
                color: {COLORS['text']};
                font-family: 'Segoe UI', sans-serif;
                font-size: 13px;
                padding: 32px 40px;
                line-height: 1.6;
            }}
        """)
        scroll.setWidget(self.content_browser)
        ca_layout.addWidget(scroll, stretch=1)

        # Navegação
        nav_bar = QFrame()
        nav_bar.setStyleSheet(f"background: {COLORS['panel']}; border-top: 1px solid {COLORS['border']};")
        nav_layout = QHBoxLayout(nav_bar)
        nav_layout.setContentsMargins(20, 12, 20, 12)

        self.btn_prev = QPushButton("◀  Anterior")
        self.btn_prev.setProperty("class", "secondary")
        self.btn_prev.setFixedWidth(130)
        self.btn_prev.clicked.connect(self._prev_module)
        nav_layout.addWidget(self.btn_prev)

        nav_layout.addStretch()

        self.nav_label = QLabel("Módulo 1 de 6")
        self.nav_label.setStyleSheet(f"color: {COLORS['text2']}; font-size: 12px;")
        nav_layout.addWidget(self.nav_label)

        nav_layout.addStretch()

        self.btn_next = QPushButton("Próximo  ▶")
        self.btn_next.setFixedWidth(130)
        self.btn_next.clicked.connect(self._next_module)
        nav_layout.addWidget(self.btn_next)

        ca_layout.addWidget(nav_bar)
        layout.addWidget(content_area, stretch=1)

        # Seleciona o primeiro módulo
        self.module_list.setCurrentRow(0)
        self._visited = set()

    def _on_module_changed(self, current, previous):
        if not current:
            return
        mod_id = current.data(Qt.UserRole)
        idx = self.module_list.currentRow()

        for mod in COURSE_MODULES:
            if mod["id"] == mod_id:
                self.content_browser.setHtml(mod["conteudo"])
                break

        total = len(COURSE_MODULES)
        self.nav_label.setText(f"Módulo {idx + 1} de {total}")
        self.btn_prev.setEnabled(idx > 0)
        self.btn_next.setEnabled(idx < total - 1)

        self._visited.add(mod_id)
        self._progress_label.setText(f"{len(self._visited)} / {total} módulos")

    def _next_module(self):
        idx = self.module_list.currentRow()
        if idx < len(COURSE_MODULES) - 1:
            self.module_list.setCurrentRow(idx + 1)

    def _prev_module(self):
        idx = self.module_list.currentRow()
        if idx > 0:
            self.module_list.setCurrentRow(idx - 1)
