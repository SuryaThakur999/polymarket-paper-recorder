# Recorder status

Shift `20261228T1244-52297601839`, updated 2026-12-28 15:31:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,343 events, 3,018 book snapshots, 47 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,752 | 0 | 15:30:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,373 | 0 | 15:30:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,715 | 0 | 15:30:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,252 | 0 | 15:30:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 610 | 0 | 15:31:02 |
| Anthropic announces its own chip before 2028? | $100 | 15,820 | 29 | 15:31:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,833 | 16 | 15:31:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,290 | 0 | 15:30:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,698 | 2 | 15:30:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
