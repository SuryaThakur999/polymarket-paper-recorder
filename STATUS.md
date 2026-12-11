# Recorder status

Shift `20261211T0840-48746996012`, updated 2026-12-11 13:56:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,148 events, 5,774 book snapshots, 32 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,500 | 0 | 13:56:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,290 | 14 | 13:56:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,030 | 6 | 13:56:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,113 | 4 | 13:56:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,040 | 0 | 13:56:15 |
| Anthropic announces its own chip before 2028? | $100 | 5,057 | 0 | 13:55:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,521 | 0 | 13:56:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,762 | 2 | 13:56:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,835 | 6 | 13:56:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
