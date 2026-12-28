# 6. Copies and Growth

## The idea

One server can break. So the same ledger lives on seven servers in several places. One server can also be too small. So when it is full, we split the accounts into groups. We call one group a **shard**.

![Seven live copies. Three copies in the country make a payment final. Global also waits for one abroad.](../figures/copies.png)

## The benefits

- **A broken server does not stop you.** Neither does a flood or a fire in one place.
- **Growth without a limit.** More people means more shards, not one giant machine.
- **You choose the safety.** Standard is fast and cheap. Global also survives if a whole country goes dark.

> **Old systems get this wrong**
>
> Many old systems grow by buying one bigger machine, with a spare one that waits. When the main one fails, people must decide by hand, and the last payments may be missing.

## How it is built

The five copies in the country are built and tested. The two copies abroad, the Global level and splitting into shards are designed but not yet built.

### Making a payment final

Five copies are in the country, in at least three places. Two are abroad. The copies abroad are encrypted, so the people who keep them can't read them.

1. One copy is the leader. It puts the payments in order and sends them to the others.
2. Each copy checks that the new group fits its last hash. If not, it asks for the missing part. Then it carries out every order again and compares the result.
3. When three of the five copies in the country have saved it, the payment is final.
4. The other copies follow right after.

### Two levels of safety

You choose the level for each payment. The receiver can see your choice.

- **Standard:** final after three copies in the country. This is the normal choice.
- **Global:** final after three copies in the country and one abroad. It is slower and costs a little more. A copy 5,000 km away adds at least 50 milliseconds, because light needs time to travel.

### When something breaks

| What breaks | What happens |
| --- | --- |
| One or two copies in the country | Payments go on |
| One whole place | Payments go on, if that place holds no more than two copies |
| The leader | The others choose a new leader and ignore the old one |
| Three or more copies in the country | Payments on that shard stop until enough copies are back |
| A copy with a wrong hash | It is taken out and built again |
| The whole country | A copy abroad takes over, after five of seven key holders agree |

Stopping is a choice. A payment that waits is annoying. Two different histories would destroy trust.

Time matters too, because each order has a time limit. So a server whose clock is more than 5 seconds wrong can't lead.

### What we measured with five copies

All five servers ran on one rented machine with four processor cores (Intel Xeon, 2.3 GHz). We added the distance with software. Servers in different cities are not tested yet.

| Test | Result |
| --- | --- |
| Five copies, no distance | About 30,000 payments per second |
| One payment, no distance | 0.5 milliseconds |
| Five copies, 20 milliseconds there and back | 21,000 to 31,000 payments per second |
| One payment, 20 milliseconds there and back | 22 milliseconds |
| The leader crashes | The next payment works after 1.2 to 1.6 seconds |

### Splitting a full shard

We plan with 50,000 payments per second for one shard. In our test, five servers shared one machine and reached about 30,000. We expect more when each server has its own machine, but we must still measure it. A payment between two shards takes about twice the work. A **zone map** says where each account lives.

![Growing by splitting. The zone map says where each account lives. Very large receivers are spread out.](../figures/shards.png)

A large shop or a tax office can receive more payments than one shard can handle. It gets one public number with several smaller accounts behind it, on different shards. For everyone else, one number is one account.

### What 1 million payments per second would need

UPI in India made [24.07 billion payments in September 2026](https://startuptalky.com/india-upi-transactions-september-2026/). That is about 9,300 per second, or one hundredth of this target.

|  | Estimate |
| --- | --- |
| Shards | 20 to 40 |
| Shards, with half of the power kept free for busy times | 40 to 80 |
| Servers, with seven copies of each shard | 280 to 560 |
| Processor cores for checking signatures | About 40 |
| New data per year, for one copy | About 20,000 TB |

### Storage costs more than speed

At 10,000 payments per second, one copy grows by about 200 TB a year. The daily fee lines bring this to about 240 TB, if 200 million accounts are active each day. At 1 million per second, seven copies would add more than 130,000 TB each year. Three steps make this smaller:

- **Don't keep what we can calculate.** Old lines can leave out their hashes and empty space. This saves about 40% of the lines.
- **Move old lines to cheap storage,** for example after 90 days.
- **Keep fewer copies of old lines.** Three may be enough.
