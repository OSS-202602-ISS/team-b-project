
"""Tests for the Library Book Return Tracker."""

from datetime import date, timedelta

from src.process import filter_records, format_label, summarize


SAMPLE = [
    {
        "book_id": "B001",
        "title": "Python Basics",
        "author": "John Smith",
        "status": "borrowed",
        "due_date": "2026-11-20",
    },
    {
        "book_id": "B002",
        "title": "Data Science Guide",
        "author": "Jane Brown",
        "status": "available",
        "due_date": "",
    },
    {
        "book_id": "B003",
        "title": "Learning Git",
        "author": "David Lee",
        "status": "borrowed",
        "due_date": "2026-12-10",
    },
]


def test_format_label():
    """Check that labels are formatted correctly."""
    assert format_label("  python basics ") == "Python Basics"


def test_filter_records_keeps_only_borrowed_books():
    """Check that only borrowed books are selected."""
    kept = filter_records(SAMPLE)

    assert [book["book_id"] for book in kept] == ["B001", "B003"]
    assert len(SAMPLE) == 3, "filter_records must not modify the original list"


def test_summarize_counts_overdue_books():
    """Check borrowed book count and overdue book identification."""
    today = date.today()
    yesterday = (today - timedelta(days=1)).isoformat()
    tomorrow = (today + timedelta(days=1)).isoformat()

    books = [
        {"title": "Overdue Book", "due_date": yesterday},
        {"title": "Not Overdue Book", "due_date": tomorrow},
    ]

    summary = summarize(books)

    assert summary["count"] == 2
    assert summary["overdue_count"] == 1
    assert summary["overdue"][0]["title"] == "Overdue Book"


def test_summarize_empty_list():
    """Check that an empty list produces zero counts."""
    assert summarize([]) == {
        "count": 0,
        "overdue": [],
        "overdue_count": 0,
    }
