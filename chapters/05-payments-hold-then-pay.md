# 5. Payments: Hold, Then Pay

## The idea

Every payment has a short step and a long step. The short step keeps the money aside. The long step moves it. Your next payment only waits for the short step.

![The payment flow. Your next payment waits only for step 1.](../figures/flow.png)

## The benefits

- **"Paid" means paid.** When you see it, the payment is final.
- **No waiting in line.** A slow payment to a far place does not block your next one.
- **Never lost, never twice.** If something breaks, the money is free again or the payment is finished.
- **One way for everything.** Salary, loan, interest and refund all arrive as one normal credit line.

> **Old systems get this wrong**
>
> In many old systems, you see "paid" but the receiver waits hours or days for the money. Two books show two different truths.

## How it is built

### The four steps

1. **Hold.** The payer's side checks that there is enough money for the amount and the highest fee. It keeps this money aside. Your next payment can start now.
2. **Check.** The receiver's side checks that the other account is open. The account can't close or move until the payment ends.
3. **Decide.** The payer's side saves the payment on enough copies. Now it is final, and you see "paid".
4. **Finish.** Your account gets the debit. The other account gets the credit. The receiver can spend the money.

If both accounts live on the same servers, all four steps happen at once.

### Where we write the hold

Your ledger only shows money that really moved. So a hold is not in it. But the core's own log shows every hold, and nothing is hidden. An order is valid for at most 10 minutes. A hold that someone asks for, for example a hotel, can last up to 24 hours.

![The life of a payment. After "final" there is no way back.](../figures/states.png)

### When something goes wrong

| Problem | What happens |
| --- | --- |
| Not enough money | The payment stops at step 1 |
| The other account is closed or does not exist | The money is free again, no fee |
| No answer in time | The money is free again, no fee |
| "Too late" and "decide" come together | The payer's side takes them in order, so only one wins |
| Your account is frozen before step 3 | The hold ends |
| Something breaks after step 3 | The system tries again until it is done |
| The same order comes twice | The second one gets the first receipt |

### Order, and money on its way

- **A near payment can finish before a far one,** even if it started later. The ledger shows the order in which payments finished.
- **Money can be on its way for a short time.** It has left one account and has not reached the other. A check of all money must count this too.

### Receiving money

Receiving money is always one credit line. The reason does not matter.

- **A payment to you:** you can spend it as soon as it is finished.
- **A loan:** a normal payment from the lender to you.
- **Paying back:** a normal payment to the lender.
- **Interest:** calculated outside the core, then paid as a normal payment.

![One loan, three normal payments. The contract is in the products layer.](../figures/credit.png)
