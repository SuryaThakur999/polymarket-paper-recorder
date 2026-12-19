# Recorder status

Shift `20261219T1027-50476229926`, updated 2026-12-19 15:59:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,307 events, 5,976 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,495 | 2 | 15:58:39 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,417 | 2 | 15:58:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,554 | 16 | 15:58:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,757 | 2 | 15:58:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,612 | 0 | 15:58:49 |
| Anthropic announces its own chip before 2028? | $100 | 7,852 | 0 | 15:58:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,190 | 6 | 15:58:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,856 | 4 | 15:57:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,574 | 8 | 15:58:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
