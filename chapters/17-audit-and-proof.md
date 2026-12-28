# 17. Audit and Proof

## The idea

An old audit looks at some examples and gives an opinion. Here, a program checks every line and says yes or no.

![Two auditors, one program. The same data must give the same answer.](../figures/audit.png)

## The benefits

- **Proof, not opinion.** The same data always gives the same answer.
- **Every day, not once a year.** Mistakes and fraud are found fast.
- **You can check too.** Your own history needs no auditor.

> **Old systems get this wrong**
>
> The company often chooses and pays its own auditor. The auditor looks at samples, once a year, and writes a report that you must trust.

## How it is built

### What the program proves

1. No line was changed, removed or moved.
2. Every balance is the sum of its lines.
3. Every debit has its credit, and every payment has a signed order.
4. All balances and money on its way add up to zero. Only the account that creates money is below zero.
5. Every fee matches the public price table.
6. Every freeze has its signatures and its end date.
7. The customer ledger matches its marks in the core.

At 10,000 payments per second, one day is about 1.9 billion lines. Our first software checks about 150,000 lines per second on one small server, with every signature. That would take between three and four hours. Several servers can share the work.

### What the program can't prove

- It can't say if a payment had an honest reason, or if identity papers are real.
- It can't see a payment that was never written down. So every payer gets a signed receipt. A receipt with no line in the ledger is proof that something is missing.

### Keeping auditors honest

- **The program is open.** Anyone can read it. It does not use the code of the core, so one bug can't hide in both.
- **Two auditors work separately.** If their answers differ, one of them is wrong.
- **The operator does not choose or pay them.** They are picked by lot and paid from a shared fund.
- **Every result is signed and public,** also the bad ones.

### Who can see what

| Who | What they can check |
| --- | --- |
| You | Your own full history |
| A chosen auditor | All lines, without names |
| Everyone | Fingerprints, total money, price tables, number of freezes, audit results |

The full ledger is not public. Even without names, payments can show who a person is.
