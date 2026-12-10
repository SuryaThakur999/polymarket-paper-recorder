# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 11:59:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,078 events, 2,808 book snapshots, 53 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 358 | 0 | 11:59:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 255 | 0 | 11:59:00 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,558 | 30 | 11:59:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,288 | 3 | 11:59:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,209 | 0 | 11:59:53 |
| Anthropic announces its own chip before 2028? | $100 | 1,877 | 0 | 11:59:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,228 | 12 | 11:59:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 10,919 | 0 | 11:51:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,386 | 8 | 11:59:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
