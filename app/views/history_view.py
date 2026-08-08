import tkinter as tk
from tkinter import ttk
from ..utils.constants import COLORS
from ..utils.fonts import ui_font
from ..utils.helpers import truncate, format_date_header, format_time_only

SORT_OPTIONS = {
    "Terbaru": "newest",
    "Terlama": "oldest",
    "Bahasa Sumber": "source",
    "Bahasa Tujuan": "target",
}

class HistoryView:
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller
        self.frame = tk.Frame(parent, bg=COLORS["bg"])
        self.frame.grid_rowconfigure(2, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)

        self.search_var = tk.StringVar()
        self.sort_var = tk.StringVar(value="Terbaru")

        self.search_var.trace_add("write", lambda *_: self._on_filter_change())
        self.sort_var.trace_add("write", lambda *_: self._on_filter_change())

        self._build_header()
        self._build_controls()
        self._build_list_area()

    def _build_header(self):
        header = tk.Frame(self.frame, bg=COLORS["bg"])
        header.grid(row=0, column=0, sticky="ew", padx=34, pady=(30, 14))
        header.grid_columnconfigure(0, weight=1)

        title_box = tk.Frame(header, bg=COLORS["bg"])
        title_box.grid(row=0, column=0, sticky="w")

        tk.Label(title_box, text="History", bg=COLORS["bg"], fg=COLORS["text"], font=ui_font(24, "bold")).pack(anchor="w")
        tk.Label(title_box, text="Kelola, cari, dan telusuri riwayat terjemahan Anda.", bg=COLORS["bg"], fg=COLORS["muted"], font=ui_font(10)).pack(anchor="w", pady=(2, 0))

        tk.Button(header, text="Clear All", command=self._clear_all, bd=0, bg=COLORS["card2"], fg=COLORS["danger"], activebackground=COLORS["danger"], activeforeground="white", font=ui_font(9, "medium"), cursor="hand2", padx=16, pady=8).grid(row=0, column=1, sticky="e")

    def _build_controls(self):
        ctrl = tk.Frame(self.frame, bg=COLORS["bg"])
        ctrl.grid(row=1, column=0, sticky="ew", padx=34, pady=(0, 16))
        ctrl.grid_columnconfigure(0, weight=1)

        # Search Bar
        search_frame = tk.Frame(ctrl, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        search_frame.grid(row=0, column=0, sticky="ew", padx=(0, 12))
        search_frame.grid_columnconfigure(1, weight=1)

        tk.Label(search_frame, text="🔍", bg=COLORS["card"], fg=COLORS["muted"], font=ui_font(11)).grid(row=0, column=0, padx=(12, 6), pady=8)
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, bd=0, bg=COLORS["card"], fg=COLORS["text"], insertbackground=COLORS["text"], font=ui_font(10))
        search_entry.grid(row=0, column=1, sticky="ew", pady=8, padx=(0, 12))

        # Sort Dropdown
        sort_frame = tk.Frame(ctrl, bg=COLORS["bg"])
        sort_frame.grid(row=0, column=1, sticky="e")

        tk.Label(sort_frame, text="Urutkan:", bg=COLORS["bg"], fg=COLORS["muted"], font=ui_font(9, "medium")).pack(side="left", padx=(0, 8))
        sort_combo = ttk.Combobox(sort_frame, textvariable=self.sort_var, values=list(SORT_OPTIONS.keys()), state="readonly", font=ui_font(9), width=15)
        sort_combo.pack(side="left")

    def _build_list_area(self):
        container = tk.Frame(self.frame, bg=COLORS["bg"])
        container.grid(row=2, column=0, sticky="nsew", padx=(34, 0))
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.canvas = tk.Canvas(container, bg=COLORS["bg"], bd=0, highlightthickness=0)
        self.scroll = ttk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.list_frame = tk.Frame(self.canvas, bg=COLORS["bg"])

        self.list_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas_window = self.canvas.create_window((0, 0), window=self.list_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scroll.set)

        self.canvas.bind("<Configure>", self._on_canvas_configure)

        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.scroll.grid(row=0, column=1, sticky="ns", padx=(0, 20))

        self.canvas.bind_all("<MouseWheel>", self._wheel)

    def _on_canvas_configure(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def _wheel(self, event):
        if self.frame.winfo_ismapped():
            self.canvas.yview_scroll(int(-event.delta / 120), "units")

    def _on_filter_change(self):
        query = self.search_var.get().strip()
        sort_key = self.sort_code()
        self.controller.load_history(query, sort_key)

    def sort_code(self):
        return SORT_OPTIONS.get(self.sort_var.get(), "newest")

    def _clear_all(self):
        if self.controller.view.confirm("Hapus Semua Riwayat?", "Tindakan ini tidak dapat dibatalkan."):
            self.controller.clear_history()

    def render(self, rows):
        for w in self.list_frame.winfo_children():
            w.destroy()

        if not rows:
            empty_box = tk.Frame(self.list_frame, bg=COLORS["bg"])
            empty_box.pack(fill="both", expand=True, pady=100)
            tk.Label(empty_box, text="📜", bg=COLORS["bg"], fg=COLORS["muted"], font=ui_font(32)).pack()
            tk.Label(empty_box, text="Tidak ada riwayat terjemahan", bg=COLORS["bg"], fg=COLORS["text"], font=ui_font(13, "bold")).pack(pady=(10, 4))
            tk.Label(empty_box, text="Terjemahkan teks di halaman utama untuk menyimpan riwayat.", bg=COLORS["bg"], fg=COLORS["muted"], font=ui_font(10)).pack()
            return

        # Group rows by date header
        groups = {}
        for row in rows:
            date_key = format_date_header(row["created_at"])
            if date_key not in groups:
                groups[date_key] = []
            groups[date_key].append(row)

        for date_key, group_rows in groups.items():
            self._render_date_group(date_key, group_rows)

    def _render_date_group(self, date_title, rows):
        header_frame = tk.Frame(self.list_frame, bg=COLORS["bg"])
        header_frame.pack(fill="x", pady=(18, 10), padx=(0, 10))

        tk.Label(header_frame, text=f"📅 {date_title}", bg=COLORS["bg"], fg=COLORS["primary_hover"], font=ui_font(11, "bold")).pack(side="left")
        tk.Label(header_frame, text=f"({len(rows)})", bg=COLORS["bg"], fg=COLORS["muted"], font=ui_font(9)).pack(side="left", padx=6)
        tk.Frame(header_frame, bg=COLORS["border"], height=1).pack(side="left", fill="x", expand=True, padx=(10, 0))

        # 2-Column Grid Frame
        grid_frame = tk.Frame(self.list_frame, bg=COLORS["bg"])
        grid_frame.pack(fill="x", padx=(0, 10), pady=(0, 10))
        grid_frame.grid_columnconfigure(0, weight=1, uniform="hist_col")
        grid_frame.grid_columnconfigure(1, weight=1, uniform="hist_col")

        for idx, row in enumerate(rows):
            r = idx // 2
            c = idx % 2
            self._grid_card(grid_frame, row, r, c)

    def _grid_card(self, parent, row, r, c):
        card = tk.Frame(parent, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        card.grid(row=r, column=c, sticky="nsew", padx=6, pady=6)
        card.grid_columnconfigure(0, weight=1)

        # Header bar in card
        top = tk.Frame(card, bg=COLORS["card"])
        top.grid(row=0, column=0, sticky="ew", padx=14, pady=(12, 6))
        top.grid_columnconfigure(0, weight=1)

        lang_label = f"{row['source_language']}  →  {row['target_language']}"
        lbl_lang = tk.Label(top, text=lang_label, bg=COLORS["card"], fg=COLORS["primary"], font=ui_font(9, "bold"))
        lbl_lang.grid(row=0, column=0, sticky="w")
        lbl_time = tk.Label(top, text=format_time_only(row['created_at']), bg=COLORS["card"], fg=COLORS["muted"], font=ui_font(8))
        lbl_time.grid(row=0, column=1, sticky="e")

        # Source text
        lbl_src = tk.Label(card, text=truncate(row['source_text'], 110), bg=COLORS["card"], fg=COLORS["text"], font=ui_font(10, "medium"), anchor="w", justify="left", wraplength=340)
        lbl_src.grid(row=1, column=0, sticky="ew", padx=14, pady=2)

        # Translated text
        lbl_tgt = tk.Label(card, text=truncate(row['translated_text'], 130), bg=COLORS["card"], fg=COLORS["muted"], font=ui_font(9), anchor="w", justify="left", wraplength=340)
        lbl_tgt.grid(row=2, column=0, sticky="ew", padx=14, pady=2)

        # Actions bar
        actions = tk.Frame(card, bg=COLORS["card"])
        actions.grid(row=3, column=0, sticky="e", padx=10, pady=(6, 10))

        btn_open = tk.Button(actions, text="Open", command=lambda r=row: self._open(r), bd=0, bg=COLORS["card2"], fg=COLORS["text"], activebackground=COLORS["primary"], activeforeground="white", font=ui_font(8, "medium"), cursor="hand2", padx=12, pady=5)
        btn_open.pack(side="left", padx=2)
        btn_del = tk.Button(actions, text="Delete", command=lambda i=row['id']: self.controller.delete_history(i), bd=0, bg=COLORS["card2"], fg=COLORS["danger"], activebackground=COLORS["danger"], activeforeground="white", font=ui_font(8, "medium"), cursor="hand2", padx=12, pady=5)
        btn_del.pack(side="left", padx=2)

        self._apply_hover(btn_open, COLORS["card2"], COLORS["primary"], COLORS["text"], "white")
        self._apply_hover(btn_del, COLORS["card2"], COLORS["danger"], COLORS["danger"], "white")

        def _card_enter(e):
            card.config(highlightbackground=COLORS["primary"])

        def _card_leave(e):
            card.config(highlightbackground=COLORS["border"])

        card.bind("<Enter>", _card_enter)
        card.bind("<Leave>", _card_leave)

    def _apply_hover(self, widget, bg_normal, bg_hover, fg_normal, fg_hover):
        widget.bind("<Enter>", lambda e: widget.config(bg=bg_hover, fg=fg_hover) if widget.cget("state") != "disabled" else None)
        widget.bind("<Leave>", lambda e: widget.config(bg=bg_normal, fg=fg_normal) if widget.cget("state") != "disabled" else None)

    def _open(self, row):
        self.controller.view.show_translator()
        self.controller.view.translator.input.delete("1.0", "end")
        self.controller.view.translator.input.insert("1.0", row['source_text'])
        self.controller.view.translator.show_translation(row['translated_text'])
        self.controller.view.translator.source_var.set(row['source_language'])
        self.controller.view.translator.target_var.set(row['target_language'])
        self.controller.view.translator._on_input()

    def show(self):
        self.frame.grid(row=0, column=0, sticky="nsew")

    def hide(self):
        self.frame.grid_forget()
