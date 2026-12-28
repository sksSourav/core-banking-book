# 12. Loans and Interest

## The idea

Here, a loan moves money that already exists. A lender can only lend money it has. So a loan never creates new money.

![Where money comes from. A loan only moves it.](../figures/money.png)

## The benefits

- **Your payment money is safe.** If a lender fails, your account does not.
- **You see the risk.** Savings with interest are clearly a loan to someone.
- **The core stays simple.** It does not know what a loan or interest is.

> **Old systems get this wrong**
>
> Your money in the bank is a loan to the bank. If the bank makes bad loans, your payments can be in danger too.

## How it is built

### Loans in the products layer

The contract is in the products layer: who lends, who borrows, how much, how long and at what interest. It is one line in a SQLite table (appendix A). The core only sees normal payments:

1. The lender pays the borrower.
2. The borrower pays back, in one or many payments.
3. The interest is one more normal payment.

Interest is calculated from the ledger when it is needed. Anyone can calculate it again. Receiving money is almost free. Borrowing is not.

### What changes for you

|  | Bank today | This system |
| --- | --- | --- |
| Money in your account | A promise from your bank | Your own line in the ledger |
| If the lender fails | You need the deposit insurance | Your payment account is safe |
| Where loans come from | Mostly new money | Savings that people chose to lend |
| Savings with interest | Often feel free of risk | Clearly a loan, with a risk you can see |

### What people say against it

In 2018, Swiss voters [said no to a similar plan, with 75.7%](https://www.swissinfo.ch/eng/politics/vote-june-10-2018_swiss-unlikely-to-buy-sovereign-money-proposal/44174184).

- **"There will be fewer loans."** Probably true, at least at first. Loans depend on what savers want to lend.
- **"One place gets too much power."** This is the most serious point. Whoever creates money controls its value. Chapter 7 shows the limits.
- **"It is a risky test."** This is fair. So the system starts beside the old banks, and people choose freely.
