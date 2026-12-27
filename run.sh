#!/bin/sh
cd "$(dirname "$0")" || exit 1
[ -d .venv ] || python3 -m venv .venv || python -m venv .venv || exit 1
py=.venv/bin/python
[ -x "$py" ] || py=.venv/Scripts/python.exe
"$py" -m pip install -q -r requirements.txt || exit 1
echo "Open http://127.0.0.1:${PORT:-5000}"
exec "$py" app.py
