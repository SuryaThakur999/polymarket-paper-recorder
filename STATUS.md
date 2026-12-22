# Recorder status

Shift `20261222T0724-50999752895`, updated 2026-12-22 12:10:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,433 events, 5,248 book snapshots, 54 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,474 | 0 | 12:09:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 14,239 | 0 | 12:10:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,986 | 0 | 12:10:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,003 | 27 | 12:10:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 9,275 | 0 | 12:10:52 |
| Anthropic announces its own chip before 2028? | $100 | 12,139 | 7 | 12:10:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,456 | 0 | 12:10:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 899 | 0 | 12:10:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,962 | 20 | 12:10:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
