# 20. Starting, Testing and Changing the Rules

A good design is not enough. It must start without danger, prove that it works, and stay honest when people want to change it.

> **Old systems get this wrong**
>
> Some banks replace a whole system in one weekend. If it goes wrong, customers can't pay, and there is no easy way back.

## Starting beside the old banks

Nobody is forced to move. At every step, you can go back.

1. **Shadow.** The new system copies the payments of a bank for a few months. No real money moves. Every difference is explained.
2. **Volunteers.** A small group uses it, with real money and low limits.
3. **Open to all.** Anyone can open an account. Old banks connect through the fourth layer.
4. **Moving over.** Each old account starts with one first line, signed by the old bank. The new chain can't prove what happened before that line.

![Four steps, and you can go back at each one.](../figures/start.png)

The old system stays until people have left it by choice.

## Testing before trusting

- **Proof by mathematics** that the payment steps can't lose or double money. Tools such as TLA+ do this.
- **Millions of random tests** that try to break the six rules.
- **Breaking things on purpose.** We switch off servers and networks while payments run.
- **Playing it again.** We run the full log on another system. It must give the same balances.
- **AI that hunts for bugs,** as chapter 19 explains.
- **A public reward** for anyone who finds a mistake and can show it.

![Six ways to find mistakes before real money depends on the system.](../figures/tests.png)

## Changing the rules

| Kind | Example | How it can change |
| --- | --- | --- |
| Permanent | Lines are never deleted | Never |
| Slow | Maximum fee, creating money, limits on freezing | 90 days' notice and two keys |
| Normal | New code, new software, a new AI tool | Independent check, then written in the ledger |
| Emergency | Closing a security hole | At once, then public and checked within days |

An emergency can never change a permanent or slow rule.

![The harder a rule is to change, the deeper it sits.](../figures/rules.png)

## The ten permanent rules

The six rules of the core (chapter 3) are permanent. So are these four rights:

1. Everyone can have an account.
2. Your account number is yours and moves with you.
3. Your living allowance is always free to use.
4. You can always check your own history.

An owner who wants to break one of them must start another system, openly and with another name. We can't repair a mistake in a permanent rule, so the list is short.

## Your part

You can [try Twolines in your browser](https://skssourav.github.io/Hello-apps/Hello-Core-Banking/). It is a demo, without real money.

This book is open too. If you find a mistake, or know a better way, tell us at [github.com/sksSourav/core-banking-book](https://github.com/sksSourav/core-banking-book). Every good idea makes the design stronger.
