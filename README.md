# Core Banking: Zero-Cost Credit & Debit

**A book by Sourav Sahu**

Almost zero. At scale. Immutable.

![The five layers of the system](figures/rings.png)

A payment is two lines in a book. Writing two lines costs almost nothing, so paying should cost almost nothing. This book shows a design for that, called **Twolines**, in simple English: first the idea, then the benefits, then how it is built.

**[Download the PDF](../../releases/latest/download/core-banking-book.pdf)** or read the chapters here:

[Why This Book Exists](chapters/00-why-this-book-exists.md)

**Opening**
1. [Flaws in the Current Financial System](chapters/01-flaws-in-the-current-financial-system.md)
2. [New Open Design Architecture](chapters/02-new-open-design-architecture.md)

**Layer 1: Core**

3. [The Ledger](chapters/03-the-ledger.md)
4. [The Core Database](chapters/04-the-core-database.md)
5. [Payments: Hold, Then Pay](chapters/05-payments-hold-then-pay.md)
6. [Copies and Growth](chapters/06-copies-and-growth.md)
7. [New Money, Freezes and Limits on Power](chapters/07-new-money-freezes-and-limits-on-power.md)

**Layer 2: Customers**

8. [Customers and Accounts](chapters/08-customers-and-accounts.md)
9. [Keys and Recovery](chapters/09-keys-and-recovery.md)
10. [Moving an Account](chapters/10-moving-an-account.md)

**Layer 3: Products**

11. [Fees at Cost](chapters/11-fees-at-cost.md)
12. [Loans and Interest](chapters/12-loans-and-interest.md)
13. [Invoices and Taxes](chapters/13-invoices-and-taxes.md)

**Layer 4: Connections**

14. [Open Servers](chapters/14-open-servers.md)
15. [Other Banks and Currency Exchange](chapters/15-other-banks-and-currency-exchange.md)

**Layer 5: Apps**

16. [Apps and the Open Interface](chapters/16-apps-and-the-open-interface.md)

**Checking**

17. [Audit and Proof](chapters/17-audit-and-proof.md)
18. [The Four Logs](chapters/18-the-four-logs.md)
19. [AI Checks](chapters/19-ai-checks.md)

**Closing**

20. [Starting, Testing and Changing the Rules](chapters/20-starting-testing-and-changing-the-rules.md)

**Appendices:** [A. Database Tables](appendices/a-database-tables.md) · [B. Hash Specification](appendices/b-hash-specification.md) · [C. Transaction Codes](appendices/c-transaction-codes.md) · [D. Cost Worksheet](appendices/d-cost-worksheet.md) · [E. Log Format](appendices/e-log-format.md) · [F. Words in This Book](appendices/f-words-in-this-book.md) · [Still Open, and Sources](appendices/still-open-and-sources.md)

## Help to make it better

You don't have to be an expert. See [how to help](CONTRIBUTING.md):

- **A small mistake?** Open the chapter, click the pencil, change it and send it.
- **An idea or a question?** [Open an issue](../../issues/new/choose) and choose a form.

Everyone who helped is in [THANKS.md](THANKS.md).

## The software

The software of this book is called Twolines. The code is in [core-banking](https://github.com/sksSourav/core-banking), and you can [try a small demo in your browser](https://skssourav.github.io/Hello-apps/Hello-Core-Banking/). It is for testing, not for real money.

## License

© 2026 Sourav Sahu. The book has the license [CC BY-SA 4.0](LICENSE). You may share and change it, also to sell it, if you name the author, say what you changed, and give your version the same license. The two fonts have [their own license](tools/FONT-LICENSES.txt).
