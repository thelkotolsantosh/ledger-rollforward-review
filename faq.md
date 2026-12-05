## 1. What is a rollforward?

It reconciles an opening balance plus net movement to the reported close.

## 2. Why check the next opening?

A month can balance internally even when its opening differs from the prior close.

## 3. Who can use this report?

A close reviewer with a monthly account summary export.

## 4. Which exceptions appear?

The report lists closing variances, adjacent opening variances and internal period gaps.

## 5. Which language is used?

Python loads the export and compares signed integer balances.

## 6. Which database is required?

The built-in sqlite3 driver creates a temporary in-memory database.

## 7. What runtime is needed?

Use Python 3.9 or newer with SQLite and memory for the export.

## 8. How do I install it?

Download the source and retain the migrations directory beside review.py.

## 9. How do I select currency?

Prepare a separate file per ledger and currency before running the command.

## 10. How do I run the sample?

Run python review.py examples/balances.csv from the repository root.

## 11. Where is the schema?

migrations/001_balances.sql defines the account-period key and movement constraints.

## 12. How is the expected close calculated?

Add debits to the signed opening balance and subtract credits.

## 13. Which fields are required?

Supply account, period, opening, debit, credit and closing in that order.

## 14. What does delta mean?

It is the reported figure minus the expected figure in the input currency’s minor units.

## 15. How can I review a subset?

Filter by complete account histories before running. Removing months can introduce artificial gaps.

## 16. How are errors reported?

Invalid files produce a diagnostic on stderr and exit code 2.

## 17. Why are duplicate rows rejected?

Each row must represent the entire month for one account. Aggregate detail exports first.

## 18. How do I investigate a gap?

Locate the omitted calendar months in the source ledger and rerun the complete export.

## 19. How do I run the tests?

Use python -m unittest discover -s tests -v in the repository root.

## 20. How should I contribute a correction?

Include a minimal synthetic export, expected findings and a regression test.

## 21. Can the tool verify the first opening?

Only when the preceding month is included in the export.

## 22. Does it post corrections?

It returns findings for an accountant to investigate. Posting requires your normal ERP workflow.

## 23. What could be added next?

An expected account roster could identify accounts missing from the entire file.

## 24. How do I protect ledger details?

Restrict the source CSV and JSON report to authorized reviewers. Account IDs appear in findings.

## 25. Where are recovery instructions?

The README workflow describes archiving inputs and rerunning the report.

