# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 00:16:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 2,034 events, 288 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4 | 0 | 00:10:24 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 15 | 0 | 00:11:17 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 351 | 0 | 00:15:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 80 | 0 | 00:15:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 238 | 0 | 00:15:56 |
| Anthropic announces its own chip before 2028? | $100 | 708 | 0 | 00:15:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 199 | 0 | 00:16:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 129 | 0 | 00:15:56 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 310 | 4 | 00:16:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
