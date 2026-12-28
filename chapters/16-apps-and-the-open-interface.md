# 16. Apps and the Open Interface

## The idea

An app is only a door to your account. Anyone can build one, because the way to talk to the system is public. We call it the **open interface**. An app can show your money and prepare a payment. Only your key can approve it.

![An app can break or be replaced. The balances behind it stay correct.](../figures/doors.png)

## The benefits

- **Choice.** Use a simple app, a shop till, a screen reader or your own program.
- **A free basic app.** The currency owner offers one, so nobody has to buy anything.
- **Safe to fail.** If an app stops or closes, your money stays where it is.
- **Easy to leave.** You take away its permission, and it is out.

> **Old systems get this wrong**
>
> In many old systems, apps and products can reach the center directly. One weak app can then put everything at risk.

## How it is built

### What an app may ask

| Request | What it needs | What comes back |
| --- | --- | --- |
| Send an order | A signature from your key | A signed receipt, or the reason for "no" |
| Read an account | Your permission | Balance, money on hold, fees kept aside |
| Read the lines | Your permission | The lines, with their hashes, so the app can check them |
| Read a checkpoint | Nothing, it is public | The signed fingerprint |

A request goes inward layer by layer. Each layer checks its own part. The core always checks the signature itself, so it does not have to trust the app.

### Three kinds of permission

1. **Look:** see the balance and the lines.
2. **Prepare:** fill in a payment that you then sign.
3. **Repeat:** pay a fixed receiver up to a limit you signed, for example the rent.

You can see all permissions in one list and end each of them at any time.

### Save first, then send

An app can crash, and a network can break. So every app and every outer layer follows one rule: **write the order in your own database first, then send it.**

![Save first, then send. The same number is sent again, and the payment happens once.](../figures/savefirst.png)

1. The app makes the order with its own transaction number and saves it in SQLite.
2. It sends the order.
3. If no answer comes, it sends the same order again, with the same number.
4. The core sees the number and gives the first receipt. The money moves only once.

After 10 minutes without an answer, the app asks the core what happened to the number. It never makes a new payment by guessing.

### Rules for good apps

- **Show the fee before the payment,** and the name of the receiver if the receiver allows it.
- **Say "paid" only when a receipt is there.** Check its signature.
- **Keep little.** An app keeps only the data that it needs, encrypted on the phone.
- **Work for everyone:** large letters, simple words, and a way to pay without a smartphone, such as a card.
