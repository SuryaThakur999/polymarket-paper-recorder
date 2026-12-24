# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 05:10:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 77,081 events, 5,154 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,378 | 0 | 05:10:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,132 | 1 | 05:09:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,922 | 0 | 05:09:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,632 | 2 | 05:10:02 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,357 | 0 | 05:10:27 |
| Anthropic announces its own chip before 2028? | $100 | 13,263 | 2 | 05:10:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,616 | 3 | 05:10:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 686 | 0 | 05:09:49 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,095 | 0 | 05:10:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
