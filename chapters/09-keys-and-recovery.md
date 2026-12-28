# 9. Keys and Recovery

## The idea

A key is a secret code in your phone or card. With it you sign each payment. Without it, nobody can pay from your account. If you lose it, you can get a new one, but slowly enough to stop a thief.

![A new key takes time on purpose, so a thief can be stopped.](../figures/recover.png)

## The benefits

- **Only you can pay.** Not the bank, not an app, not the operator.
- **A lost phone does not take your money away.**
- **You are never without food.** You can use your living allowance while you wait.

> **Old systems get this wrong**
>
> Often a password or a text message is enough to take over an account. And if you are locked out, you may wait a long time without any money.

## How it is built

### Getting a new key

1. You ask for a new key.
2. Your old key stops at once. Money can still come in.
3. All your contacts get a warning, and a waiting time starts, for example 48 hours.
4. If nobody says no, your new key works.

You choose how you ask: show your identity in person, or let people you trust approve it, for example three of five. Asking in person is always possible.

### The keys of the system

- Important keys are split between several people in different places.
- Keys stay inside special hardware that never shows them.
- Every key has an end date. Every new key is written in the ledger.
- New software only runs when several independent people have approved it.

### Attacks, and what stops them

| Who | What they try | What stops them |
| --- | --- | --- |
| Thief | Pays from your account | Every payment needs your key |
| Trickster | Talks you into paying them | A warning, and a delay if you want it, for a large first payment to someone new |
| Insider | Changes a balance | Nobody can edit a line, and every copy checks the hashes |
| Dishonest operator | Changes history | The witnesses hold the fingerprints |
| Hacker of an app | Sends false requests | The core needs your signature, except for daily fees and taxes you signed up for |
| Hacker of the AI | Gives it false orders | The AI has no key and can't write |
| Flooder | Sends too many requests | A limit for each customer |
| Future quantum computer | Breaks today's signatures | The kind of signature can be replaced |

The trickster is the hardest to stop. The system can prove that you signed. It can't prove that you were not tricked.

New signatures that are safe from quantum computers are much longer. With them, one payment would need about 4,100 bytes instead of 627. So the change must be planned early.
