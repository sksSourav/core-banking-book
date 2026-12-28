# 11. Fees at Cost

## The idea

The fee is what the payment really costs. There is no profit in it. In a large system, one payment costs about 34 millionths of a euro in our model.

![Near payments pay 4 more, so far ones never cost more than the maximum. All values are millionths.](../figures/fee.png)

## The benefits

- **Almost free.** 1,000 payments cost about 3 cents in the large model.
- **No surprise.** You see the fee before you pay, and there is a public maximum.
- **Fair.** The payer and the receiver each pay half. A large amount costs no more than a small one.
- **Open.** Anyone can calculate the fee again.

> **Old systems get this wrong**
>
> With many old fees, you can't see what you pay for. The price is set by the company, not by the real cost.

## How it is built

### The parts of the fee

| Part | What it pays for | How we calculate it |
| --- | --- | --- |
| Distance and time | The network, and the memory used while the payment waits | The distance between the two home zones |
| Computer work | Wear of machines, storage and network | Number of steps × number of copies |
| Energy | Electricity for servers, cooling and network | Standard kWh × price of electricity |
| Staff | The people who run the ledger | Yearly staff cost ÷ expected payments, shown separately |

- **Fixed prices, not live ones.** A slow server must not make your payment more expensive. The prices are in a public table.
- **No cost is counted twice.** Electricity is only under energy.
- **No profit.** Extra money first fills a reserve. After that, it makes the next price table cheaper.

### Smaller than a cent

A payment may use about 10 joules of energy. This is an example, and a prototype must measure it. At €0.25 per kWh, that costs about €0.0000007. If we rounded it up to one cent, you would pay more than 10,000 times too much.

So the system counts in **millionths** of a currency unit. The fee is always an even number, so it can be split into two equal halves.

### The maximum fee

No payment costs more than a public maximum, even if the two accounts are far apart. Far payments can cost more than that. All other payments share the extra cost. Here is an example with a maximum of 100 millionths:

|  | Near payments | Far payments |
| --- | --- | --- |
| Number of payments | 1,000 | 10 |
| Real cost of each | 10 | 500 |
| Fee for each | 14 | 100 |
| Total cost | 10,000 | 5,000 |
| Total fees | 14,000 | 1,000 |

Costs and fees are both 15,000. Near users pay 4 millionths more. Far users pay one fifth of their real cost.

- **The maximum must be higher than the average cost.** If not, the fees can't pay the costs.
- **Someone could misuse cheap far payments.** So each customer has a limit on payments per second.
- **The shared part is public.** Every price table shows it.

### Changing the maximum

The currency owner can lower the maximum at any time. To raise it, the owner must wait 90 days and write two lines in the ledger:

1. **The announcement:** the new maximum, the reason and the start date.
2. **The start:** written on that date or later. It points back to the announcement.

Four rules stop tricks:

- If the owner asks for more, or for an earlier date, the 90 days start again.
- Only one raise can wait at a time.
- Lowering the maximum cancels a waiting raise.
- A payment that is already accepted keeps its fee.

A reserve covers at least 90 days of extra costs, for example when electricity gets more expensive. Raising normal fees below the maximum needs 30 days' notice.

### Fees are taken once a day

Separate fee servers calculate the fees on the next day. Each account then gets one fee line per day. This keeps the core fast.

![Fees one day later. The core only keeps money aside. Two separate servers calculate the exact fee.](../figures/t1.png)

- **During the day,** the core keeps the highest possible fee aside for each payment. So there is always enough money for the fee.
- **At midnight UTC,** the day is closed. Two separate fee servers calculate every fee. They must get the same answer.
- **Then** one payment takes the total, and the core gives back the rest. The core refuses a total that is too high.
- **Never twice.** Each account can be charged only once for each date.
- **No rush at midnight.** The fees are taken over a few hours. For 100 million accounts in four hours, that is about 7,000 per second.
- **If the fee servers stop,** payments go on. The fees come later.
- **If you move or close your account,** the fees you owe are paid first.
- **Very small payments** must be at least as large as the receiver's half of the fee.

### Where the last cost is

These prices are guesses, to be replaced with real ones: €10,000 a year for a server with energy, €50 a year for one TB, and €100,000 a year for one employee. Storage is for ten years of history, in three smaller copies. You can put in your own numbers in appendix D.

| Cost per year | Small: 100 payments per second | Large: 10,000 payments per second |
| --- | --- | --- |
| Servers | €70,000 (7) | €140,000 (14) |
| Storage | €2,000 | €235,000 |
| Network | €50,000 | €200,000 |
| Staff | €3,000,000 (30) | €10,000,000 (100) |
| Total | €3,122,000 | €10,575,000 |
| Payments per year | 3.15 billion | 315 billion |
| Cost per payment | €0.00099 | €0.000034 |

![The cost of running the ledger for one year, at 10,000 payments per second.](../figures/cost.png)

- **Size matters most.** With 100 times more payments, each one is about 30 times cheaper.
- **AI is not in this table.** Its cost must be measured first (chapter 19).
- **Helping customers is not in it either.** At €1 a year each, 200 million customers would cost about twenty times more than the ledger. The currency owner pays for a free basic service. Extras have an open price.
