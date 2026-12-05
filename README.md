# Ledger Rollforward Review

A month-end review tool for accountants and billing QA teams. It reads monthly account summaries and flags closing arithmetic differences, breaks between adjacent balances and missing internal periods.

## Quick start

Download the repository and open its root with Python 3.9+ including sqlite3. All dependencies ship with Python.

    python review.py examples/balances.csv
    python -m unittest discover -s tests -v

The sample checks four balances. Cash closes 50 minor units above the calculated figure in February and opens 100 below January’s reported close. Payables has a one-month gap.

## Workflow and data contract

Export one ledger and currency per file. Use the exact header in examples/balances.csv. Each account has one balance per calendar month. Opening and closing balances are signed, debit-positive amounts in integer minor units. Debit and credit are nonnegative movement totals. Each input amount must fit a signed 64-bit integer.

review.py validates the export and loads it in one transaction into an in-memory SQLite database initialized by migrations/001_balances.sql. It sorts by account and period before checking closing = opening + debit - credit. Delta means reported minus expected. A gap suppresses the opening comparison across that gap. The first observed month has no prior balance check. An account absent from the entire export cannot be detected.

JSON goes to stdout. Findings are valid output with exit code zero. Invalid input exits with code 2. For repeatable reviews, archive the original export, program version and saved report under your accounting team's access controls. Rerun the command to recover the report. This module performs review only. Journal posting and correction approvals are outside its scope. See [FAQ](faq.md).
