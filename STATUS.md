# Recorder status

Shift `20261219T0515-50447771108`, updated 2026-12-19 10:46:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 99,707 events, 6,044 book snapshots, 13 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 14,454 | 0 | 10:46:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,546 | 2 | 10:46:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 28,449 | 0 | 10:46:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,313 | 3 | 10:46:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,461 | 0 | 10:45:45 |
| Anthropic announces its own chip before 2028? | $100 | 7,886 | 0 | 10:46:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,510 | 6 | 10:46:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,160 | 2 | 10:46:04 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,928 | 0 | 10:46:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
