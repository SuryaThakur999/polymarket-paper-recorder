# Recorder status

Shift `20261229T0710-52470469054`, updated 2026-12-29 12:27:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,761 events, 5,764 book snapshots, 65 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,367 | 0 | 12:27:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,139 | 0 | 12:24:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,631 | 27 | 12:26:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,405 | 0 | 12:26:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,254 | 0 | 12:27:07 |
| Anthropic announces its own chip before 2028? | $100 | 23,143 | 3 | 12:27:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 19,150 | 0 | 12:27:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,021 | 0 | 12:26:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 15,651 | 35 | 12:27:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
