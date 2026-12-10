# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 14:00:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,677 events, 4,966 book snapshots, 71 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 660 | 0 | 13:58:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 449 | 0 | 13:58:39 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,049 | 30 | 13:59:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 11,946 | 3 | 13:59:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,009 | 0 | 13:59:55 |
| Anthropic announces its own chip before 2028? | $100 | 3,151 | 0 | 13:59:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,385 | 30 | 14:00:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,386 | 0 | 13:58:14 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,642 | 8 | 14:00:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
