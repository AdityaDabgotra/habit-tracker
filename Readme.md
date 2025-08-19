Habit Tracker (CLI)
A simple, good‑looking command‑line habit tracker. Add habits, log daily progress, and see streaks — all from the terminal, with zero external dependencies.

✨ Features
Add and track unlimited habits.

One‑command daily logging.

View totals and current streaks.

Local JSON storage (no accounts, works offline).

Clean CLI with clear feedback.

🧰 Tech Stack
Python 3.10+

argparse for the CLI

JSON for persistence

pathlib and datetime for robust paths/dates

🚀 Quick Start
Clone and enter the project

git clone <your-repo-url>

cd habit-tracker

(Optional) Create a virtual environment

python -m venv .venv

. .venv/bin/activate # Windows: ..venv\Scripts\Activate.ps1

Run commands

python tracker.py add reading

python tracker.py done reading

python tracker.py list

Example output:

Added habit: reading

Logged 'reading' for 2025-08-19

reading: 5 total, current streak 3

🧭 Commands
Add a habit:

python tracker.py add "<habit_name>"

Mark today as done:

python tracker.py done "<habit_name>"

List habits and streaks:

python tracker.py list

Notes:

Habit names are case‑sensitive.

Double logging the same day is prevented.

📁 Project Structure
tracker.py — CLI and core logic

habits.json — Local datastore (auto‑created)

README.md — This file

LICENSE — Project license (optional but recommended)

🧠 How It Works
Data model (habits.json):

{
"habits": [
{"name": "reading", "log": ["2025-08-17", "2025-08-18", "2025-08-19"]}
]
}

Streaks:

Counts consecutive daily logs backward from the most recent date using ISO dates.

🧪 Testing It Manually
Create two habits and log multiple days.

Manually edit habits.json to simulate past days, then run list to verify streaks update.

Try logging twice on the same day to confirm it’s blocked.

🛠️ Troubleshooting
Python not found:

Check installation: python --version (or py --version on Windows)

Permissions/Unicode issues:

Use quotes around names with spaces and run from a writable directory.

Missing habits.json:

It’s auto‑created next to tracker.py when you first run a command.

🗺️ Roadmap
Flexible schedules (e.g., 3 days/week) and custom streak rules.

Export/import to CSV.

Stats: best streak, adherence rate, heatmap by week.

Notifications (desktop/email).

Package as an installable CLI (pipx support).

Optional TUI with Rich/Textual for a nicer UI.

🤝 Contributing
Fork the repo

Create a feature branch: git checkout -b feature/awesome

Commit: git commit -m "Add awesome"

Push: git push origin feature/awesome

Open a pull request with a clear description and screenshots if UI/UX changes

📜 License
MIT. See LICENSE for details.

🧩 Badges (Optional Flair)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&[CLI](https://img.shields.io/badge/Type-CLI-inform](https://img.shields.io/b: Customize colors/styles on shields.io to match the repo theme.


Adding a habit

Logging done

Listing streaks

🔒 Privacy
Data is stored locally in habits.json and never leaves the machine.