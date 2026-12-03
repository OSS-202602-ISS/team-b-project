
"""Entry point for the Library Book Return Tracker."""

from __future__ import annotations

import argparse

from dotenv import load_dotenv
from loguru import logger

from src import io_utils, process


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Library Book Return Tracker"
    )
    parser.add_argument(
        "--input",
        default="data/sample_input.csv",
        help="input library CSV file"
    )
    parser.add_argument(
        "--config",
        default="config.yaml",
        help="YAML config file"
    )
    parser.add_argument(
        "--excel",
        default="library_report.xlsx",
        help="Excel output file"
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    load_dotenv()

    args = parse_args(argv)
    config = io_utils.load_config(args.config)
    records = io_utils.read_records(args.input)

    borrowed = process.filter_records(records)
    summary = process.summarize(borrowed)

    io_utils.render_table(
        borrowed,
        title=config.get("title", "Library Book Return Tracker")
    )

    print(f"Borrowed books: {summary['count']}")
    print(f"Overdue books: {summary['overdue_count']}")

    if summary["overdue"]:
        print("\nBooks that need to be returned:")
        for book in summary["overdue"]:
            print(f"- {book['title']} (Due: {book['due_date']})")

    io_utils.save_excel(borrowed, args.excel)

    logger.info("Library Book Return Tracker completed successfully")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
