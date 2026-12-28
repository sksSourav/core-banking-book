# B. Hash Specification

The hash of a line is SHA-256 over its first 224 bytes. In every number, the largest byte comes first (big-endian).

| Bytes | Field |
| --- | --- |
| 0–15 | Transaction number |
| 16–31 | Account number, 16 digits as text |
| 32–47 | Corresponding account, or zeros |
| 48–63 | Related transaction, or zeros |
| 64–71 | Position in the account's chain |
| 72–79 | UTC time in milliseconds |
| 80–87 | Amount |
| 88–95 | Balance after this line |
| 96–103 | Reserved fee share |
| 104–107 | Transaction code |
| 108–111 | Fee table version |
| 112 | Direction: 0 none, 1 debit, 2 credit |
| 113 | Safety level: 1 Standard, 2 Global |
| 114–115 | Format version, now 1 |
| 116–159 | Reserved, all zeros |
| 160–191 | Hash of the encrypted note |
| 192–223 | Hash of the line before, or zeros for the first line |
| 224–255 | Hash of this line |

## Checking an account

1. Start at the first line, or at a signed checkpoint.
2. Calculate the hash of bytes 0–223 and compare it with bytes 224–255.
3. Check that the next line holds this hash, and that its position is one higher.
4. Check that each balance is the balance before, plus the credit or minus the debit.

## Fingerprint of a shard

- **Leaf:** SHA-256 of a zero byte, the account number, its last position and its last hash. Leaves are sorted by account number.
- **Node:** SHA-256 of a byte with value 1, the left hash and the right hash. A node without a partner moves up unchanged.
- **Signed checkpoint:** shard number, UTC time, last batch hash, the top hash and the hash of the previous checkpoint, signed by the operator and by at least five of the seven witnesses.

## Test example

Use this payment of 25 units to test your own program. To keep it simple, both lines have position 1 and zeros as the hash before.

| Field | Value |
| --- | --- |
| Transaction number | 0193f5e0c4007a11b2c3d4e5f6071829 |
| Payer | 4821773019562088 |
| Payee | 7305916482031749 |
| UTC time | 1798329600000 (2026-12-27 00:00:00) |
| Amount | 25000000 |
| Balance after: payer, payee | 75000000, 25000000 |
| Reserved fee share, each side | 50 |
| Transaction code, fee table version | 1000, 1 |
| Safety level, format version | 1, 1 |
| Narration hash | SHA-256 of the text "example narration ciphertext" |
| Hash of the debit line | 6bb3591c218eea93f98bd3b27e9bd60e9a34e071ba08b4cce525f7c3e0e3d1a4 |
| Hash of the credit line | 54dc730000ecaf8a19167f48d80395313810c8096d4971e708bd0e462779d917 |
