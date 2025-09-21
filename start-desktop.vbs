Set WshShell = CreateObject("WScript.Shell")
If CreateObject("Scripting.FileSystemObject").FileExists(".venv\Scripts\python.exe") Then
    WshShell.Run ".venv\Scripts\python.exe launcher.py", 0
Else
    WshShell.Run "python launcher.py", 0
End If