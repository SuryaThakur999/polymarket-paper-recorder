# Recorder status

Shift `20261222T0724-50999752895`, updated 2026-12-22 11:25:43 UTC. Paper only, public data, no keys, no orders.

This shift so far: 71,447 events, 4,444 book snapshots, 36 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,220 | 0 | 11:25:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,530 | 0 | 11:25:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,089 | 0 | 11:25:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,378 | 9 | 11:25:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,593 | 0 | 11:25:42 |
| Anthropic announces its own chip before 2028? | $100 | 10,188 | 7 | 11:25:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,771 | 0 | 11:25:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 428 | 0 | 11:23:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,250 | 20 | 11:25:25 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
