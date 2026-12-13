# Recorder status

Shift `20261212T2000-49019502572`, updated 2026-12-13 01:01:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 67,496 events, 5,470 book snapshots, 70 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,085 | 0 | 01:01:04 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,810 | 0 | 01:00:41 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,252 | 0 | 01:01:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,659 | 0 | 00:49:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,003 | 0 | 01:01:00 |
| Anthropic announces its own chip before 2028? | $100 | 7,507 | 0 | 01:01:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,953 | 20 | 01:00:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,944 | 16 | 01:01:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,283 | 34 | 01:00:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
