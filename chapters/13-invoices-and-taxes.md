# 13. Invoices and Taxes

## The idea

An invoice travels with the payment. So a business can see its profit before tax at the end of each quarter. Its taxes are calculated and taken by the system, just like fees.

![From invoice to tax. Everyone can calculate it again with the public tables.](../figures/invoice.png)

## The benefits

- **Type it once.** The invoice, the payment and the tax use the same numbers.
- **Know your profit now,** not months later.
- **No tax surprise.** The money for the tax is taken in small, clear steps.
- **Less for the tax office to see.** It gets totals and proof, not every invoice.

> **Old systems get this wrong**
>
> Invoice, payment and tax live in three separate systems. A business types the same numbers again and again, and learns its profit months later.

## How it is built

- **Invoice:** seller, buyer, items, tax rate, date and kind of cost. Only the two sides can read it. It is kept in SQLite, in the products layer.
- **Payment:** holds the hash of the invoice. So the invoice is marked as paid by itself.
- **Tax tables:** public, like the fee table. Anyone can calculate the tax again.

### Example for one quarter

The tax rates are only examples.

|  | Amount |
| --- | --- |
| Sales, before tax | 100,000 |
| Purchases, before tax | −40,000 |
| Salaries | −25,000 |
| Wear of machines | −5,000 |
| More goods in stock | +3,000 |
| Profit before tax | 33,000 |
| Tax on profit, 25% | 8,250 |
| Sales tax, 20%: 20,000 received − 8,000 paid | 12,000 |

![The example quarter: from sales to profit before tax.](../figures/profit.png)

Invoices alone don't show the real profit. The business must also tell the system about worn machines, stock and unpaid bills. In countries where profit tax is per year, the quarter is only an estimate.

### Taking the tax

Separate servers calculate the tax. The system then takes it with a normal payment to the tax office. The business does not have to approve it each time.

This gives a state a lot of power. So there are limits:

- The tax office sees totals and proof. To see one invoice, it needs a court.
- The business sees the full calculation before the money moves.
- Two separate servers must get the same answer.

### Taking part

At first, only businesses. No business has to use the invoice system. A business that joins signs a permission. Without it, the core refuses the tax payment.

### When something is wrong

- **Not enough money:** the system takes only what is above the living allowance. The rest is a debt outside the ledger, because no account goes below zero.
- **A wrong amount:** the business objects. The tax office or a court orders the money back, as a new payment that points to the first one.
