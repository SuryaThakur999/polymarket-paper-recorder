# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 15:14:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 54,250 events, 6,312 book snapshots, 85 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 794 | 0 | 15:13:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 586 | 0 | 15:12:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,980 | 32 | 15:14:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 13,783 | 3 | 15:14:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,724 | 0 | 15:14:26 |
| Anthropic announces its own chip before 2028? | $100 | 3,775 | 0 | 15:14:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,208 | 34 | 15:14:25 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 12,890 | 8 | 15:14:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,510 | 8 | 15:14:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
