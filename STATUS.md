# Recorder status

Shift `20261228T1244-52297593826`, updated 2026-12-28 17:01:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 66,706 events, 4,658 book snapshots, 49 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,641 | 0 | 17:00:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,620 | 0 | 17:01:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,214 | 0 | 17:01:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,086 | 0 | 17:00:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,204 | 0 | 17:01:14 |
| Anthropic announces its own chip before 2028? | $100 | 25,343 | 31 | 17:00:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,087 | 16 | 17:01:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,549 | 0 | 17:00:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,962 | 2 | 17:01:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
