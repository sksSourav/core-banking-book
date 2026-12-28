# 2. New Open Design Architecture

The new design has a small center that we trust. Everything else sits in layers around it. The design, the rules and the software are open, so everyone can read them and suggest something better.

The design and its software have a name: **Twolines**, because a payment is two lines in a book. You can [try a small demo in your browser](https://skssourav.github.io/Hello-apps/Hello-Core-Banking/).

![The five layers. Requests go inward, one layer at a time. Only the core writes.](../figures/rings.png)

## Five layers

This idea comes from computer systems such as Linux. A layer may ask the next layer inside it. It can never jump over a layer, and only the core writes to the ledger.

| Layer | What it knows | Chapters |
| --- | --- | --- |
| 1. Core | Accounts, balances and payments | 3 to 7 |
| 2. Customers | Who owns which account | 8 to 10 |
| 3. Products | Fees, loans, interest, invoices, taxes | 11 to 13 |
| 4. Connections | Open servers, other banks, other currencies | 14 and 15 |
| 5. Apps | The screens and shops that people use | 16 |

Audit, logs and AI checks stand beside the layers (chapters 17 to 19). They read copies and never write.

One thing is different from Linux. Linux trusts its administrator fully. This design does not.

## Three rules between the layers

1. **Ask, never write.** An outer layer sends a request. Only the core changes the ledger.
2. **Break alone.** If an outer layer stops, the inner layers still work. An app can crash, but your balance stays correct.
3. **Replace freely.** Everything outside the core can be changed without touching the money.

## Each layer has its own database

- **The core has a database made for one job.** It is very fast, and it can't change or delete a line (chapter 4).
- **Layers 2 to 5 may use any database.** We suggest SQLite, a small and free database that is one file on the disk. Each layer has its own file, so one layer can't damage another.

## What open means

- **Open rules.** Prices, limits and codes are public tables. Anyone can calculate a fee again.
- **Open software.** Anyone may read, test, use and improve the [code](https://github.com/sksSourav/core-banking).
- **Open servers.** Anyone can connect a server and earn a part of the fee.
- **Open proof.** Anyone can check their own history. Auditors can check everything, but without names.
- **Closed names.** Open does not mean that everyone sees your payments. Privacy is part of the same right.

## What we promise, in numbers

"Almost zero" is only a promise if we can measure it. These are the targets we propose.

| What we measure | Target |
| --- | --- |
| Payments per second | 1 million, by adding more servers |
| Fee per payment | Less than one hundredth of a cent, in a large system |
| Copies saved before a payment is final | Three in the country, plus one abroad if you choose Global |
| Time to check one full day | Less than one hour, with several servers |
| Lines changed or deleted | None |

A small system can't reach the fee target. Chapter 11 shows why.

![The target at large scale: a fee below one hundredth of a cent, which is 100 millionths of a currency unit.](../figures/zero.png)

## Some fixed choices

- **One currency for each system.** Each currency has its own machines.
- **One to one.** Every payment has one payer and one receiver.
- **One clock.** All times are UTC, in milliseconds.
- **One number for each payment.** It is never used twice.

## How to read the next chapters

Each chapter from 3 to 19 has the same three parts: **the idea**, **the benefits**, and **how it is built**. If you only want to understand the system, read the first two. If you want to build it, read the third as well.
