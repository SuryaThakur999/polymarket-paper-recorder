# Recorder status

Shift `20261221T0543-50737278785`, updated 2026-12-21 10:44:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,173 events, 5,470 book snapshots, 69 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,354 | 2 | 10:44:19 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 18,460 | 0 | 10:44:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,874 | 0 | 10:44:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,438 | 0 | 10:44:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,522 | 0 | 10:44:19 |
| Anthropic announces its own chip before 2028? | $100 | 6,261 | 66 | 10:43:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,360 | 0 | 10:44:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,808 | 0 | 10:43:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,096 | 1 | 10:44:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
