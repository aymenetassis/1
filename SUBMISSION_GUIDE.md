# PRODUCER–CONSUMER SIMULATION — Submission Guide

## Academic information

- Institution: Université Dr Yahia Farès de Médéa
- Faculty: Faculty of Sciences
- Department: Computer Science
- Course: Operating Systems II
- Academic year: 2026–2027
- Project: PRODUCER–CONSUMER SIMULATION
- Student: TASSIS AYMENE — Matricule 202432323913
- Student: HAISSAM IBRAHIM — Matricule 202332330818

## Package contents

The project folder contains the Flask application, threaded simulation, optional AI assistant, responsive interface, automated tests, diagrams, Windows launcher, safe environment template, and final academic PDF report.

## Run on Windows

1. Install Python 3.10 or newer.
2. Extract the ZIP archive.
3. Double-click `run_windows.bat`, or follow the PowerShell commands in `README.md`.
4. Open `http://127.0.0.1:3000` in a browser.

The application works without an API key. For optional generative AI, copy `.env.example` to `.env` and add a personal Groq key. Never submit `.env` or share the key.

## Tests

```powershell
python -m unittest discover -s tests -v
python -m compileall -q app.py assistant.py simulation.py
```

The report distinguishes checks completed in the build environment from Flask/browser tests that could not be executed there.
