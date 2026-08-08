import tkinter as tk
from tkinter import ttk
from ..utils.constants import APP_NAME, APP_VERSION, COLORS, ICON_PATH
from ..utils.fonts import ui_font

class MainWindow:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.geometry("1180x760")
        self.root.minsize(900, 620)
        self.root.configure(bg=COLORS["bg"])
        self._set_icon()
        self._style()
        self.status = tk.Frame(root, bg=COLORS["surface"], height=32)
        self.status.pack(fill="x", side="bottom")
        self.status.grid_columnconfigure(0, weight=1)
        self.status.grid_columnconfigure(1, weight=1)
        self.status.grid_columnconfigure(2, weight=1)

        self.status_label = tk.Label(self.status, text="Ready", bg=COLORS["surface"], fg=COLORS["muted"], font=ui_font(9))
        self.status_label.grid(row=0, column=0, sticky="w", padx=18, pady=7)

        self.network_label = tk.Label(self.status, text="-- ms", bg=COLORS["surface"], fg=COLORS["muted"], font=ui_font(9, "medium"))
        self.network_label.grid(row=0, column=1, sticky="", pady=7)

        tk.Label(self.status, text=f"Xeon-AI v{APP_VERSION}", bg=COLORS["surface"], fg=COLORS["muted"], font=ui_font(9)).grid(row=0, column=2, sticky="e", padx=18, pady=7)

        self.container = tk.Frame(root, bg=COLORS["bg"])
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(1, weight=1)
        self.sidebar = tk.Frame(self.container, bg=COLORS["surface"], width=230)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_propagate(False)
        self.content = tk.Frame(self.container, bg=COLORS["bg"])
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)
        self._build_sidebar()

    def _set_icon(self):
        try:
            icon = tk.PhotoImage(file=str(ICON_PATH))
            self.root.iconphoto(True, icon)
            self._icon_ref = icon
        except Exception:
            pass

    def _style(self):
        style = ttk.Style(self.root)
        try: style.theme_use("clam")
        except tk.TclError: pass
        style.configure("TCombobox", fieldbackground=COLORS["card2"], background=COLORS["card2"], foreground=COLORS["text"], arrowcolor=COLORS["muted"], bordercolor=COLORS["border"], lightcolor=COLORS["border"], darkcolor=COLORS["border"], padding=9)
        style.map("TCombobox", fieldbackground=[("readonly", COLORS["card2"])], foreground=[("readonly", COLORS["text"])])
        
        # Sleek, modern TScrollbar styling for dark mode
        style.configure("Vertical.TScrollbar", troughcolor=COLORS["bg"], background=COLORS["card2"], bordercolor=COLORS["bg"], arrowcolor=COLORS["muted"], lightcolor=COLORS["bg"], darkcolor=COLORS["bg"], arrowsize=10, gripcount=0)
        style.map("Vertical.TScrollbar", background=[("active", COLORS["primary"]), ("pressed", COLORS["primary_hover"])], arrowcolor=[("active", COLORS["text"])])
        style.configure("Horizontal.TScrollbar", troughcolor=COLORS["bg"], background=COLORS["card2"], bordercolor=COLORS["bg"], arrowcolor=COLORS["muted"], lightcolor=COLORS["bg"], darkcolor=COLORS["bg"], arrowsize=10, gripcount=0)
        style.map("Horizontal.TScrollbar", background=[("active", COLORS["primary"]), ("pressed", COLORS["primary_hover"])], arrowcolor=[("active", COLORS["text"])])

        # Global option database styling for combobox popdown listbox and legacy scrollbars
        self.root.option_add("*TCombobox*Listbox.background", COLORS["card2"])
        self.root.option_add("*TCombobox*Listbox.foreground", COLORS["text"])
        self.root.option_add("*TCombobox*Listbox.selectBackground", COLORS["primary"])
        self.root.option_add("*TCombobox*Listbox.selectForeground", "white")
        self.root.option_add("*TCombobox*Listbox.font", ui_font(10))
        self.root.option_add("*TCombobox*Listbox.bd", 0)
        self.root.option_add("*TCombobox*Listbox.relief", "flat")
        self.root.option_add("*TCombobox*Listbox.highlightThickness", 1)
        self.root.option_add("*TCombobox*Listbox.highlightColor", COLORS["border"])
        self.root.option_add("*TCombobox*Listbox.highlightBackground", COLORS["border"])

        self.root.option_add("*Scrollbar.background", COLORS["card2"])
        self.root.option_add("*Scrollbar.troughColor", COLORS["bg"])
        self.root.option_add("*Scrollbar.activeBackground", COLORS["primary"])
        self.root.option_add("*Scrollbar.highlightThickness", 0)
        self.root.option_add("*Scrollbar.width", 10)
        self.root.option_add("*Scrollbar.borderWidth", 0)
        self.root.option_add("*Scrollbar.relief", "flat")
        self.root.option_add("*Scrollbar.elementBorderWidth", 0)

    def _build_sidebar(self):
        brand = tk.Frame(self.sidebar, bg=COLORS["surface"])
        brand.pack(fill="x", padx=18, pady=(24, 25))

        # Bold fierce title: Xeon-AI
        tk.Label(brand, text="Xeon-AI", bg=COLORS["surface"], fg="#F8FAFC", font=ui_font(22, "bold")).pack(anchor="w")

        # Tracked neon subtitle: TRANSLATOR
        sub_frame = tk.Frame(brand, bg=COLORS["surface"])
        sub_frame.pack(anchor="w", pady=(2, 0))
        tk.Label(sub_frame, text="T R A N S L A T O R", bg=COLORS["surface"], fg=COLORS["primary"], font=ui_font(10, "bold")).pack(anchor="w")

        # Decorative neon line bar
        line_bar = tk.Frame(brand, bg=COLORS["primary"], height=2)
        line_bar.pack(fill="x", pady=(10, 0))

        self.nav_buttons = {}
        for key, label in (("translator", "Translator"), ("history", "History"), ("api_docs", "API Documentation"), ("about", "About Developer")):
            btn = tk.Button(self.sidebar, text=label, anchor="w", bd=0, relief="flat", cursor="hand2", padx=18, pady=12, bg=COLORS["surface"], fg=COLORS["muted"], activebackground=COLORS["card"], activeforeground=COLORS["text"], font=ui_font(10, "medium"))
            btn.pack(fill="x", padx=12, pady=3)
            self._apply_nav_hover(btn, key)
            self.nav_buttons[key] = btn
        bottom = tk.Frame(self.sidebar, bg=COLORS["surface"])
        bottom.pack(side="bottom", fill="x", padx=20, pady=20)
        tk.Label(bottom, text="Fast • Clean • Private History", bg=COLORS["surface"], fg=COLORS["muted"], font=ui_font(8)).pack(anchor="w")

    def _apply_nav_hover(self, btn, key):
        def _enter(e):
            if getattr(self, "active_nav_key", None) != key:
                btn.configure(bg=COLORS["card2"], fg=COLORS["text"])
        def _leave(e):
            if getattr(self, "active_nav_key", None) != key:
                btn.configure(bg=COLORS["surface"], fg=COLORS["muted"])
        btn.bind("<Enter>", _enter)
        btn.bind("<Leave>", _leave)

    def set_nav_active(self, key):
        self.active_nav_key = key
        for k, btn in self.nav_buttons.items():
            active = k == key
            btn.configure(bg=COLORS["card"] if active else COLORS["surface"], fg=COLORS["text"] if active else COLORS["muted"])

    def update_network_status(self, text, color):
        self.network_label.config(text=text, fg=color)
