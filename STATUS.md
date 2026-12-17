# Recorder status

Shift `20261217T0059-49946377667`, updated 2026-12-17 06:30:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 56,677 events, 5,980 book snapshots, 71 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,425 | 0 | 06:30:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,850 | 0 | 06:30:21 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,250 | 15 | 06:30:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,805 | 0 | 06:30:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,014 | 0 | 06:30:11 |
| Anthropic announces its own chip before 2028? | $100 | 5,279 | 0 | 06:30:09 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,326 | 54 | 06:30:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,601 | 0 | 06:30:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,127 | 2 | 06:30:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
