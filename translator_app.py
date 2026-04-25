"""
Universal Translator App (Python)
==================================
Translate text between Arabic, English, and 100+ other languages.
Uses deep_translator (Google Translate engine) under the hood.

Supported quick pairs:
    Arabic (ar) ↔ English (en)
    + Any language pair supported by Google Translate

Usage:
    python translator_app.py
"""

import sys
from deep_translator import GoogleTranslator, single_detection

# Quick-access language map (code: name)
COMMON_LANGUAGES = {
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


def get_all_languages():
    """Return all supported language codes and names from GoogleTranslator."""
    return GoogleTranslator().get_supported_languages(as_dict=True)


def detect_language(text):
    """Detect the language of the given text."""
    try:
        # single_detection requires an API key for some providers,
        # but GoogleTranslator does auto-detection when source='auto'
        return "auto"
    except Exception:
        return "auto"


def translate_text(text, target, source="auto"):
    """
    Translate text from source language to target language.

    Args:
        text (str): Text to translate.
        target (str): Target language code (e.g., 'ar', 'en').
        source (str): Source language code or 'auto' for auto-detect.

    Returns:
        str: Translated text.
    """
    try:
        translator = GoogleTranslator(source=source, target=target)
        return translator.translate(text)
    except Exception as e:
        return f"[Translation Error: {e}]"


def display_menu():
    """Display the main menu."""
    print("\n" + "=" * 55)
    print("         🌍 UNIVERSAL TRANSLATOR APP")
    print("=" * 55)
    print("1. Translate (Custom Languages)")
    print("2. Quick Translate: Arabic ↔ English")
    print("3. List Common Languages")
    print("4. Show All Supported Languages")
    print("5. Exit")
    print("=" * 55)


def quick_arabic_english():
    """Quick translation between Arabic and English."""
    print("\n--- Quick Arabic ↔ English ---")
    print("1. Arabic → English")
    print("2. English → Arabic")
    sub = input("Select direction (1 or 2): ").strip()

    if sub == "1":
        source, target = "ar", "en"
        prompt = "Enter Arabic text: "
    elif sub == "2":
        source, target = "en", "ar"
        prompt = "Enter English text: "
    else:
        print("⚠️  Invalid choice.")
        return

    text = input(prompt).strip()
    if not text:
        print("⚠️  No text entered.")
        return

    print("\n⏳ Translating...")
    result = translate_text(text, target, source)
    print(f"\n📜 Original  ({source}): {text}")
    print(f"📖 Translated ({target}): {result}")


def custom_translate():
    """Translate with user-defined source and target languages."""
    print("\n--- Custom Translation ---")
    print("Tip: Use 'auto' for source to auto-detect the language.")
    source = input("Enter source language code (e.g., en, ar, fr) [auto]: ").strip().lower()
    if not source:
        source = "auto"

    target = input("Enter target language code (e.g., ar, en, es): ").strip().lower()
    if not target:
        print("⚠️  Target language is required.")
        return

    print("Enter the text you want to translate:")
    text = input("> ").strip()
    if not text:
        print("⚠️  No text entered.")
        return

    print("\n⏳ Translating...")
    result = translate_text(text, target, source)
    print(f"\n📜 Original  ({source}): {text}")
    print(f"📖 Translated ({target}): {result}")


def list_common_languages():
    """Display commonly used languages with their codes."""
    print("\n--- Common Languages ---")
    for code, name in COMMON_LANGUAGES.items():
        print(f"  {code:<8} → {name}")


def list_all_languages():
    """Display all supported languages."""
    print("\n⏳ Fetching supported languages...")
    try:
        languages = get_all_languages()
        print(f"\n--- All Supported Languages ({len(languages)}) ---")
        # Print in columns for readability
        items = list(languages.items())
        for i in range(0, len(items), 3):
            row = items[i:i+3]
            line = ""
            for code, name in row:
                line += f"{code:<8} → {name:<25}"
            print(line)
    except Exception as e:
        print(f"⚠️  Could not fetch languages: {e}")


def main():
    """Main application loop."""
    print("\n🌐 Welcome to the Universal Translator!")
    print("   Supports Arabic, English, and 100+ other languages.")

    while True:
        display_menu()
        choice = input("👉 Enter your choice (1-5): ").strip()

        if choice == "1":
            custom_translate()
        elif choice == "2":
            quick_arabic_english()
        elif choice == "3":
            list_common_languages()
        elif choice == "4":
            list_all_languages()
        elif choice == "5":
            print("\n👋 Thank you for using Universal Translator! Goodbye.")
            sys.exit(0)
        else:
            print("⚠️  Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()

