# Library Book Return Tracker

> A tool that reads a library book list, identifies borrowed and overdue books, and reports which books need to be returned.

**Team B** · @monkeypradip23 · @Rima6 · @prismaa07 · @shresthaissu2005-tech · Track: **A only**

---

## 1. What this tool does

The Library Book Return Tracker helps librarians manage library books by identifying borrowed books and checking which books are overdue.

| Stage | Our project |
|---|---|
| Input | `data/sample_input.csv` containing book_id, title, author, status and due_date |
| Process | Finds borrowed books and identifies books whose due dates have passed |
| Output | A formatted terminal table and an Excel report named `library_report.xlsx` |

## 2. How to run it

### Requirements

- Python 3
- pandas
- rich
- openpyxl
- PyYAML
- loguru
- python-dotenv

### Installation (Windows)

Open PowerShell in the project folder:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

### Run the program

```bash
python -m src.main
```

To specify input and output files:

```bash
python -m src.main --input data/sample_input.csv --config config.yaml --excel library_report.xlsx
```

The program reads the CSV file, identifies borrowed and overdue books, displays a formatted terminal table and generates an Excel report.

### Actual terminal output

The following output was verified on December 3, 2026, using the original five-record sample CSV file.

```text
                      Library Book Return Tracker
┏━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Book ID ┃ Title                ┃ Author     ┃ Status   ┃ Due Date   ┃
┡━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━┩
│ B001    │ Python Basics        │ John Smith │ borrowed │ 2026-11-20 │
│ B003    │ Learning Git         │ David Lee  │ borrowed │ 2026-12-10 │
│ B004    │ Open Source Handbook │ Mary Kim   │ borrowed │ 2026-11-25 │
└─────────┴──────────────────────┴────────────┴──────────┴────────────┘
Borrowed books: 3
Overdue books: 2

Books that need to be returned:
- Python Basics (Due: 2026-11-20)
- Open Source Handbook (Due: 2026-11-25)

Saved library_report.xlsx
```

The program loaded five book records, displayed three borrowed books and identified two overdue books. The Excel report was successfully generated with three records.

Available books are excluded from the output. The results may change depending on the input CSV and the current date.

## 3. Example output

The following is based on a successful run with the sample input:

```text
Library Book Return Tracker

Borrowed books: 3
Overdue books: 2

Books that need to be returned:
- Python Basics (Due: 2026-11-20)
- Open Source Handbook (Due: 2026-11-25)

Saved library_report.xlsx
```

## 4. Processing functions

The project uses two main processing functions in `src/process.py`:

1. `filter_records(records)` – identifies books with borrowed status.
2. `summarize(records)` – counts borrowed books and identifies overdue books.

## 5. Technologies and open source libraries

| Library | Purpose |
|---|---|
| pandas | Reads and processes CSV book records |
| rich | Displays formatted terminal tables |
| openpyxl | Supports Excel report generation |
| PyYAML | Reads configuration files |
| loguru | Provides application logging |
| python-dotenv | Loads environment variables |

See `THIRD_PARTY.md` for open-source license information.

## 6. Team members

- @monkeypradip23
- @Rima6
- @prismaa07
- @shresthaissu2005-tech

## 7. Repository structure

```text
team-b-project/
├── data/
│   └── sample_input.csv
├── docs/
│   ├── project-plan.md
│   └── manual-test-table.md
├── src/
│   ├── main.py
│   ├── io_utils.py
│   └── process.py
├── tests/
│   └── test_process.py
├── README.md
├── LICENSE
├── requirements.txt
├── THIRD_PARTY.md
├── AI_USAGE.md
└── CONTRIBUTING.md
```

## 8. Team rules

- Work on feature branches instead of pushing directly to main.
- Open a pull request for completed work.
- Get a teammate to review and approve the pull request.
- Explain every line of submitted code.
- Record AI assistance in `AI_USAGE.md`.
- Never commit passwords, API keys or personal information.

## 9. Testing

Run automated tests:

```bash
python -m pytest
```

Check that the program runs:

```bash
python -m src.main
```

The current automated test suite has 4 passing tests.