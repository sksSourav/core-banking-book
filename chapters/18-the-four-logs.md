# 18. The Four Logs

## The idea

A **log** is a diary that a computer writes. It tells us what happened and when. This system has exactly four logs, and they are the same on every server.

![Four logs on every server. One payment can be followed through all of them.](../figures/logs.png)

## The benefits

- **One look is enough.** All logs have the same form and the same clock.
- **Follow one payment** from the app down to the disk.
- **No private data.** A log can be read without seeing who paid whom.

> **Old systems get this wrong**
>
> Many old systems have dozens of logs, each with its own form and its own clock. When something breaks, people search by hand. Private data often ends up in the logs too.

## How it is built

| Log | What it writes down | Example of an error |
| --- | --- | --- |
| 1. Kernel | The machine: disk, memory, network card | The disk is slow or failing |
| 2. Operating system (OS) | Programs starting and stopping, logins, the clock, updates | A program stopped and started again |
| 3. Database | Payments saved, copies, hash checks | A copy is behind, or a hash is wrong |
| 4. Application and interface | Requests from apps, answers, refusals, speed | Many requests are refused |

### Every line looks the same

| Field | Meaning |
| --- | --- |
| Time | UTC, in milliseconds |
| Log | Which of the four |
| Server | Which server wrote it |
| Level | Info, warning, error or critical |
| Code | What happened, from the public list in appendix E, for example D2001 |
| Transaction number | If the line is about a payment |
| Data | Numbers and fixed words only |
| Two hashes | Of the line before, and of this line |

### Three rules for logs

- **No private data.** A log never holds names, balances, keys or notes. It also never holds text typed by a user.
- **No hidden changes.** Each log has its own chain of hashes. A fingerprint goes to other servers every minute, so a thief can't quietly remove their traces.
- **Not forever.** Logs are not the ledger. We propose to keep them for 90 days, and errors for two years.
