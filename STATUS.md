# Recorder status

Shift `20261225T1120-51776949428`, updated 2026-12-25 15:37:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 78,125 events, 4,608 book snapshots, 38 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,983 | 0 | 15:36:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 424 | 0 | 15:34:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,935 | 0 | 15:37:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,467 | 0 | 15:36:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,338 | 0 | 15:36:56 |
| Anthropic announces its own chip before 2028? | $100 | 23,416 | 0 | 15:37:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,138 | 0 | 15:37:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,180 | 0 | 15:36:44 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,244 | 38 | 15:37:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
