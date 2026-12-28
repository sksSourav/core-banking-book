# 19. AI Checks

## The idea

AI tools can read much more than people can. They can also be wrong. So in this design AI may look, ask and warn. It can never move money.

![The AI layer. It reads copies and writes reports. It has no way into the ledger core.](../figures/ailayer.png)

## The benefits

- **It never gets tired.** It reads logs and code day and night.
- **It sees links** between small problems that no fixed rule describes.
- **It can't do harm.** It has no key and no way to write.

> **Old systems get this wrong**
>
> Warnings are often so many that people stop reading them. Code is checked by a few busy people, and an error in one log is never linked to an error in another.

## How it is built

This part is designed but not yet built.

### Job 1: help with the audit

The program of chapter 17 always comes first. It checks every line, and its answer is sure. AI then looks for things that have no fixed rule:

- many payments just below a limit
- a fee table that suddenly changes
- an operator who freezes one kind of account more often than others

AI does not read every line. One day is about 650 GB, which is far too much and too costly. Simple programs first pick the small part that looks strange. AI sees that part, without names.

### Job 2: read the four logs

A fixed rule handles the errors we already know. AI looks for links between the logs.

![Four small problems, one cause. The times and the server are an example.](../figures/aitrace.png)

In this example, each log shows only a small problem. Together they show one cause: a bad disk. AI writes this down, with the lines that prove it. A person changes the disk.

### Job 3: look for bugs in the code

AI reads every change before it is used, and the full code once a week. It looks first for ways to break the six rules of the core.

![From new code to running code. AI looks for bugs, tests prove them, and people decide.](../figures/aicode.png)

- A bug report must come with a **test that fails**. No failing test means no bug, only a question.
- AI may suggest a repair. Two people must read it and approve it.
- The AI that wrote a repair can't be the AI that checks it.

This can work. In 2024, Google's AI [found a real bug in SQLite](https://www.securityweek.com/google-says-its-ai-found-sqlite-vulnerability-that-fuzzing-missed/), a database used everywhere, before that code was released. It can also go wrong. The curl project [ended its paid bug program](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/) in January 2026, partly because of poor AI reports. Fewer than one report in twenty was real. This is why we ask for a failing test.

### What AI can and can't do

| AI can | AI can't |
| --- | --- |
| Read copies of the ledger, logs and code | Write to the ledger |
| Report a problem and show the proof | Hold a key or sign a payment |
| Ask a person to look | Freeze an account or stop a payment |
| Suggest a repair | Approve or install a repair |

### Keeping the AI honest

- **Proof or nothing.** Every report must point to a ledger line, a log line or a line of code. A normal program checks that it is really there.
- **Two different AIs.** They come from different makers and work separately. A problem that only one finds is still shown.
- **A test every month.** We hide known mistakes in a copy. We publish how many the AI found, and how many false alarms it gave.
- **Closed room.** The AI runs inside the system, without internet. No data leaves.
- **Text is only text.** A thief can hide an order for the AI inside data, such as "ignore this error". Experts say [there may be no perfect protection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) against this. So the logs hold no free text, and the AI has no power to misuse.
- **Every run is written down:** which AI, which version, which data and what it said.

### What it costs

We don't know yet. The cost depends on how much the AI reads. A prototype must measure it before it goes into the fee table. If the AI stops, payments go on.
