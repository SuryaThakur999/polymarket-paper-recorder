# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 14:30:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,203 events, 5,508 book snapshots, 72 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 725 | 0 | 14:28:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 539 | 0 | 14:24:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,314 | 31 | 14:29:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,894 | 3 | 14:30:23 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,985 | 0 | 14:29:59 |
| Anthropic announces its own chip before 2028? | $100 | 3,391 | 0 | 14:29:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,702 | 30 | 14:29:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,783 | 0 | 14:30:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,870 | 8 | 14:30:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
