# Execution Results / Manual Test Table

This document records the manual and automated tests performed for the Library Book Return Tracker.

## How to run

```bash
python -m src.main
python -m pytest
```

## Manual test table

| # | Case | Command / input | Expected | What actually happened | Pass? |
|---|---|---|---|---|---|
| 1 | Normal library input | `python -m src.main` | Read 5 books and display borrowed books | Read 5 books and displayed 3 borrowed books | Yes |
| 2 | Overdue book detection | `python -m src.main` | Identify books with past due dates | On 2026-12-03, identified Python Basics (2026-11-20) and Open Source Handbook (2026-11-25) as overdue. Learning Git was not overdue. Total overdue books: 2. | Yes |
| 3 | Available books filtering | `python -m src.main` | Exclude available books from the borrowed-books table | B002 (Data Science Guide) and B005 (Computer Networks) were excluded. Only B001, B003 and B004 were displayed. Total borrowed books: 3. | Yes |
| 4 | Excel report generation | `python -m src.main` | Create `library_report.xlsx` | Successfully saved `library_report.xlsx` with 3 records | Yes |
| 5 | Automated tests | `python -m pytest` | All project tests pass | 4 tests passed in 0.04 seconds | Yes |
| 6 | Empty CSV input | `python -m src.main --input data/empty.csv --excel empty_report.xlsx` | Display zero borrowed and overdue books without crashing and generate an Excel report | Read 0 records, displayed an empty table, reported 0 borrowed books and 0 overdue books, and successfully saved empty_report.xlsx | Yes |

## Automated tests

Executed on December 3, 2026.

- Python version: 3.12.10
- Pytest version: 9.1.1
- Tests collected: 4
- Tests passed: 4
- Tests failed: 0
- Execution time: 0.04 seconds

## Known limitations

- The program currently uses the sample library CSV file for demonstration.
- The input CSV must contain `book_id`, `title`, `author`, `status`, and `due_date` columns.
- Overdue detection depends on the current system date, so results may change over time.
- The normal input test results above reflect the five-record dataset tested on December 3, 2026.