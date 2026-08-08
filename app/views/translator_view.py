import tkinter as tk
from tkinter import ttk
from ..utils.constants import COLORS, LANGUAGES, MAX_INPUT_CHARS
from ..utils.fonts import ui_font

class SearchableCombobox(ttk.Combobox):
    """Custom Combobox with live-search filtering.
    For source language comboboxes, 'Auto Detect' is always kept at index 0 at the top.
    """
    def __init__(self, parent, textvariable, all_values, is_source=False, **kwargs):
        super().__init__(parent, textvariable=textvariable, values=all_values, **kwargs)
        self.all_values = list(all_values)
        self.is_source = is_source
        self._var = textvariable

        self.bind("<KeyRelease>", self._on_key_release)
        self.bind("<Button-1>", self._on_click)
        self.bind("<FocusOut>", self._on_focus_out)

    def _on_click(self, event):
        self._reset_values()

    def _reset_values(self):
        self["values"] = self.all_values

    def _on_key_release(self, event):
        if event.keysym in ("Up", "Down", "Return", "Escape", "Tab", "Right", "Left"):
            return
        query = self.get().strip().lower()
        if not query:
            self._reset_values()
            return

        if self.is_source:
            matches = [v for v in self.all_values if v != "Auto Detect" and query in v.lower()]
            filtered = ["Auto Detect"] + matches
        else:
            filtered = [v for v in self.all_values if query in v.lower()]

        self["values"] = filtered if filtered else self.all_values

    def _on_focus_out(self, event):
        val = self.get().strip()
        if val not in self.all_values:
            matched = next((v for v in self.all_values if v.lower() == val.lower()), None)
            if matched:
                self.set(matched)
            else:
                self._reset_values()
                if self.is_source:
                    self.set("Auto Detect")
                else:
                    self.set("English")


class TranslatorView:
    def __init__(self, parent, controller):
        self.parent = parent
        self.controller = controller
        self.max_input_chars = MAX_INPUT_CHARS
        self.frame = tk.Frame(parent, bg=COLORS["bg"])
        self._build()

    def _build(self):
        self.frame.grid_rowconfigure(3, weight=1)
        self.frame.grid_columnconfigure(0, weight=1)
        self.frame.grid_columnconfigure(1, weight=1)

        header = tk.Frame(self.frame, bg=COLORS["bg"])
        header.grid(row=0, column=0, columnspan=2, sticky="ew", padx=34, pady=(30, 18))
        tk.Label(header, text="Translator", bg=COLORS["bg"], fg=COLORS["text"], font=ui_font(24, "bold")).pack(anchor="w")
        tk.Label(header, text="Translate text quickly without clutter.", bg=COLORS["bg"], fg=COLORS["muted"], font=ui_font(10)).pack(anchor="w", pady=(5, 0))

        langbar = tk.Frame(self.frame, bg=COLORS["bg"])
        langbar.grid(row=1, column=0, columnspan=2, sticky="ew", padx=34, pady=(0, 14))
        langbar.grid_columnconfigure(0, weight=1)
        langbar.grid_columnconfigure(2, weight=1)

        self.source_var = tk.StringVar(value="Auto Detect")
        self.target_var = tk.StringVar(value="English")

        source_values = list(LANGUAGES.keys())
        target_values = [k for k in LANGUAGES.keys() if k != "Auto Detect"]

        self.source_combo = SearchableCombobox(langbar, textvariable=self.source_var, all_values=source_values, is_source=True, font=ui_font(10))
        self.source_combo.grid(row=0, column=0, sticky="ew")

        self.target_combo = SearchableCombobox(langbar, textvariable=self.target_var, all_values=target_values, is_source=False, font=ui_font(10))
        self.target_combo.grid(row=0, column=2, sticky="ew")

        self.source_combo.bind("<<ComboboxSelected>>", self._on_language_change)
        self.target_combo.bind("<<ComboboxSelected>>", self._on_language_change)

        self.swap_btn = tk.Button(langbar, text="↔", command=self.swap_languages, bd=0, bg=COLORS["card2"], fg=COLORS["text"], activebackground=COLORS["primary"], activeforeground="white", font=ui_font(15, "bold"), cursor="hand2", width=4)
        self.swap_btn.grid(row=0, column=1, padx=12)
        self._apply_hover(self.swap_btn, COLORS["card2"], COLORS["primary"], COLORS["text"], "white")

        self._section_label("INPUT", 2, 0)
        self._section_label("TRANSLATION", 2, 1)

        left = tk.Frame(self.frame, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        left.grid(row=3, column=0, sticky="nsew", padx=(34, 10), pady=(6, 10))
        left.grid_rowconfigure(0, weight=1)
        left.grid_columnconfigure(0, weight=1)

        right = tk.Frame(self.frame, bg=COLORS["card"], highlightbackground=COLORS["border"], highlightthickness=1)
        right.grid(row=3, column=1, sticky="nsew", padx=(10, 34), pady=(6, 10))
        right.grid_rowconfigure(0, weight=1)
        right.grid_columnconfigure(0, weight=1)

        self.input = tk.Text(left, wrap="word", bd=0, highlightthickness=0, bg=COLORS["card"], fg=COLORS["text"], insertbackground=COLORS["text"], selectbackground=COLORS["primary"], font=ui_font(12), padx=18, pady=18, undo=True)
        self.input.grid(row=0, column=0, sticky="nsew")

        self.output = tk.Text(right, wrap="word", bd=0, highlightthickness=0, bg=COLORS["card"], fg=COLORS["text"], selectbackground=COLORS["primary"], font=ui_font(12), padx=18, pady=18, state="disabled")
        self.output.grid(row=0, column=0, sticky="nsew")

        self.input.bind("<KeyRelease>", self._on_input)
        self.input.bind("<FocusIn>", lambda e: left.config(highlightbackground=COLORS["primary"]))
        self.input.bind("<FocusOut>", lambda e: left.config(highlightbackground=COLORS["border"]))

        footer = tk.Frame(self.frame, bg=COLORS["bg"])
        footer.grid(row=4, column=0, columnspan=2, sticky="ew", padx=34)
        footer.grid_columnconfigure(0, weight=1)

        self.counter = tk.Label(footer, text="0 / 5,000", bg=COLORS["bg"], fg=COLORS["muted"], font=ui_font(9))
        self.counter.grid(row=0, column=0, sticky="w")

        actions = tk.Frame(self.frame, bg=COLORS["bg"])
        actions.grid(row=5, column=0, columnspan=2, padx=34, pady=(16, 24))

        self.clear_btn = tk.Button(actions, text="Clear", command=self.clear, bd=0, bg=COLORS["card2"], fg=COLORS["text"], activebackground=COLORS["border"], activeforeground=COLORS["text"], font=ui_font(10, "medium"), cursor="hand2", padx=20, pady=10)
        self.clear_btn.pack(side="left", padx=(0, 8))

        self.copy_btn = tk.Button(actions, text="Copy Result", command=self.copy_result, bd=0, bg=COLORS["card2"], fg=COLORS["text"], activebackground=COLORS["border"], activeforeground=COLORS["text"], font=ui_font(10, "medium"), cursor="hand2", padx=20, pady=10)
        self.copy_btn.pack(side="left", padx=8)

        self.translate_btn = tk.Button(actions, text="Translate", command=self.translate, bd=0, bg=COLORS["primary"], fg="#000000", activebackground=COLORS["primary_hover"], activeforeground="#000000", font=ui_font(10, "bold"), cursor="hand2", padx=28, pady=10)
        self.translate_btn.pack(side="left", padx=8)

        self.error_label = tk.Label(self.frame, text="", bg=COLORS["bg"], fg=COLORS["danger"], font=ui_font(9))
        self.error_label.grid(row=6, column=0, columnspan=2, padx=34, sticky="nw")

        self._apply_hover(self.clear_btn, COLORS["card2"], COLORS["border"], COLORS["text"], COLORS["text"])
        self._apply_hover(self.copy_btn, COLORS["card2"], COLORS["border"], COLORS["text"], COLORS["text"])
        self._apply_hover(self.translate_btn, COLORS["primary"], COLORS["primary_hover"], "#000000", "#000000")

    def _apply_hover(self, widget, bg_normal, bg_hover, fg_normal, fg_hover):
        widget.bind("<Enter>", lambda e: widget.config(bg=bg_hover, fg=fg_hover) if widget.cget("state") != "disabled" else None)
        widget.bind("<Leave>", lambda e: widget.config(bg=bg_normal, fg=fg_normal) if widget.cget("state") != "disabled" else None)

    def _section_label(self, text, row, col):
        tk.Label(self.frame, text=text, bg=COLORS["bg"], fg=COLORS["muted"], font=ui_font(8, "semibold")).grid(row=row, column=col, sticky="w", padx=(34 if col == 0 else 10), pady=(5, 0))

    def _on_input(self, event=None):
        value = len(self.input.get("1.0", "end-1c"))
        self.counter.config(text=f"{value:,} / {self.max_input_chars:,}", fg=COLORS["danger"] if value > self.max_input_chars else COLORS["muted"])

    def _on_language_change(self, event=None):
        if self.controller:
            self.controller.save_language_preferences(self.source_var.get(), self.target_var.get())

    def language_code(self, name):
        return LANGUAGES.get(name, "auto")

    def translate(self):
        self._on_language_change()
        self.controller.translate_text(self.input.get("1.0", "end-1c"), self.source_var.get(), self.target_var.get())

    def show_translation(self, text):
        self.output.config(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text)
        self.output.config(state="disabled")

    def clear(self):
        self.input.delete("1.0", "end")
        self.show_translation("")
        self.clear_error()
        self._on_input()
        self.show_status("Cleared", "success")

    def copy_result(self):
        text = self.output.get("1.0", "end-1c").strip()
        if text:
            self.frame.clipboard_clear()
            self.frame.clipboard_append(text)
            self.show_status("Translation copied to clipboard", "success")

    def swap_languages(self):
        if self.source_var.get() == "Auto Detect":
            return
        source, target = self.source_var.get(), self.target_var.get()
        self.source_var.set(target)
        self.target_var.set(source)
        self._on_language_change()

    def set_translating(self, busy):
        state = "disabled" if busy else "normal"
        self.translate_btn.config(state=state, text="Translating…" if busy else "Translate")
        self.clear_btn.config(state=state)
        self.copy_btn.config(state=state)
        self.swap_btn.config(state=state)
        self.source_combo.config(state=state)
        self.target_combo.config(state=state)

    def show_error(self, msg):
        self.error_label.config(text=msg)

    def clear_error(self):
        self.error_label.config(text="")

    def show_status(self, text, kind="info"):
        self.controller.view.show_status(text, kind)

    def show(self):
        self.frame.grid(row=0, column=0, sticky="nsew")

    def hide(self):
        self.frame.grid_forget()

    def refresh_history_if_visible(self):
        self.controller.view.refresh_history_if_visible()
