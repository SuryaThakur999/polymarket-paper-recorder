# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 04:01:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 51,141 events, 4,322 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,999 | 0 | 04:01:33 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 306 | 2 | 04:00:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,793 | 0 | 04:01:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,469 | 0 | 04:01:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,769 | 0 | 04:01:37 |
| Anthropic announces its own chip before 2028? | $100 | 19,949 | 0 | 04:01:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,269 | 0 | 04:01:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,362 | 0 | 04:01:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,225 | 4 | 04:01:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
