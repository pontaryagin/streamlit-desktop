# Streamlit Desktop Demo

This is a minimal example showing how to run a Streamlit app inside a native window using `pywebview` on Windows.

Setup

1. Create a virtual environment and activate it.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Run

```powershell
python launcher.py
```

Notes

- If `pywebview` is not available the launcher will print the local URL; open `http://localhost:8501` in a browser.

Cache

- This app stores optional per-user cache files for generated data. On Windows the cache is created under `%LOCALAPPDATA%\streamlit-desktop\cache` by default. If `%LOCALAPPDATA%` is not available, a fallback to `~/.cache/streamlit-desktop` is used, and as a last resort a `.cache` folder is created in the current working directory.
- To clear the cache delete the cache folder shown in the app when data is cached, or remove files under the paths above.

Packaging (optional)

1. Install PyInstaller in your environment: `pip install pyinstaller`
2. Create a one-file bundle for the launcher:

```powershell
pyinstaller --onefile launcher.py
```

Packaging tips

- `pywebview` on Windows relies on native libraries. Test the frozen executable on a similar target machine.
- If the frozen app can't find `app.py`, include it via PyInstaller's `--add-data` option or adjust file paths to reference bundled resources.
- For more advanced packaging (icons, data files), consult PyInstaller and `pywebview` docs.
