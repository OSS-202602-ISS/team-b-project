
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
| 2 | Overdue book detection | `python -m src.main` | Identify books with past due dates | Identified Python Basics and Open Source Handbook as overdue | Yes |
| 3 | Available books filtering | `python -m src.main` | Exclude available books from the borrowed-books table | Only 3 borrowed books were displayed | Yes |
| 4 | Excel report generation | `python -m src.main` | Create `library_report.xlsx` | Successfully saved `library_report.xlsx` | Yes |
| 5 | Automated tests | `python -m pytest` | All project tests pass | 4 tests passed in 0.02 seconds | Yes |

## Automated tests

Run `python -m pytest` and record the actual result here.

## Known limitations

- The program currently uses the sample library CSV file for demonstration.
- The input CSV must contain `book_id`, `title`, `author`, `status`, and `due_date` columns.
