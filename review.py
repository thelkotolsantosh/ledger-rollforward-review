"""Reconcile monthly balances using debit-positive integer minor units."""
import argparse
import csv
import json
import re
import sqlite3
from contextlib import closing
from pathlib import Path

HEADER = ["account", "period", "opening", "debit", "credit", "closing"]


def month_index(period):
    if not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", period) or period.startswith("0000"):
        raise ValueError("period must be YYYY-MM")
    return int(period[:4]) * 12 + int(period[-2:])


def reconcile(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != HEADER:
        raise ValueError("unexpected CSV header")
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(Path(__file__).with_name("migrations").joinpath("001_balances.sql").read_text())
        with db:
            for account, period, *amounts in rows:
                month_index(period)
                if not account.strip() or len(amounts) != 4:
                    raise ValueError(f"invalid record on line {rows.line_num}")
                if any(not re.fullmatch(r"-?[0-9]+", value) for value in amounts):
                    raise ValueError(f"expected integer minor units on line {rows.line_num}")
                db.execute("INSERT INTO balance VALUES (?,?,?,?,?,?)", (account, period, *map(int, amounts)))
        previous = {}
        findings = []
        checked = 0
        for account, period, opening, debit, credit, actual in db.execute("SELECT * FROM balance ORDER BY account, period"):
            checked += 1
            month = month_index(period)
            expected = opening + debit - credit
            if actual != expected:
                findings.append(dict(account=account, period=period, issue="closing_variance", delta=actual-expected))
            if account in previous:
                last_month, last_close = previous[account]
                if month != last_month + 1:
                    findings.append(dict(account=account, period=period, issue="period_gap", missing_months=month-last_month-1))
                elif opening != last_close:
                    findings.append(dict(account=account, period=period, issue="opening_variance", delta=opening-last_close))
            previous[account] = month, actual
        return dict(checked=checked, findings=findings)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    args = parser.parse_args()
    try:
        with open(args.csv_path, encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(reconcile(stream), indent=2))
    except (OSError, ValueError, OverflowError, sqlite3.Error, csv.Error) as error:
        parser.exit(2, f"Invalid report input: {error}\n")


if __name__ == "__main__":
    main()
