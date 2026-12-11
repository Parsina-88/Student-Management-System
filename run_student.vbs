Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "D:\Visual Studio Code\Proje VS Code\Student-Management-System"
WshShell.Run "py student_management_gui.py", 0, False