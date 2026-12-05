CREATE TABLE balance (
    account TEXT NOT NULL,
    period TEXT NOT NULL,
    opening INTEGER NOT NULL,
    debit INTEGER NOT NULL CHECK(debit >= 0),
    credit INTEGER NOT NULL CHECK(credit >= 0),
    closing INTEGER NOT NULL,
    PRIMARY KEY(account, period)
);
