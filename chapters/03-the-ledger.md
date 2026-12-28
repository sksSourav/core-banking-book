# 3. The Ledger

## The idea

A **ledger** is a book of payments. This one can only grow. We add lines, but we never change or delete one. The word for this is **immutable**.

The core knows accounts, balances and payments. It knows nothing else, not even names. Less code means fewer mistakes.

Each line holds a **hash** of the line before it. A hash is a short code, like a fingerprint. If the data changes, the hash changes too. So if someone edits an old line, every later hash is wrong.

![Every line holds the hash of the line before. Change one, and all later hashes are wrong.](../figures/hash.png)

## The benefits

- **Nobody can quietly change your past.** Not a thief, not the operator, not a state.
- **You can check it yourself.** Your balance is the sum of your lines.
- **One book for all.** Two companies don't have to compare two books.

> **Old systems get this wrong**
>
> In many old systems, a person with enough access can change a balance or a record. Then someone must always check that nobody did it.

## How it is built

### The account

An account holds only what the core needs: its number, its public key, its home zone, its balance, money on hold, fees kept aside, its status, and its last line in the ledger.

The number has 16 digits, for example 4821 7730 1956 2088. The first 14 are random. The last 2 are check digits. They catch any single wrong digit, and any two neighbours in the wrong order.

### One line in the ledger

Every line has the same size: 256 bytes. This makes it fast to read and write. Appendix B gives the exact places.

![One ledger line, byte by byte. Each square is one byte, 16 to a row and 256 in total.](../figures/bytes.png)

### Six rules that never break

1. Lines are only added. They are never changed or deleted.
2. Every payment is one debit (money out) and one equal credit (money in).
3. No account goes below zero, except the one account that creates new money.
4. The same transaction number is never used twice.
5. A balance is always the sum of its lines.
6. A line that is not a payment has amount zero and never changes a balance.

Every line also has a code that says what it is. The list of codes is public (appendix C).

### Fixing a mistake

We don't erase a mistake. We make a new payment in the other direction, and it points to the first one. Both stay visible forever. A correction has no fee.

Only two can order this: the person who received the money, or a court. The operator, who runs the system, can never take money back alone. This has a cost. If you pay the wrong person, you get the money back only if they agree or a court says so.
