import tkinter as tk
from tkinter import ttk
import webbrowser
from ..utils.constants import COLORS, DEVELOPER_URL
from ..utils.fonts import ui_font

class AboutView:
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller
        self.frame = tk.Frame(parent, bg=COLORS["bg"])
        self._build()

    def _apply_hover(self, widget, bg_normal, bg_hover, fg_normal, fg_hover):
        widget.bind("<Enter>", lambda e: widget.config(bg=bg_hover, fg=fg_hover) if widget.cget("state") != "disabled" else None)
        widget.bind("<Leave>", lambda e: widget.config(bg=bg_normal, fg=fg_normal) if widget.cget("state") != "disabled" else None)

    def _build(self):
        self.frame.grid_rowconfigure(1, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)

        # Top Header Bar
        header = tk.Frame(self.frame, bg=COLORS["bg"])
        header.grid(row=0, column=0, sticky="ew", padx=34, pady=(25, 14))
        header.grid_columnconfigure(0, weight=1)

        title_box = tk.Frame(header, bg=COLORS["bg"])
        title_box.grid(row=0, column=0, sticky="w")
        tk.Label(title_box, text="About Developer", bg=COLORS["bg"], fg=COLORS["text"], font=ui_font(24, "bold")).pack(anchor="w")
        tk.Label(title_box, text="Developer portfolio, technical skills, and contact information.", bg=COLORS["bg"], fg=COLORS["muted"], font=ui_font(10)).pack(anchor="w", pady=(2, 0))

        btn_browser = tk.Button(
            header,
            text="🌐 Open Portfolio Website",
            command=lambda: webbrowser.open(DEVELOPER_URL),
            bd=0,
            bg=COLORS["card2"],
            fg=COLORS["text"],
            activebackground=COLORS["primary"],
            activeforeground="white",
            font=ui_font(9, "medium"),
            cursor="hand2",
            padx=16,
            pady=8
        )
        btn_browser.grid(row=0, column=1, sticky="e")
        self._apply_hover(btn_browser, COLORS["card2"], COLORS["primary"], COLORS["text"], "white")

        # Main Scrollable Body
        canvas = tk.Canvas(self.frame, bg=COLORS["bg"], bd=0, highlightthickness=0)
        canvas.grid(row=1, column=0, sticky="nsew", padx=(34, 0), pady=(0, 20))

        scroll = ttk.Scrollbar(self.frame, orient="vertical", command=canvas.yview)
        scroll.grid(row=1, column=1, sticky="ns", padx=(0, 16))
        canvas.configure(yscrollcommand=scroll.set)

        self.content = tk.Frame(canvas, bg=COLORS["bg"])
        canvas_window = canvas.create_window((0, 0), window=self.content, anchor="nw")

        def _on_resize(e):
            canvas.itemconfig(canvas_window, width=e.width)

        canvas.bind("<Configure>", _on_resize)
        self.content.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-e.delta / 120), "units") if self.frame.winfo_ismapped() else None)

        self._build_hero_card()
        self._build_bio_card()
        self._build_skills_grid()
        self._build_contact_card()

    def _build_hero_card(self):
        hero = tk.Frame(self.content, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        hero.pack(fill="x", pady=(0, 16), padx=(0, 10))
        hero.grid_columnconfigure(1, weight=1)

        # Brand Badge Avatar
        avatar_box = tk.Frame(hero, bg=COLORS["card2"], padx=24, pady=24)
        avatar_box.grid(row=0, column=0, padx=20, pady=20, sticky="ns")
        tk.Label(avatar_box, text="< AlFandoXeon />", bg=COLORS["card2"], fg="#FF3B30", font=ui_font(16, "bold")).pack()
        tk.Label(avatar_box, text="DEVELOPER", bg=COLORS["card2"], fg=COLORS["muted"], font=ui_font(8, "bold")).pack(pady=(4, 0))

        # Main Info
        info_box = tk.Frame(hero, bg=COLORS["card"])
        info_box.grid(row=0, column=1, padx=(0, 20), pady=20, sticky="ew")

        top_row = tk.Frame(info_box, bg=COLORS["card"])
        top_row.pack(fill="x")

        tk.Label(top_row, text="Grateo Alfando Atmojo", bg=COLORS["card"], fg=COLORS["text"], font=ui_font(20, "bold")).pack(side="left")
        
        badge = tk.Frame(top_row, bg="#1E1014", highlightbackground="#FF3B30", highlightthickness=1, padx=10, pady=2)
        badge.pack(side="right")
        tk.Label(badge, text="🔴 Tersedia untuk Proyek", bg="#1E1014", fg="#FF6B6B", font=ui_font(8, "semibold")).pack()

        tk.Label(info_box, text="@AlfandoXeon", bg=COLORS["card"], fg=COLORS["primary"], font=ui_font(10, "semibold")).pack(anchor="w", pady=(2, 6))
        tk.Label(info_box, text="Teknik Informatika — IT Network | Developer & IT Support", bg=COLORS["card"], fg=COLORS["muted"], font=ui_font(10)).pack(anchor="w", pady=(0, 14))

        # Quick Links
        links_box = tk.Frame(info_box, bg=COLORS["card"])
        links_box.pack(fill="x")

        btn1 = tk.Button(
            links_box,
            text="🌐 Portfolio Website",
            command=lambda: webbrowser.open(DEVELOPER_URL),
            bd=0,
            bg=COLORS["primary"],
            fg="#000000",
            activebackground=COLORS["primary_hover"],
            activeforeground="#000000",
            font=ui_font(9, "bold"),
            cursor="hand2",
            padx=14,
            pady=6
        )
        btn1.pack(side="left", padx=(0, 8))
        self._apply_hover(btn1, COLORS["primary"], COLORS["primary_hover"], "#000000", "#000000")

        btn2 = tk.Button(
            links_box,
            text="💬 Hubungi Saya",
            command=lambda: webbrowser.open(DEVELOPER_URL),
            bd=0,
            bg=COLORS["card2"],
            fg=COLORS["text"],
            activebackground=COLORS["border"],
            activeforeground=COLORS["text"],
            font=ui_font(9, "medium"),
            cursor="hand2",
            padx=14,
            pady=6
        )
        btn2.pack(side="left", padx=4)
        self._apply_hover(btn2, COLORS["card2"], COLORS["border"], COLORS["text"], COLORS["text"])

    def _build_bio_card(self):
        card = tk.Frame(self.content, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        card.pack(fill="x", pady=(0, 16), padx=(0, 10))

        tk.Label(card, text="📌 Tentang Developer", bg=COLORS["card"], fg=COLORS["text"], font=ui_font(12, "bold")).pack(anchor="w", padx=20, pady=(16, 8))

        bio_text = (
            "Grateo Alfando Atmojo (dikenal secara profesional sebagai AlfandoXeon) adalah seorang "
            "Software Developer, IT Network Engineer, dan Content Creator. Berfokus pada pengembangan "
            "aplikasi desktop & web yang modern, performan, serta mudah digunakan. Berpengalaman dalam "
            "mengelola arsitektur jaringan komputer, otomatisasi sistem berbasis Python, dan desain antarmuka pengguna (UI/UX)."
        )

        tk.Label(
            card,
            text=bio_text,
            bg=COLORS["card"],
            fg=COLORS["muted"],
            font=ui_font(9),
            anchor="w",
            justify="left",
            wraplength=760
        ).pack(fill="x", padx=20, pady=(0, 16))

    def _build_skills_grid(self):
        card = tk.Frame(self.content, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        card.pack(fill="x", pady=(0, 16), padx=(0, 10))

        tk.Label(card, text="🚀 Keahlian & Spesialisasi", bg=COLORS["card"], fg=COLORS["text"], font=ui_font(12, "bold")).pack(anchor="w", padx=20, pady=(16, 12))

        grid_frame = tk.Frame(card, bg=COLORS["card"])
        grid_frame.pack(fill="x", padx=14, pady=(0, 16))
        grid_frame.grid_columnconfigure(0, weight=1, uniform="skill_col")
        grid_frame.grid_columnconfigure(1, weight=1, uniform="skill_col")

        skills = [
            ("🐍 Python & Software Engineering", "Pengembangan aplikasi desktop GUI (Tkinter, PySide), integrasi REST API, serta alat otomatisasi & scraping."),
            ("🌐 Web Development & Frontend", "Desain web responsif berbasis HTML5, CSS3, JavaScript, serta pembuatan antarmuka modern yang interaktif."),
            ("📡 IT Network & Infrastructure", "Pengelolaan arsitektur jaringan komputer, routing, switching, pemeliharaan sistem & IT Support."),
            ("🎬 Media Production & Editing", "Pembuatan konten digital, editing video, branding visual, serta pengelolaan channel YouTube."),
        ]

        for idx, (title, desc) in enumerate(skills):
            r = idx // 2
            c = idx % 2
            item = tk.Frame(grid_frame, bg=COLORS["card2"], highlightbackground=COLORS["border"], highlightthickness=1, padx=14, pady=12)
            item.grid(row=r, column=c, sticky="nsew", padx=6, pady=6)
            tk.Label(item, text=title, bg=COLORS["card2"], fg=COLORS["primary"], font=ui_font(10, "bold"), anchor="w").pack(fill="x")
            tk.Label(item, text=desc, bg=COLORS["card2"], fg=COLORS["muted"], font=ui_font(8), anchor="w", justify="left", wraplength=340).pack(fill="x", pady=(4, 0))

    def _build_contact_card(self):
        card = tk.Frame(self.content, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        card.pack(fill="x", pady=(0, 20), padx=(0, 10))

        tk.Label(card, text="🔗 Tautan Resmi & Portofolio", bg=COLORS["card"], fg=COLORS["text"], font=ui_font(12, "bold")).pack(anchor="w", padx=20, pady=(16, 12))

        links = [
            ("🌐 Portfolio Website", DEVELOPER_URL, "Website resmi berisi karya, proyek, dan musik."),
            ("💻 GitHub Profile", "https://github.com/alfandoxeon", "Repository kode sumber open-source & proyek aktif."),
        ]

        for name, url, desc in links:
            row = tk.Frame(card, bg=COLORS["card2"], highlightbackground=COLORS["border"], highlightthickness=1, padx=14, pady=10)
            row.pack(fill="x", padx=20, pady=(0, 8))

            top = tk.Frame(row, bg=COLORS["card2"])
            top.pack(fill="x")

            tk.Label(top, text=name, bg=COLORS["card2"], fg=COLORS["text"], font=ui_font(9, "bold")).pack(side="left")
            btn = tk.Button(
                top,
                text="Kunjungi ↗",
                command=lambda u=url: webbrowser.open(u),
                bd=0,
                bg=COLORS["primary"],
                fg="#000000",
                activebackground=COLORS["primary_hover"],
                activeforeground="#000000",
                font=ui_font(8, "bold"),
                cursor="hand2",
                padx=10,
                pady=4
            )
            btn.pack(side="right")
            self._apply_hover(btn, COLORS["primary"], COLORS["primary_hover"], "#000000", "#000000")

            tk.Label(row, text=desc, bg=COLORS["card2"], fg=COLORS["muted"], font=ui_font(8), anchor="w").pack(fill="x", pady=(2, 0))

    def set_loading(self, busy):
        pass

    def render(self, info):
        pass

    def show(self):
        self.frame.grid(row=0, column=0, sticky="nsew")

    def hide(self):
        self.frame.grid_forget()
