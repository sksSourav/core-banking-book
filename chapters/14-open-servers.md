# 14. Open Servers

## The idea

Anyone can connect a server, do real work for the network, and earn a part of the fee. It all runs by itself. These **open servers** only see encrypted data. **Core servers**, which are approved, decide the payments.

![Two kinds of server. Approved servers decide. Anyone's server can do paid work on encrypted data.](../figures/open.png)

## The benefits

- **The money goes to many people,** not only to a few large companies.
- **Old history is safer,** because it is kept in many places.
- **No trust needed.** An open server can't read the data and can't change a payment.

> **Old systems get this wrong**
>
> Only a few large companies can run the machines, and only they earn from them.

## How it is built

|  | Core servers | Open servers |
| --- | --- | --- |
| Who | Approved by the currency owner | Anyone |
| Work | Decide payments and keep the seven live copies | Keep old history, pass on data, check fingerprints |
| What they see | Lines without names | Only encrypted data |
| If one disappears | Another copy takes over | Its work moves to others |

### Joining the network

1. Install the software. The server makes its own key and links to your account.
2. The network tests its speed, storage and connection.
3. It gets small jobs first, and larger jobs when it proves reliable.
4. It earns every day, in one normal payment.
5. It can leave at any time. Old history is cut into pieces. For example, any 10 of 16 pieces can rebuild it.

### Only real work is paid

- **Storage:** the network asks for random pieces at random times. Every server's copy is encrypted in its own way, so one disk can't count twice.
- **Passing on data:** both sides sign for what arrived. Only data for real payments counts.
- **Being online:** other servers check at random times.
- **Fake crowds:** each server belongs to a customer ID, and each customer has a limit.

The list of servers and their work is kept in SQLite, in the connections layer.

### What you can earn

You will not get rich. In the model of chapter 11, storage and network cost about €435,000 a year. If 1,000 open servers share it, each gets about €435 a year, before paying for its own electricity.
