# Recorder status

Shift `20261217T0059-49946377667`, updated 2026-12-17 06:00:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,091 events, 5,422 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,937 | 0 | 06:00:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,406 | 0 | 06:00:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,868 | 15 | 06:00:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,146 | 0 | 06:00:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,441 | 0 | 05:59:58 |
| Anthropic announces its own chip before 2028? | $100 | 4,835 | 0 | 06:00:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,523 | 33 | 06:00:18 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,186 | 0 | 06:00:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,749 | 2 | 05:59:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
