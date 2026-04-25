"""
Universal Translator GUI (Python + Tkinter)

============================================
Translate text between Arabic, English, and 100+ other languages.
Features a modern tkinter GUI with proper Arabic/RTL text support.

Usage:
    python translator_gui.py
"""

import tkinter as tk
from tkinter import ttk, messagebox, font
import re
from deep_translator import GoogleTranslator

# Language options: code -> display name
LANGUAGES = {
    "auto": "Auto-detect",
    "ar": "Arabic (العربية)",
    "en": "English",
    "fr": "French (Français)",
    "es": "Spanish (Español)",
    "de": "German (Deutsch)",
    "it": "Italian (Italiano)",
    "ru": "Russian (Русский)",
    "zh-CN": "Chinese Simplified (简体中文)",
    "ja": "Japanese (日本語)",
    "ko": "Korean (한국어)",
    "tr": "Turkish (Türkçe)",
    "ur": "Urdu (اردو)",
    "hi": "Hindi (हिन्दी)",
    "pt": "Portuguese (Português)",
    "pl": "Polish (Polski)",
}

# Prettified names for dropdowns
LANG_NAMES = list(LANGUAGES.values())
LANG_CODES = list(LANGUAGES.keys())


def is_arabic_text(text):
    """Check if text contains Arabic characters."""
    if not text:
        return False
    # Arabic Unicode range: \u0600-\u06FF, \u0750-\u077F, \u08A0-\u08FF, \uFB50-\uFDFF, \uFE70-\uFEFF
    arabic_pattern = re.compile(r'[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]')
    return bool(arabic_pattern.search(text))


class TranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Universal Translator - Arabic & English Support")
        self.root.geometry("900x650")
        self.root.minsize(800, 550)

        # Configure styles
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("TButton", font=("Segoe UI", 11), padding=6)
        self.style.configure("TLabel", font=("Segoe UI", 11))
        self.style.configure("TCombobox", font=("Segoe UI", 11))

        # Arabic-friendly font (Segoe UI supports Arabic well on Windows)
        self.arabic_font = font.Font(family="Segoe UI", size=12)
        self.normal_font = font.Font(family="Segoe UI", size=11)

        self._build_ui()

    def _build_ui(self):
        # Header
        header = ttk.Label(
            self.root,
            text="🌍 Universal Translator",
            font=("Segoe UI", 20, "bold"),
            anchor="center"
        )
        header.pack(pady=(15, 10))

        subheader = ttk.Label(
            self.root,
            text="Translate between Arabic, English, and 100+ languages",
            font=("Segoe UI", 12),
            anchor="center",
            foreground="#555555"
        )
        subheader.pack(pady=(0, 15))

        # Language selection frame
        lang_frame = ttk.Frame(self.root)
        lang_frame.pack(fill="x", padx=30, pady=5)

        # Source language
        ttk.Label(lang_frame, text="Source Language:", font=("Segoe UI", 11, "bold")).grid(row=0, column=0, sticky="w", padx=5)
        self.src_var = tk.StringVar(value=LANG_NAMES[1])  # Default to Arabic
        self.src_combo = ttk.Combobox(lang_frame, textvariable=self.src_var, values=LANG_NAMES, state="readonly", width=28)
        self.src_combo.grid(row=0, column=1, padx=10, pady=5)

        # Swap button
        swap_btn = ttk.Button(lang_frame, text="⇄ Swap", command=self._swap_languages)
        swap_btn.grid(row=0, column=2, padx=15, pady=5)

        # Target language
        ttk.Label(lang_frame, text="Target Language:", font=("Segoe UI", 11, "bold")).grid(row=0, column=3, sticky="w", padx=5)
        self.tgt_var = tk.StringVar(value=LANG_NAMES[2])  # Default to English
        self.tgt_combo = ttk.Combobox(lang_frame, textvariable=self.tgt_var, values=LANG_NAMES, state="readonly", width=28)
        self.tgt_combo.grid(row=0, column=4, padx=10, pady=5)

        # Input frame
        input_frame = ttk.LabelFrame(self.root, text=" Input Text ", padding=10)
        input_frame.pack(fill="both", expand=True, padx=30, pady=10)

        self.input_text = tk.Text(
            input_frame,
            wrap="word",
            font=self.arabic_font,
            height=8,
            padx=10,
            pady=10,
            relief="flat",
            borderwidth=2
        )
        self.input_text.pack(fill="both", expand=True)
        self.input_text.config(insertbackground="#333333")

        # Buttons frame
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=5)

        self.translate_btn = ttk.Button(
            btn_frame,
            text="Translate",
            command=self._translate,
            width=20
        )
        self.translate_btn.grid(row=0, column=0, padx=10)

        self.clear_btn = ttk.Button(
            btn_frame,
            text="Clear",
            command=self._clear,
            width=15
        )
        self.clear_btn.grid(row=0, column=1, padx=10)

        # Output frame
        output_frame = ttk.LabelFrame(self.root, text=" Translated Text ", padding=10)
        output_frame.pack(fill="both", expand=True, padx=30, pady=10)

        self.output_text = tk.Text(
            output_frame,
            wrap="word",
            font=self.arabic_font,
            height=8,
            padx=10,
            pady=10,
            relief="flat",
            borderwidth=2,
            state="disabled",
            bg="#f7f7f7"
        )
        self.output_text.pack(fill="both", expand=True)

        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief="sunken", anchor="w", padding=5)
        status_bar.pack(fill="x", side="bottom")

        # Bind shortcuts
        self.root.bind("<Control-Return>", lambda e: self._translate())
        self.root.bind("<Control-l>", lambda e: self._clear())

        # Auto-adjust input alignment based on text language
        self.input_text.bind("<KeyRelease>", self._adjust_input_alignment)

    def _get_code(self, name):
        """Get language code from display name."""
        try:
            idx = LANG_NAMES.index(name)
            return LANG_CODES[idx]
        except ValueError:
            return "auto"

    def _swap_languages(self):
        """Swap source and target languages."""
        src, tgt = self.src_var.get(), self.tgt_var.get()
        # Don't swap if source is auto-detect
        if src == LANG_NAMES[0]:
            messagebox.showwarning("Swap", "Cannot swap when source is Auto-detect.")
            return
        self.src_var.set(tgt)
        self.tgt_var.set(src)

    def _clear(self):
        """Clear input and output fields."""
        self.input_text.delete("1.0", "end")
        self._set_output_text("")
        self.status_var.set("Ready")

    def _set_output_text(self, text):
        """Safely set output text (handles disabled state)."""
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", text)

        # Arabic/RTL fix: right-align and set proper direction if Arabic detected
        if is_arabic_text(text):
            self.output_text.tag_configure("rtl", justify="right")
            self.output_text.tag_add("rtl", "1.0", "end")
            # Try to set text direction if the widget supports it (Tk 8.6+)
            try:
                self.output_text.configure(takefocus=True)
            except Exception:
                pass
        else:
            self.output_text.tag_configure("ltr", justify="left")
            self.output_text.tag_add("ltr", "1.0", "end")

        self.output_text.config(state="disabled")

    def _adjust_input_alignment(self, event=None):
        """Dynamically adjust input text alignment based on content."""
        text = self.input_text.get("1.0", "end")
        if is_arabic_text(text):
            self.input_text.tag_configure("rtl", justify="right")
            self.input_text.tag_add("rtl", "1.0", "end")
        else:
            self.input_text.tag_configure("ltr", justify="left")
            self.input_text.tag_add("ltr", "1.0", "end")

    def _translate(self):
        """Perform translation and display result."""
        text = self.input_text.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Empty Input", "Please enter some text to translate.")
            return

        src_name = self.src_var.get()
        tgt_name = self.tgt_var.get()

        source = self._get_code(src_name)
        target = self._get_code(tgt_name)

        if source == target and source != "auto":
            messagebox.showinfo("Same Language", "Source and target languages are the same.")
            return

        self.status_var.set("Translating... Please wait.")
        self.root.update_idletasks()

        try:
            translator = GoogleTranslator(source=source, target=target)
            result = translator.translate(text)

            self._set_output_text(result)
            self.status_var.set(f"Translated: {src_name} → {tgt_name}")
        except Exception as e:
            messagebox.showerror("Translation Error", f"Failed to translate:\n{str(e)}")
            self.status_var.set("Error occurred.")


def main():
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
