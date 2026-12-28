# 10. Moving an Account

## The idea

Your account number is yours forever. It does not contain a bank, a branch or a place. When you move, the account moves with you.

![Moving an account. The number and the chain stay the same; only the place changes.](../figures/move.png)

## The benefits

- **One number for life.** Nobody who pays you has to change anything.
- **Freedom to leave.** You can change your app or bank in a minute.
- **Lower fees.** If you live far away, you can move your account near you.
- **Proof that travels.** You can show your history anywhere.

> **Old systems get this wrong**
>
> The account number often belongs to the bank. If you leave the bank, you get a new number, and everyone who pays you must change it.

## How it is built

### Moving to another place, same currency

The zone map says where your account lives. A move has five steps:

1. The old zone writes "move started". New payments wait.
2. Payments that are already running finish.
3. The new zone gets your balance and your last hash, and checks them.
4. The zone map changes to the new zone. From now on, the old zone can't write.
5. The new zone writes "move finished", and your chain goes on.

The new zone sets the distance for your next fees. You can't move too often, so nobody can jump around to avoid fees.

### Changing to another company

An app or a bank is only a door to your account. It never holds your money or your number. If you change company, you give the new one permission and take it away from the old one. Nothing else moves.

### Moving to another country

Each currency is its own system, so the account can't cross the border. But three things can:

- **You:** your key can open an account there, if the owner of that system agrees.
- **Your proof:** a signed statement of your balance and history that anyone can check.
- **Your money's value:** you change it through an exchange operator (chapter 15).

A signed statement is proof, not money. If a country refuses to pay you, you only hold the proof.
