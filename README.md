# PRODUCER–CONSUMER SIMULATION

**Interactive Concurrency Visualizer · Operating System II**  
Université Dr Yahia Farès de Médéa · Faculty of Sciences · Department of Computer Science  
Academic year: 2026–2027

## Project team

- **TASSIS AYMENE** — Matricule: `202432323913`
- **HAISSAM IBRAHIM** — Matricule: `202332330818`

## Overview

A local Flask application that visualizes the classical Producer–Consumer problem using real Python threads, a bounded FIFO buffer, and three synchronization semaphores. The interface retains the supplied dark visual identity and presents the AI Assistant in a floating chat window.

## Features

- Configurable producer and consumer counts (1–8), buffer capacity (1–12), and worker delays (0.3–8.0 seconds).
- Real producer and consumer threads sharing a `collections.deque`.
- Counting semaphores `empty` and `full`, plus a binary `mutex` semaphore.
- Start, pause, resume, stop, single-step, and reset controls.
- Live process states, buffer occupancy, totals, and expandable activity log.
- Floating Messenger-style AI Assistant with message bubbles, loading feedback, Enter-to-send, and conversation persistence in the browser.
- Optional Groq chat-completions integration. The online assistant receives recent conversation context and the current simulation snapshot.
- Local educational fallback when no API key is configured or the online service is unavailable. The fallback is rule-based and is **not** generative AI.

## Requirements

- Windows 10/11, macOS, or Linux.
- Python 3.10 or newer.
- A modern browser.
- Internet access only for optional online AI responses and remotely hosted web fonts.

## Run on Windows

1. Extract the ZIP archive.
2. Open PowerShell in the `Producer-Consumer-Simulation` folder.
3. Run:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python app.py
```

4. Open `http://127.0.0.1:3000` in your browser.

If PowerShell blocks virtual-environment activation, run the Python executable directly after creating the environment:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

A `run_windows.bat` launcher is also included. It creates the virtual environment if needed, installs the listed dependencies, and starts the local server.

## Optional online AI configuration

The project does not include an API key. To enable online generative answers, create a private `.env` file in this folder and set:

```dotenv
GROQ_API_KEY=your_own_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
PORT=3000
```

The key is read by the server and is not sent to the browser. Do not commit, upload, or share `.env`. If the key is absent or the service is unavailable, the application uses its limited local educational fallback. The application remains usable without an online AI connection.

**Credential safety:** the supplied source archive contained a populated `.env` file. It has been excluded from this cleaned archive. Treat the credential in the original archive as exposed and revoke or rotate it with its provider before using that account again.

## Simulation notes

- A producer acquires an `empty` permit before entering the critical section.
- A consumer acquires a `full` permit before entering the critical section.
- `mutex` serializes changes to the shared deque.
- The producer/consumer delay is applied after an operation, outside the mutex-protected buffer update.
- Reducing capacity below current occupancy is rejected.

## Tests and checks

Run the unit tests:

```powershell
python -m unittest discover -s tests -v
python -m compileall -q app.py assistant.py simulation.py
```

The included tests cover buffer bounds, semaphore snapshot values, pause/resume/reset, step execution, assistant command parsing, fallback responses, and provider error handling. See `docs/Operating_System_II_Producer_Consumer_Report.pdf` for the documented implementation and validation scope.

## Project structure

```text
Producer-Consumer-Simulation/
├── app.py                 # Flask routes and local server
├── assistant.py           # Groq integration, command parsing, local fallback
├── simulation.py          # Threaded bounded-buffer simulation
├── run_windows.bat        # Windows launcher
├── requirements.txt       # Python dependencies
├── .env.example           # Safe environment template
├── templates/index.html   # Application interface
├── static/                # CSS and browser JavaScript
├── tests/                 # Automated tests
├── docs/                  # Report source, diagrams, and final PDF
└── screenshots/            # Supplied application-state captures
```
