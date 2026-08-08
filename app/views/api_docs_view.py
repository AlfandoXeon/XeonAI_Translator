import tkinter as tk
from tkinter import ttk
from ..utils.constants import COLORS
from ..utils.fonts import ui_font

CODE_EXAMPLES = {
    "python": (
        "Python (requests)",
        """import requests

url = "https://api.mymemory.translated.net/get"
params = {
    "q": "Halo dunia!",
    "langpair": "id|en"
}

response = requests.get(url, params=params, timeout=10)
data = response.json()

translated_text = data.get("responseData", {}).get("translatedText")
print("Result:", translated_text)
# Output: Hello World!"""
    ),
    "javascript": (
        "JavaScript (fetch)",
        """const text = "Halo dunia!";
const sourceLang = "id";
const targetLang = "en";

const url = `https://api.mymemory.translated.net/get?q=${encodeURIComponent(text)}&langpair=${sourceLang}|${targetLang}`;

fetch(url)
  .then(res => res.json())
  .then(data => {
    console.log("Result:", data.responseData.translatedText);
  })
  .catch(err => console.error("Error:", err));"""
    ),
    "curl": (
        "cURL (Terminal)",
        """curl -X GET "https://api.mymemory.translated.net/get?q=Halo%20dunia!&langpair=id|en" \\
  -H "Accept: application/json\""""
    ),
}

class ApiDocsView:
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller
        self.frame = tk.Frame(parent, bg=COLORS["bg"])
        self.active_lang = "python"
        self._build()

    def _build(self):
        self.frame.grid_rowconfigure(1, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)

        # Header
        header = tk.Frame(self.frame, bg=COLORS["bg"])
        header.grid(row=0, column=0, sticky="ew", padx=34, pady=(25, 14))
        header.grid_columnconfigure(0, weight=1)

        title_box = tk.Frame(header, bg=COLORS["bg"])
        title_box.grid(row=0, column=0, sticky="w")
        tk.Label(title_box, text="API Documentation", bg=COLORS["bg"], fg=COLORS["text"], font=ui_font(24, "bold")).pack(anchor="w")
        tk.Label(title_box, text="Integration guide, endpoints, and code examples for developers.", bg=COLORS["bg"], fg=COLORS["muted"], font=ui_font(10)).pack(anchor="w", pady=(2, 0))

        # Main scrollable body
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

        self._build_endpoint_card()
        self._build_code_examples_card()
        self._build_params_table()

    def _build_endpoint_card(self):
        card = tk.Frame(self.content, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        card.pack(fill="x", pady=(0, 16), padx=(0, 10))

        top = tk.Frame(card, bg=COLORS["card"])
        top.pack(fill="x", padx=20, pady=16)

        # GET Badge
        badge = tk.Label(top, text="GET", bg=COLORS["success"], fg="#000000", font=ui_font(9, "bold"), padx=10, pady=4)
        badge.pack(side="left", padx=(0, 12))

        endpoint_text = "https://api.mymemory.translated.net/get"
        tk.Label(top, text=endpoint_text, bg=COLORS["card"], fg=COLORS["primary"], font=ui_font(12, "bold")).pack(side="left")

        desc = tk.Label(
            card,
            text="General translation API endpoint provided by MyMemory. Free tier does not require an API key for up to 5,000 chars/day.",
            bg=COLORS["card"],
            fg=COLORS["muted"],
            font=ui_font(9),
            anchor="w",
            justify="left"
        )
        desc.pack(fill="x", padx=20, pady=(0, 16))

    def _build_code_examples_card(self):
        card = tk.Frame(self.content, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        card.pack(fill="x", pady=(0, 16), padx=(0, 10))

        header = tk.Frame(card, bg=COLORS["card"])
        header.pack(fill="x", padx=20, pady=(16, 12))
        header.grid_columnconfigure(0, weight=1)

        tk.Label(header, text="Code Snippets", bg=COLORS["card"], fg=COLORS["text"], font=ui_font(12, "bold")).grid(row=0, column=0, sticky="w")

        # Copy button
        self.copy_btn = tk.Button(
            header,
            text="📋 Copy Snippet",
            command=self._copy_code,
            bd=0,
            bg=COLORS["card2"],
            fg=COLORS["text"],
            activebackground=COLORS["primary"],
            activeforeground="white",
            font=ui_font(9, "medium"),
            cursor="hand2",
            padx=14,
            pady=6
        )
        self.copy_btn.grid(row=0, column=1, sticky="e")
        self._apply_hover(self.copy_btn, COLORS["card2"], COLORS["primary"], COLORS["text"], "white")

        # Tabs for language selection
        tabs_bar = tk.Frame(card, bg=COLORS["card"])
        tabs_bar.pack(fill="x", padx=20, pady=(0, 10))

        self.tab_buttons = {}
        for key, (label, _) in CODE_EXAMPLES.items():
            btn = tk.Button(
                tabs_bar,
                text=label,
                command=lambda k=key: self._select_tab(k),
                bd=0,
                bg=COLORS["card2"],
                fg=COLORS["muted"],
                activebackground=COLORS["primary"],
                activeforeground="white",
                font=ui_font(9, "medium"),
                cursor="hand2",
                padx=14,
                pady=6
            )
            btn.pack(side="left", padx=(0, 8))
            self._apply_hover(btn, COLORS["card2"], COLORS["indigo"], COLORS["muted"], "white")
            self.tab_buttons[key] = btn

        # Code display box
        code_box = tk.Frame(card, bg="#060B12", highlightbackground=COLORS["border"], highlightthickness=1)
        code_box.pack(fill="x", padx=20, pady=(0, 16))
        code_box.grid_columnconfigure(0, weight=1)

        self.code_text = tk.Text(
            code_box,
            wrap="none",
            height=14,
            bd=0,
            highlightthickness=0,
            bg="#060B12",
            fg="#E2E8F0",
            insertbackground="white",
            selectbackground=COLORS["primary"],
            font=("Consolas", 10),
            padx=14,
            pady=12
        )
        self.code_text.grid(row=0, column=0, sticky="nsew")

        self._select_tab("python")

    def _build_params_table(self):
        card = tk.Frame(self.content, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        card.pack(fill="x", pady=(0, 20), padx=(0, 10))

        tk.Label(card, text="Query Parameters", bg=COLORS["card"], fg=COLORS["text"], font=ui_font(12, "bold")).pack(anchor="w", padx=20, pady=(16, 12))

        params = [
            ("q", "String", "Required", "Teks yang ingin diterjemahkan (URL Encoded)."),
            ("langpair", "String", "Required", "Pasangan bahasa sumber & tujuan (Format: 'id|en' atau 'autodetect|ja')."),
            ("de", "String", "Optional", "Email pengguna untuk kuota tambahan gratis."),
        ]

        for name, ptype, req, desc in params:
            row = tk.Frame(card, bg=COLORS["card2"], highlightbackground=COLORS["border"], highlightthickness=1)
            row.pack(fill="x", padx=20, pady=(0, 8))

            top = tk.Frame(row, bg=COLORS["card2"])
            top.pack(fill="x", padx=14, pady=(10, 4))

            tk.Label(top, text=name, bg=COLORS["card2"], fg=COLORS["primary"], font=ui_font(10, "bold")).pack(side="left")
            tk.Label(top, text=f"type: {ptype}", bg=COLORS["card2"], fg=COLORS["muted"], font=ui_font(8)).pack(side="left", padx=10)

            req_bg = COLORS["warning"] if req == "Required" else COLORS["muted"]
            tk.Label(top, text=req, bg=req_bg, fg="#000000" if req == "Required" else "white", font=ui_font(7, "bold"), padx=6, pady=1).pack(side="right")

            tk.Label(row, text=desc, bg=COLORS["card2"], fg=COLORS["text"], font=ui_font(9), anchor="w").pack(fill="x", padx=14, pady=(0, 10))

    def _select_tab(self, key):
        self.active_lang = key
        for k, btn in self.tab_buttons.items():
            active = k == key
            btn.config(
                bg=COLORS["primary"] if active else COLORS["card2"],
                fg="white" if active else COLORS["muted"]
            )
        code_content = CODE_EXAMPLES[key][1]
        self.code_text.config(state="normal")
        self.code_text.delete("1.0", "end")
        self.code_text.insert("1.0", code_content)
        self.code_text.config(state="disabled")

    def _copy_code(self):
        code = self.code_text.get("1.0", "end-1c")
        self.frame.clipboard_clear()
        self.frame.clipboard_append(code)
        self.copy_btn.config(text="✓ Copied!", bg=COLORS["success"], fg="#000000")
        self.frame.after(2000, lambda: self.copy_btn.config(text="📋 Copy Snippet", bg=COLORS["card2"], fg=COLORS["text"]))

    def _apply_hover(self, widget, bg_normal, bg_hover, fg_normal, fg_hover):
        widget.bind("<Enter>", lambda e: widget.config(bg=bg_hover, fg=fg_hover) if widget.cget("state") != "disabled" else None)
        widget.bind("<Leave>", lambda e: widget.config(bg=bg_normal, fg=fg_normal) if widget.cget("state") != "disabled" else None)

    def show(self):
        self.frame.grid(row=0, column=0, sticky="nsew")

    def hide(self):
        self.frame.grid_forget()
