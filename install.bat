@echo off
rem Sets Paperdesk up and adds it to the desktop and Start menu. Run it again after moving this folder.
cd /d "%~dp0"
echo Setting up Paperdesk. This takes a minute the first time.
if not exist .venv\Scripts\pythonw.exe (python -m venv .venv || goto failed)
.venv\Scripts\python -m pip install -q --disable-pip-version-check -r requirements.txt || goto failed
powershell -NoProfile -Command "$ErrorActionPreference='Stop'; $here=(Get-Location).Path; $s=New-Object -ComObject WScript.Shell; foreach($d in 'Desktop','Programs'){ $l=$s.CreateShortcut((Join-Path ([Environment]::GetFolderPath($d)) 'Paperdesk.lnk')); $l.TargetPath=\"$here\.venv\Scripts\pythonw.exe\"; $l.Arguments='desktop.py'; $l.WorkingDirectory=$here; $l.IconLocation=\"$here\static\icon.ico\"; $l.Save() }" || goto failed
echo Done. Open Paperdesk from your desktop or the Start menu.
pause
exit /b 0
:failed
echo Setup didn't finish. The message above says why. Paperdesk needs Python 3 from python.org.
pause
exit /b 1
