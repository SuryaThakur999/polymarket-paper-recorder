# Recorder status

Shift `20261211T0840-48746996012`, updated 2026-12-11 09:11:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,500 events, 560 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 72 | 0 | 09:06:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 166 | 0 | 09:10:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 59 | 0 | 09:11:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 97 | 0 | 09:10:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 664 | 0 | 09:10:54 |
| Anthropic announces its own chip before 2028? | $100 | 697 | 0 | 09:11:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 268 | 0 | 09:11:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 223 | 0 | 09:11:04 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 254 | 2 | 09:10:32 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
