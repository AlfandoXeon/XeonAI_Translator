from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QFrame, QScrollArea, QGridLayout
)
from PyQt6.QtCore import Qt
import webbrowser
from ..utils.constants import COLORS, DEVELOPER_URL
from ..utils.fonts import ui_font


def _link_button(text, bg, fg, hover_bg, hover_fg, font_weight="medium"):
    btn = QPushButton(text)
    btn.setCursor(Qt.CursorShape.PointingHandCursor)
    btn.setFont(ui_font(9, font_weight))
    btn.setStyleSheet(f"""
        QPushButton {{
            background-color: {bg};
            color: {fg};
            border: none;
            border-radius: 6px;
            padding: 7px 16px;
            font-size: 12px;
        }}
        QPushButton:hover {{
            background-color: {hover_bg};
            color: {hover_fg};
        }}
    """)
    return btn


class AboutView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setStyleSheet(f"background-color: {COLORS['bg']};")
        self._build()

    def _build(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(34, 28, 34, 24)
        layout.setSpacing(0)

        # Header
        header = QHBoxLayout()
        title_box = QVBoxLayout()
        title = QLabel("About Developer")
        title.setFont(ui_font(24, "bold"))
        title.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
        title_box.addWidget(title)
        desc = QLabel("Developer portfolio, technical skills, and contact information.")
        desc.setFont(ui_font(10))
        desc.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        title_box.addWidget(desc)
        header.addLayout(title_box, 1)

        btn_browser = _link_button("Open Portfolio Website", COLORS["card2"], COLORS["text"], COLORS["primary"], "#ffffff")
        btn_browser.clicked.connect(lambda: webbrowser.open(DEVELOPER_URL))
        header.addWidget(btn_browser, 0, Qt.AlignmentFlag.AlignTop)
        layout.addLayout(header)
        layout.addSpacing(18)

        # Scrollable content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setStyleSheet(f"background: {COLORS['bg']}; border: none;")

        content = QWidget()
        content.setStyleSheet(f"background: {COLORS['bg']};")
        self.content_layout = QVBoxLayout(content)
        self.content_layout.setContentsMargins(0, 0, 10, 0)
        self.content_layout.setSpacing(16)

        self._build_hero_card()
        self._build_bio_card()
        self._build_skills_grid()
        self._build_contact_card()
        self.content_layout.addStretch()

        scroll.setWidget(content)
        layout.addWidget(scroll, 1)

    def _build_hero_card(self):
        card = QFrame()
        card.setObjectName("HeroCard")
        card.setStyleSheet(f"""
            QFrame#HeroCard {{
                background-color: {COLORS['card']};
                border: 1px solid {COLORS['border']};
                border-radius: 10px;
            }}
        """)
        cl = QHBoxLayout(card)
        cl.setContentsMargins(20, 20, 20, 20)
        cl.setSpacing(20)

        # Avatar badge
        avatar = QFrame()
        avatar.setObjectName("AvatarBadge")
        avatar.setFixedSize(180, 100)
        avatar.setStyleSheet(f"""
            QFrame#AvatarBadge {{
                background-color: {COLORS['card2']};
                border-radius: 8px;
                border: 1px solid {COLORS['border']};
            }}
        """)
        al = QVBoxLayout(avatar)
        al.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tag = QLabel("< AlFandoXeon />")
        tag.setFont(ui_font(15, "bold"))
        tag.setStyleSheet("color: #FF3B30; background: transparent; border: none;")
        tag.setAlignment(Qt.AlignmentFlag.AlignCenter)
        al.addWidget(tag)
        dev_lbl = QLabel("DEVELOPER")
        dev_lbl.setFont(ui_font(8, "bold"))
        dev_lbl.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        dev_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        al.addWidget(dev_lbl)
        cl.addWidget(avatar)

        # Info widget (container without borders)
        info = QWidget()
        info.setStyleSheet("background: transparent; border: none;")
        il = QVBoxLayout(info)
        il.setContentsMargins(0, 0, 0, 0)
        il.setSpacing(4)

        name_row = QWidget()
        name_row.setStyleSheet("background: transparent; border: none;")
        nrl = QHBoxLayout(name_row)
        nrl.setContentsMargins(0, 0, 0, 0)

        name = QLabel("Grateo Alfando Atmojo")
        name.setFont(ui_font(20, "bold"))
        name.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
        nrl.addWidget(name)
        nrl.addStretch()

        badge = QLabel("Tersedia untuk Proyek")
        badge.setFont(ui_font(8, "semibold"))
        badge.setStyleSheet("""
            color: #FF6B6B;
            background-color: #1E1014;
            border: 1px solid #FF3B30;
            border-radius: 4px;
            padding: 3px 10px;
        """)
        nrl.addWidget(badge)
        il.addWidget(name_row)

        handle = QLabel("@AlfandoXeon")
        handle.setFont(ui_font(10, "semibold"))
        handle.setStyleSheet(f"color: {COLORS['primary']}; background: transparent; border: none;")
        il.addWidget(handle)

        role = QLabel("Teknik Informatika — IT Network | Developer & IT Support")
        role.setFont(ui_font(10))
        role.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        il.addWidget(role)
        il.addSpacing(10)

        links = QWidget()
        links.setStyleSheet("background: transparent; border: none;")
        lkl = QHBoxLayout(links)
        lkl.setContentsMargins(0, 0, 0, 0)
        lkl.setSpacing(8)

        btn1 = _link_button("Portfolio Website", COLORS["primary"], "#000000", COLORS["primary_hover"], "#000000", "bold")
        btn1.clicked.connect(lambda: webbrowser.open(DEVELOPER_URL))
        lkl.addWidget(btn1)

        btn2 = _link_button("Hubungi Saya", COLORS["card2"], COLORS["text"], COLORS["border"], COLORS["text"])
        btn2.clicked.connect(lambda: webbrowser.open(DEVELOPER_URL))
        lkl.addWidget(btn2)
        lkl.addStretch()

        il.addWidget(links)
        cl.addWidget(info, 1)
        self.content_layout.addWidget(card)

    def _build_bio_card(self):
        card = QFrame()
        card.setObjectName("BioCard")
        card.setStyleSheet(f"""
            QFrame#BioCard {{
                background-color: {COLORS['card']};
                border: 1px solid {COLORS['border']};
                border-radius: 10px;
            }}
        """)
        cl = QVBoxLayout(card)
        cl.setContentsMargins(20, 16, 20, 16)

        title = QLabel("Tentang Developer")
        title.setFont(ui_font(12, "bold"))
        title.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
        cl.addWidget(title)
        cl.addSpacing(8)

        bio = QLabel(
            "Grateo Alfando Atmojo (dikenal secara profesional sebagai AlfandoXeon) adalah seorang "
            "Software Developer, IT Network Engineer, dan Content Creator. Berfokus pada pengembangan "
            "aplikasi desktop & web yang modern, performan, serta mudah digunakan. Berpengalaman dalam "
            "mengelola arsitektur jaringan komputer, otomatisasi sistem berbasis Python, dan desain antarmuka pengguna (UI/UX)."
        )
        bio.setFont(ui_font(9))
        bio.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
        bio.setWordWrap(True)
        cl.addWidget(bio)
        self.content_layout.addWidget(card)

    def _build_skills_grid(self):
        card = QFrame()
        card.setObjectName("SkillsCard")
        card.setStyleSheet(f"""
            QFrame#SkillsCard {{
                background-color: {COLORS['card']};
                border: 1px solid {COLORS['border']};
                border-radius: 10px;
            }}
        """)
        cl = QVBoxLayout(card)
        cl.setContentsMargins(20, 16, 20, 16)

        title = QLabel("Keahlian & Spesialisasi")
        title.setFont(ui_font(12, "bold"))
        title.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
        cl.addWidget(title)
        cl.addSpacing(12)

        skills = [
            ("Python & Software Engineering", "Pengembangan aplikasi desktop GUI (PyQt6, Tkinter), integrasi REST API, serta alat otomatisasi & scraping."),
            ("Web Development & Frontend", "Desain web responsif berbasis HTML5, CSS3, JavaScript, serta pembuatan antarmuka modern yang interaktif."),
            ("IT Network & Infrastructure", "Pengelolaan arsitektur jaringan komputer, routing, switching, pemeliharaan sistem & IT Support."),
            ("Media Production & Editing", "Pembuatan konten digital, editing video, branding visual, serta pengelolaan channel YouTube."),
        ]

        grid = QGridLayout()
        grid.setSpacing(10)
        for idx, (skill_title, skill_desc) in enumerate(skills):
            r = idx // 2
            c = idx % 2
            item = QFrame()
            item.setObjectName("SkillItem")
            item.setStyleSheet(f"""
                QFrame#SkillItem {{
                    background-color: {COLORS['card2']};
                    border: 1px solid {COLORS['border']};
                    border-radius: 8px;
                }}
                QFrame#SkillItem:hover {{
                    border-color: {COLORS['primary']};
                }}
            """)
            il = QVBoxLayout(item)
            il.setContentsMargins(14, 12, 14, 12)

            st = QLabel(skill_title)
            st.setFont(ui_font(10, "bold"))
            st.setStyleSheet(f"color: {COLORS['primary']}; background: transparent; border: none;")
            il.addWidget(st)

            sd = QLabel(skill_desc)
            sd.setFont(ui_font(8))
            sd.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
            sd.setWordWrap(True)
            il.addWidget(sd)

            grid.addWidget(item, r, c)

        cl.addLayout(grid)
        self.content_layout.addWidget(card)

    def _build_contact_card(self):
        card = QFrame()
        card.setObjectName("ContactCard")
        card.setStyleSheet(f"""
            QFrame#ContactCard {{
                background-color: {COLORS['card']};
                border: 1px solid {COLORS['border']};
                border-radius: 10px;
            }}
        """)
        cl = QVBoxLayout(card)
        cl.setContentsMargins(20, 16, 20, 16)

        title = QLabel("Tautan Resmi & Portofolio")
        title.setFont(ui_font(12, "bold"))
        title.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
        cl.addWidget(title)
        cl.addSpacing(12)

        links = [
            ("Portfolio Website", DEVELOPER_URL, "Website resmi berisi karya, proyek, dan musik."),
            ("GitHub Profile", "https://github.com/alfandoxeon", "Repository kode sumber open-source & proyek aktif."),
        ]

        for name, url, desc in links:
            row = QFrame()
            row.setObjectName("ContactRow")
            row.setStyleSheet(f"""
                QFrame#ContactRow {{
                    background-color: {COLORS['card2']};
                    border: 1px solid {COLORS['border']};
                    border-radius: 8px;
                }}
                QFrame#ContactRow:hover {{
                    border-color: {COLORS['primary']};
                }}
            """)
            rl = QVBoxLayout(row)
            rl.setContentsMargins(14, 10, 14, 10)

            top = QWidget()
            top.setStyleSheet("background: transparent; border: none;")
            tl = QHBoxLayout(top)
            tl.setContentsMargins(0, 0, 0, 0)

            n = QLabel(name)
            n.setFont(ui_font(9, "bold"))
            n.setStyleSheet(f"color: {COLORS['text']}; background: transparent; border: none;")
            tl.addWidget(n)
            tl.addStretch()

            btn = _link_button("Kunjungi", COLORS["primary"], "#000000", COLORS["primary_hover"], "#000000", "bold")
            btn.clicked.connect(lambda checked, u=url: webbrowser.open(u))
            tl.addWidget(btn)
            rl.addWidget(top)

            d = QLabel(desc)
            d.setFont(ui_font(8))
            d.setStyleSheet(f"color: {COLORS['muted']}; background: transparent; border: none;")
            rl.addWidget(d)
            cl.addWidget(row)

        self.content_layout.addWidget(card)

    def set_loading(self, busy):
        pass

    def render(self, info):
        pass
