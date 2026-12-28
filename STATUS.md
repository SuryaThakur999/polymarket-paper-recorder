# Recorder status

Shift `20261228T1244-52297593826`, updated 2026-12-28 18:30:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 83,553 events, 6,264 book snapshots, 56 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,704 | 0 | 18:30:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,280 | 7 | 18:29:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,699 | 0 | 18:30:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,703 | 0 | 18:30:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,644 | 0 | 18:30:11 |
| Anthropic announces its own chip before 2028? | $100 | 29,095 | 31 | 18:30:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,428 | 16 | 18:30:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,962 | 0 | 18:30:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,038 | 2 | 18:29:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
