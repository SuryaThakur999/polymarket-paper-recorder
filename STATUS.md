# Recorder status

Shift `20261219T1027-50476225600`, updated 2026-12-19 16:12:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 76,906 events, 6,210 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,964 | 2 | 16:12:19 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,550 | 2 | 16:12:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 19,067 | 16 | 16:12:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,848 | 2 | 16:12:02 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,730 | 0 | 16:12:45 |
| Anthropic announces its own chip before 2028? | $100 | 8,262 | 0 | 16:12:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,500 | 6 | 16:12:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 9,057 | 4 | 16:12:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,928 | 8 | 16:12:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
