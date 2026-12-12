# Recorder status

Shift `20261212T2000-49019502572`, updated 2026-12-12 23:45:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 55,641 events, 4,100 book snapshots, 50 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,163 | 0 | 23:45:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,071 | 0 | 23:42:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,271 | 0 | 23:45:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,360 | 0 | 23:45:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,800 | 0 | 23:45:31 |
| Anthropic announces its own chip before 2028? | $100 | 5,366 | 0 | 23:45:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,385 | 16 | 23:45:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,320 | 2 | 23:45:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,905 | 32 | 23:45:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
