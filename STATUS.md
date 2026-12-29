# Recorder status

Shift `20261229T0710-52470469054`, updated 2026-12-29 11:12:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 60,610 events, 4,394 book snapshots, 63 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,886 | 0 | 11:11:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 963 | 0 | 11:11:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,357 | 27 | 11:11:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,796 | 0 | 11:11:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 963 | 0 | 11:11:44 |
| Anthropic announces its own chip before 2028? | $100 | 19,270 | 3 | 11:11:51 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,806 | 0 | 11:11:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 833 | 0 | 11:10:22 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,736 | 33 | 11:11:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
