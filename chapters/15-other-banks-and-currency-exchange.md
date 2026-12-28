# 15. Other Banks and Currency Exchange

## The idea

Each currency has its own machines. So one payment can't be in two currencies. An **exchange operator** has an account in both and connects them. Old banks and cards also connect here, in the fourth layer.

![Two currencies, one secret. The numbers show the order.](../figures/exchange.png)

## The benefits

- **Seconds, not days.** Both sides are paid in one go.
- **You can't lose your money on the way.** The receiver gets paid, or your money comes back.
- **You see the price.** You can compare the offers of several operators.

> **Old systems get this wrong**
>
> Money sent abroad often passes through a chain of banks. The cost is hidden in the exchange rate, and it can take days.

## How it is built

### An exchange, step by step

Anna pays in euros. Ravi gets rupees. The times are examples.

1. **Price.** The operator shows the rate, its charge and both fees.
2. **Lock.** Ravi's system makes a secret code. It shares only the hash of the secret.
3. **Hold the euros.** Anna's euros are kept aside for 60 seconds. Only the secret can open this hold.
4. **Hold the rupees.** The operator keeps rupees aside for Ravi, with the same lock, for 30 seconds.
5. **Ravi is paid.** His system uses the secret to take the rupees. Now the secret is known.
6. **The operator is paid.** It uses the same secret to take the euros.

Each side is still one normal payment. Both ledgers hold the same hash, so an auditor can match them.

### When something goes wrong

| Problem | What happens |
| --- | --- |
| The operator never holds the rupees | Anna's money is free again |
| Ravi's system does not answer | Both holds end, nobody loses |
| The operator stops after step 5 | Ravi has his rupees. The operator loses the euros if it is too late |
| One of the systems stops | Its clock stops too, so the times must leave room for this |

The last two risks belong to the operator, never to Anna or Ravi. This is why the operator may ask a charge.

### Keeping the operator honest

- Anyone who follows the public rules can be an operator.
- The charge is shown as an amount. It is never hidden in the rate.
- There is no maximum charge. A low maximum could leave small currencies with no operator. So rare currencies may stay expensive.

### Cards and other banks

A bank or card company has a normal account in this system. When Anna pays someone at an old bank, her money goes to that bank's account here, and the bank pays its customer. Cards and other banks still charge their own fees. This system can show those fees, but it can't remove them. A payment between two accounts inside the system avoids them completely.
