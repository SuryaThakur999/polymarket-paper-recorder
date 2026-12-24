# Recorder status

Shift `20261224T1744-51637061987`, updated 2026-12-24 18:45:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,582 events, 1,098 book snapshots, 1 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,846 | 0 | 18:45:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,309 | 1 | 18:44:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,542 | 0 | 18:45:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 423 | 0 | 18:45:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 798 | 0 | 18:45:09 |
| Anthropic announces its own chip before 2028? | $100 | 1,261 | 0 | 18:44:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,137 | 0 | 18:45:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,712 | 0 | 18:44:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 554 | 0 | 18:45:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
