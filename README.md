# MoneyMind V1

This project is intentionally small and beginner-friendly.

It does only these things for Version 1:

- upload a bank statement PDF
- extract text from the PDF
- find simple transactions
- save them in a SQLite database
- show them in a simple webpage

## Simple project structure

- [app.py](app.py) — the main file for the backend and webpage
- [requirements.txt](requirements.txt) — the Python packages needed for this version
- [uploads](uploads) — folder where uploaded PDF files are stored
- [transactions.db](transactions.db) — SQLite database created when the app runs

## Why each file exists

### [app.py](app.py)

Purpose:
- This is the main app file.

Why it exists:
- It keeps everything in one place so a beginner can read the whole project easily.

What goes inside it:
- FastAPI app setup
- a simple homepage
- PDF upload handling
- PDF text extraction
- transaction parsing
- saving transactions to SQLite

### [requirements.txt](requirements.txt)

Purpose:
- Lists the Python packages needed to run the project.

Why it exists:
- It makes setup simple.

What goes inside it:
- FastAPI
- Uvicorn
- pypdf

### [uploads](uploads)

Purpose:
- Stores uploaded PDF files temporarily.

Why it exists:
- It is simple and easy to understand.

What goes inside it:
- PDF files you upload while testing the app

### [transactions.db](transactions.db)

Purpose:
- Stores the parsed transactions.

Why it exists:
- This is the database for Version 1.

What goes inside it:
- One table with transaction text and amounts

## How to run it

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

Then open http://127.0.0.1:8000

