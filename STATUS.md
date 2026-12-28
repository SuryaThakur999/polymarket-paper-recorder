# Recorder status

Shift `20261228T0639-52241159282`, updated 2026-12-28 12:11:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 90,567 events, 6,016 book snapshots, 41 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,357 | 0 | 12:11:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,991 | 0 | 12:10:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 19,049 | 0 | 12:11:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,361 | 0 | 12:11:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,661 | 0 | 12:10:38 |
| Anthropic announces its own chip before 2028? | $100 | 33,934 | 6 | 12:11:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,999 | 29 | 12:11:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,471 | 0 | 12:11:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,753 | 6 | 12:11:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
