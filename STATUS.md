# Recorder status

Shift `20261227T1229-52108583638`, updated 2026-12-27 15:30:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 58,104 events, 3,288 book snapshots, 32 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,939 | 0 | 15:30:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,578 | 0 | 15:29:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,496 | 0 | 15:30:34 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,666 | 0 | 15:29:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 441 | 0 | 15:30:31 |
| Anthropic announces its own chip before 2028? | $100 | 17,771 | 18 | 15:30:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,196 | 0 | 15:30:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,067 | 14 | 15:30:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,950 | 0 | 15:30:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
