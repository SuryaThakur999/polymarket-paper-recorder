# Recorder status

Shift `20261222T0724-50999743247`, updated 2026-12-22 11:25:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 71,512 events, 4,354 book snapshots, 36 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,225 | 0 | 11:25:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,562 | 0 | 11:25:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,084 | 0 | 11:25:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,386 | 9 | 11:25:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,592 | 0 | 11:25:46 |
| Anthropic announces its own chip before 2028? | $100 | 10,193 | 7 | 11:25:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,798 | 0 | 11:25:26 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 424 | 0 | 11:23:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,248 | 20 | 11:25:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
