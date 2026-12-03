# Library Book Return Tracker

> A tool that reads a library book list, identifies borrowed and overdue books, and reports which books need to be returned.

**Team B** · @monkeypradip23 · @Rima6 · @prismaa07 · @shresthaissu2005-tech · Track: **A only**

---

## 1. What this tool does

The Library Book Return Tracker helps manage library books by identifying borrowed books and checking which books are overdue.

| **Stage** | **Our project** |
|---|---|
| Input | `data/books.csv` containing book_id, title, author, status and due_date |
| Process | Finds borrowed books and identifies books whose due dates have passed |
| Output | A formatted terminal table and an Excel report named `library_report.xlsx` |

### Example input

| book_id | title | author | status | due_date |
|---|---|---|---|---|
| B001 | Python Basics | John Smith | borrowed | 2026-11-20 |
| B002 | Data Science | Jane Lee | available | |
| B003 | Web Development | Mark Brown | borrowed | 2026-12-10 |

*Example dates are illustrative.*

---

## 2. How to run it

### Requirements

- Python 3
- pandas
- rich
- openpyxl

### Installation (Windows)

Open Command Prompt in the project folder and run:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

### Run the program

```bash
python -m src.main
```

The program reads the library book CSV file, checks borrowed and overdue books, displays a formatted table in the terminal and generates an Excel report.

To specify input and output files:

```bash
python -m src.main --input data/books.csv --config config.yaml --excel library_report.xlsx
```

---

## 3. Example output

The program displays borrowed and overdue book information in a formatted terminal table.

Example format:

```text
Library Book Return Tracker

Borrowed and Overdue Books

Book ID   Title                 Status
B001      Python Basics         Overdue
B003      Web Development       Borrowed

Excel report saved: library_report.xlsx
```

*This is an illustrative example, not a recorded execution result.*

---

## 4. Processing functions

The project uses two main processing functions in `src/process.py`:

1. `filter_records(records)` – identifies books with borrowed status.
2. `summarize(records)` – identifies borrowed books that have passed their due dates and prepares the report information.

---

## 5. Technologies and open source libraries

| Library | Purpose |
|---|---|
| pandas | Reads and processes CSV book records |
| rich | Displays formatted tables in the terminal |
| openpyxl | Supports Excel report generation |

See `THIRD_PARTY.md` for the open-source licenses.

---

## 6. Repository structure

```text
team-b-project/
├── data/
│   └── books.csv
├── docs/
│   ├── project-plan.md
│   └── manual-test-table.md
├── src/
│   ├── main.py
│   ├── io_utils.py
│   └── process.py
├── tests/
├── README.md
├── LICENSE
├── requirements.txt
├── THIRD_PARTY.md
├── AI_USAGE.md
└── CONTRIBUTING.md
```

---

## 7. Team rules

- Work on feature branches instead of pushing directly to `main`.
- Open a pull request for completed work.
- Get a teammate to review and approve the pull request.
- Explain all submitted code and document AI assistance in `AI_USAGE.md`.

---

## 8. Submission checklist

- [ ] Working source code
- [ ] README with instructions and example output
- [ ] LICENSE completed
- [ ] Pinned library versions in `requirements.txt`
- [ ] THIRD_PARTY.md completed
- [ ] AI_USAGE.md completed
- [ ] Project plan completed
- [ ] Manual test table completed
- [ ] At least 3 issues
- [ ] At least 3 merged team pull requests
- [ ] At least 1 merged feature pull request per member
- [ ] Peer review completed
- [ ] Automated tests pass with `python -m pytest`
