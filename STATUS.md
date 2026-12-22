# Recorder status

Shift `20261222T0724-50999752895`, updated 2026-12-22 13:10:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 106,557 events, 6,338 book snapshots, 101 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,191 | 0 | 13:09:12 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 18,447 | 0 | 13:09:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,257 | 0 | 13:09:50 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,864 | 74 | 13:09:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 10,652 | 0 | 13:09:51 |
| Anthropic announces its own chip before 2028? | $100 | 14,823 | 7 | 13:09:52 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 20,341 | 0 | 13:09:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,225 | 0 | 13:09:50 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,757 | 20 | 13:09:34 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
