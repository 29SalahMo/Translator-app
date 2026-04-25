# Universal Translator (Tkinter)

A lightweight **Python + Tkinter** desktop translator with **Arabic/RTL support**, language swapping, and Google Translate powered by [`deep-translator`](https://pypi.org/project/deep-translator/).

## Features

- Arabic-friendly UI + **RTL auto alignment**
- Source/target language dropdowns + **swap**
- Keyboard shortcuts: **Ctrl+Enter** (translate), **Ctrl+L** (clear)
- Build a single-file Windows **`.exe`** with a custom icon (PyInstaller)

## Run from source (Python)

```powershell
cd "d:\learn python"
python .\translator_gui.py
```

## Run the EXE (Windows)

If you downloaded/cloned this repo and just want to run the app:

1. Go to `dist`
2. Run `UniversalTranslator.exe`

PowerShell:

```powershell
cd "d:\learn python"
.\dist\UniversalTranslator.exe
```

If Windows blocks it:
- Right-click the EXE → **Properties** → check **Unblock** → **Apply**

## Build Windows EXE (recommended)

This repo includes a one-click build script that:
- creates a virtual environment (`.venv`)
- installs dependencies
- generates `app.ico`
- builds a single-file `.exe`

```powershell
cd "d:\learn python"
powershell -ExecutionPolicy Bypass -File .\build_exe.ps1
```

Output:
- EXE: `dist\UniversalTranslator.exe`
- Icon file: `app.ico`

## Files

- `translator_gui.py`: main GUI app
- `build_exe.ps1`: Windows build script
- `make_icon.py`: generates `app.ico`
- `requirements.txt`: dependencies

## Notes

- The translator uses online translation via Google Translate through `deep-translator`, so **internet connection is required**.

