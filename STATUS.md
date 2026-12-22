# Recorder status

Shift `20261222T1229-51057542164`, updated 2026-12-22 17:45:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 101,255 events, 5,708 book snapshots, 43 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,108 | 0 | 17:45:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,535 | 0 | 17:45:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,233 | 0 | 17:45:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,572 | 34 | 17:45:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 11,297 | 0 | 17:45:24 |
| Anthropic announces its own chip before 2028? | $100 | 15,011 | 2 | 17:45:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 21,898 | 0 | 17:45:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,548 | 0 | 17:37:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,053 | 7 | 17:45:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
