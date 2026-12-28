# A. Database Tables

## The core: fixed records, no SQL

The core has no SQL tables. It writes fixed records in its own files (chapter 4). One ledger line is in appendix B. One account in a snapshot looks like this:

| Field | Bytes |
| --- | --- |
| Account number | 8 |
| Public key of the holder | 32 |
| Home zone | 4 |
| Balance | 8 |
| Money on hold | 8 |
| Fees kept aside | 8 |
| Position of the last line | 8 |
| Hash of the last line | 32 |
| Place of the last line in the files | 8 |
| **Total** | **116** |

The status of an account (open, frozen, closed) comes later, together with freezes. One row in the number index has 32 bytes: the transaction number, a short hash of its order, and its place in the ledger.

## Layers 2 to 5: SQLite

The software now uses the tables for layer 2, with some additions. The other tables are a proposal. We tested that SQLite accepts them, that the customer ledger refuses to change, delete or replace a line, and that a fee can't be taken twice for one day. The file is [layers.sql](layers.sql).

```sql
-- Tables for layers 2 to 5. Each layer has its own SQLite file.
-- Amounts are millionths of a currency unit. Times are UTC in milliseconds.

-- In every file: orders are saved here first, then sent to the core.
CREATE TABLE order_out (
  transaction_no BLOB    PRIMARY KEY CHECK (length(transaction_no) = 16),
  order_bytes    BLOB    NOT NULL,            -- the signed order
  created_ms     INTEGER NOT NULL,
  state          TEXT    NOT NULL DEFAULT 'waiting'
                 CHECK (state IN ('waiting', 'paid', 'refused')),
  receipt        BLOB                         -- signed answer of the core
) STRICT;

-- Layer 2: customers
CREATE TABLE customer (
  customer_id BLOB    PRIMARY KEY CHECK (length(customer_id) = 16),
  kind        TEXT    NOT NULL
              CHECK (kind IN ('person', 'organisation', 'group', 'protected')),
  created_ms  INTEGER NOT NULL
) STRICT;

CREATE TABLE may_act (                        -- members, staff and guardians
  customer_id BLOB    NOT NULL REFERENCES customer,
  actor_id    BLOB    NOT NULL REFERENCES customer,
  role        TEXT    NOT NULL CHECK (role IN ('member', 'staff', 'guardian')),
  from_ms     INTEGER NOT NULL,
  until_ms    INTEGER,
  PRIMARY KEY (customer_id, actor_id, from_ms)
) STRICT;

CREATE TABLE customer_entry (                 -- the customer ledger
  position         INTEGER PRIMARY KEY,
  account_no       TEXT    NOT NULL CHECK (length(account_no) = 16),
  customer_id      BLOB    NOT NULL REFERENCES customer,
  utc_ms           INTEGER NOT NULL,
  transaction_code INTEGER NOT NULL,
  narration_hash   BLOB    NOT NULL,
  previous_hash    BLOB    NOT NULL,
  entry_hash       BLOB    NOT NULL UNIQUE
) STRICT;

CREATE TRIGGER customer_entry_only_add BEFORE INSERT ON customer_entry
WHEN NEW.position IS NOT (SELECT coalesce(max(position), 0) + 1 FROM customer_entry)
  OR EXISTS (SELECT 1 FROM customer_entry WHERE entry_hash = NEW.entry_hash)
BEGIN SELECT RAISE(ABORT, 'a new line must come after the last one'); END;
CREATE TRIGGER customer_entry_no_change BEFORE UPDATE ON customer_entry
BEGIN SELECT RAISE(ABORT, 'lines are never changed'); END;
CREATE TRIGGER customer_entry_no_delete BEFORE DELETE ON customer_entry
BEGIN SELECT RAISE(ABORT, 'lines are never deleted'); END;

-- Layer 3: products
CREATE TABLE fee_day (                        -- one fee per account and day
  account_no     TEXT    NOT NULL,
  day            INTEGER NOT NULL,
  amount         INTEGER NOT NULL CHECK (amount >= 0),
  transaction_no BLOB    NOT NULL UNIQUE,
  PRIMARY KEY (account_no, day)
) STRICT;

CREATE TABLE loan (
  loan_id     INTEGER PRIMARY KEY,
  lender_no   TEXT    NOT NULL,
  borrower_no TEXT    NOT NULL,
  amount      INTEGER NOT NULL CHECK (amount > 0),
  yearly_rate INTEGER NOT NULL CHECK (yearly_rate >= 0), -- millionths
  start_ms    INTEGER NOT NULL,
  end_ms      INTEGER NOT NULL,
  paid_out_tx BLOB,
  CHECK (lender_no <> borrower_no AND end_ms > start_ms)
) STRICT;

CREATE TABLE invoice (
  invoice_hash   BLOB    PRIMARY KEY,
  seller_no      TEXT    NOT NULL,
  buyer_no       TEXT    NOT NULL,
  date_ms        INTEGER NOT NULL,
  cost_kind      TEXT    NOT NULL,
  content        BLOB    NOT NULL,            -- encrypted for both sides
  transaction_no BLOB    UNIQUE               -- filled when it is paid
) STRICT;

-- Layer 4: connections
CREATE TABLE open_server (
  server_id   BLOB    PRIMARY KEY,
  customer_id BLOB    NOT NULL,
  public_key  BLOB    NOT NULL UNIQUE,
  joined_ms   INTEGER NOT NULL,
  left_ms     INTEGER
) STRICT;

CREATE TABLE server_work (
  server_id    BLOB    NOT NULL REFERENCES open_server,
  day          INTEGER NOT NULL,
  stored_bytes INTEGER NOT NULL,
  sent_bytes   INTEGER NOT NULL,
  checks_ok    INTEGER NOT NULL,
  checks_bad   INTEGER NOT NULL,
  PRIMARY KEY (server_id, day)
) STRICT;

CREATE TABLE exchange (
  secret_hash BLOB    PRIMARY KEY,
  secret      BLOB,                           -- empty until the receiver is paid
  tx_in       BLOB    NOT NULL UNIQUE,        -- hold in the first currency
  tx_out      BLOB    UNIQUE,                 -- hold in the second currency
  charge      INTEGER NOT NULL CHECK (charge >= 0),
  until_ms    INTEGER NOT NULL
) STRICT;

-- Layer 5: apps
CREATE TABLE permission (
  account_no TEXT    NOT NULL,
  app_key    BLOB    NOT NULL,
  kind       TEXT    NOT NULL CHECK (kind IN ('look', 'prepare', 'repeat')),
  limit_each INTEGER,                         -- only for 'repeat'
  until_ms   INTEGER,
  signature  BLOB    NOT NULL,                -- by the holder of the account
  PRIMARY KEY (account_no, app_key, kind),
  CHECK (kind <> 'repeat' OR coalesce(limit_each, 0) > 0)
) STRICT;
```

These rules protect against mistakes, not against a person who owns the file. That is why the customer ledger also has a chain of hashes and marks in the core.
