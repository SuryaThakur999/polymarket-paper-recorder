# Recorder status

Shift `20261211T0840-48746996012`, updated 2026-12-11 09:41:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 5,434 events, 1,138 book snapshots, 4 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 110 | 0 | 09:36:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 213 | 0 | 09:40:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 129 | 0 | 09:40:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 413 | 0 | 09:41:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,061 | 0 | 09:40:57 |
| Anthropic announces its own chip before 2028? | $100 | 1,071 | 0 | 09:40:52 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 565 | 0 | 09:40:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 688 | 0 | 09:40:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,184 | 4 | 09:41:10 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
