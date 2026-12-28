# 4. The Core Database

## The idea

A normal database can do everything: add, change, delete, search. That is useful, but dangerous for money. So the core has its own database, made for one job. It adds lines, very fast, and it can't do anything else.

**The ledger files are the only truth.** Everything else can be thrown away and built again from them.

![The four parts of the core database. Only the ledger and its proof are the truth.](../figures/corestore.png)

## The benefits

- **Fast.** On one processor core, our first version saves about 570,000 payments per second.
- **Safe.** There is no command to change or delete. So nobody can use it by mistake or on purpose.
- **Small.** It is about 2,000 lines of code. One person can read all of it.
- **Quick to start again.** In our test it was back after half a second.

> **Old systems get this wrong**
>
> Many old systems collect work and do it at night. Payments wait, and mistakes stay hidden until the morning.

## How it is built

### Four parts

| Part | What it holds | How it works |
| --- | --- | --- |
| Ledger | Every line, 256 bytes each | Files that only grow. At 1 GB a file is sealed and never written again. |
| Proof | The signature of every payment order | Beside the lines, so an auditor can prove that the payer agreed. |
| Accounts | One small record for each account | In memory. A signed picture of it, a **snapshot**, goes to disk every five minutes. |
| Number index | Every old transaction number | Sorted files on disk, 32 bytes for each number. |

### Only a few requests

The core answers a short list of fixed requests: send an order, read an account, read its lines, read a checkpoint, copy the ledger. There is no SQL, the language that most databases use. So there is also no way to ask for something that is not on the list.

### How it saves a payment

1. **One worker decides.** One program handles the payments one by one, in memory. Nobody waits for a lock.
2. **Work goes in groups.** Thousands of payments share one write to the disk.
3. **Every line has the same size.** Notes and names are kept elsewhere, encrypted.
4. **Readers use copies.** Statements, search and audits never slow down the worker.

![The fast path. One worker decides, groups share the cost, and copies confirm.](../figures/engine.png)

### A number is used only once, forever

Each transaction number has its time inside. It must be used within 10 minutes. After that, the core refuses it as new, so the core can forget it. The index on disk still finds it. So if an app sends an old payment again, it gets the first receipt and pays only once.

### History that can't be hidden

- **Every group** of payments holds the hash of the group before it.
- **Every account** has its own chain of hashes.
- **Every few seconds** the core makes one fingerprint of all its accounts. This is a **checkpoint**. It goes to independent **witnesses**, who keep it.

This does not make cheating impossible. It makes cheating visible.

![From many accounts to one fingerprint. A small change anywhere changes the top.](../figures/merkle.png)

### What we measured

One rented server with four processor cores (Intel Xeon, 2.3 GHz, with built-in hashing), Linux and one copy of the data.

| Test | Result |
| --- | --- |
| Ledger saved to disk, one core | About 570,000 payments per second |
| Checking signatures, one core | About 25,000 per second |
| Everything together, four cores | About 55,000 payments per second |
| Space for one payment, with its proof | 627 bytes |

The ledger is not the slow part. Checking signatures is, but many servers can share that work. The processor matters a lot: on an older server, an earlier version saved 145,000 payments per second.

Copies on other servers will make each payment slower. We have not measured that yet, and we have not measured energy.

### Why we built our own

We looked at TigerBeetle, a database made for ledgers. In [an independent test](https://softwaremill.com/tigetbeetle-vs-postgresql-performance-benchmark-harness-cloud-tests) it made about 107,000 transfers per second on three small servers. [A review by Jepsen](https://jepsen.io/analyses/tigerbeetle-0.16.11) found that recent versions keep their promise of correct data. It is a good choice. But we need the hash chains, the signed orders and the checkpoints inside the database, and we want code that one person can read.
