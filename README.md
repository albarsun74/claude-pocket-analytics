# Claude Pocket Analytics

A small offline spending tracker written in Python with Kivy. Built with help from Claude.

## Features
- Record purchases with price, quantity, store, category and date
- Quick Notes shopping reminders with priority P1 to P5
- Monthly budget, daily averages, recurring items and a category pie chart
- CSV import and export, and a refund check list
- Data stays on the device in a local SQLite file

## Run on a computer
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python main.py

## Build an Android APK
Use Linux or WSL with [Buildozer](https://buildozer.readthedocs.io) installed:

    buildozer android debug

The APK is written to `bin/`.

## Optional images
Put `ring.png` and `specs.png` next to `main.py`. The app runs without them.

## Try the import
Open More, then Import CSV, and pick `samples/sample_import.csv`.
Analytics shows only the current month, so change the dates if needed.
