# 8. Customers and Accounts

## The idea

The core never learns who owns an account. The second layer, the **customer ledger**, holds that link. So nobody who looks at payments sees names, and nobody who looks at names sees payments.

![Two ledgers, one mark. The core shows that something changed, but not for whom.](../figures/link.png)

## The benefits

- **Privacy from the start.** Names and money are in two separate places.
- **Everyone can have an account:** a person, a bakery, a couple, a child, an animal or a river.
- **A person can be forgotten,** without breaking the ledger.

> **Old systems get this wrong**
>
> In many old systems, names and payments sit close together and are copied to many places. This makes it hard to protect a person, and hard to forget them.

## How it is built

The first version of this layer is built and tested. It is a separate program beside the core. The last part of this chapter lists what is still missing.

### The customer ledger

The customer ledger is also a book that can only grow. It uses SQLite, in its own file (appendix A). Each line holds the time, a code, the account number, the customer ID and the hash of the line before.

Each change also leaves a mark in the core. The mark says that something changed, but not who the customer is. It holds a hash mixed with a secret random number, so nobody can guess the customer. Auditors can still prove that the two ledgers agree.

The mark is an entry with the amount zero. This layer signs it with its own key, and that key can do nothing else.

### Three files

| File | What it holds |
| --- | --- |
| Customers | The ledger and the public keys, without names |
| People | The names, encrypted |
| Keys | One secret key for each person's data |

If the core does not answer, the order waits in the first file and is sent again. The core carries it out only once.

### Four kinds of owner

Each account belongs to exactly one customer ID.

| Kind | Example | Who may act |
| --- | --- | --- |
| Person | Anna | Anna |
| Organisation | A bakery | People it chooses |
| Group | A married couple | Any member, or all together, as they choose |
| Protected being | A child, an animal, a river | A registered guardian |

![Four kinds of owner, one rule: each account belongs to one customer ID.](../figures/owners.png)

A joint account belongs to one group. People can join or leave the group, and the account stays the same.

A guardian acts for a child, an animal or a river, but never owns the money. Every action is written down under the guardian's own ID. A court can choose a new guardian.

### Forgetting a person

- The customer ID is a random number. It says nothing about the person.
- Names, addresses and documents stay outside both ledgers, so they can be deleted.
- Notes can contain names, so they are encrypted with one key per customer.
- To forget a person, we delete the encrypted data, its secret key and the person's public key. The lines stay, but they no longer lead to the person.
- Backups of the names and backups of the keys must be kept apart. Otherwise an old backup brings the person back.

There are two limits. Banks must often keep customer data for years. And a lawyer in each country must say if deleting the key is enough.

### What is still missing

- **Signing together.** The core checks only the key of the account. So whoever has that key can pay, even if the group wants every member to agree, or a guardian has changed.
- **A new key for a lost one, freezes, and closing an account.** Chapters 7 and 9 describe the first two.
- **Copies of this layer.** It still runs on one server.
- **Protection for real use:** encrypted connections, a limit on requests, and a check that a name is real.

On our test server with four processor cores, this layer opened about 600 accounts per second.
