if (Test-Path ".venv\Scripts\python.exe") {
    .\.venv\Scripts\python.exe launcher.py
} else {
    python launcher.py
}