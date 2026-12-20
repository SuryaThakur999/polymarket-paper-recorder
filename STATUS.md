# Recorder status

Shift `20261220T1017-50612398032`, updated 2026-12-20 14:49:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 83,945 events, 4,886 book snapshots, 11 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 15,393 | 5 | 14:49:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,760 | 0 | 14:49:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,229 | 0 | 14:49:04 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,320 | 0 | 14:49:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,254 | 2 | 14:49:03 |
| Anthropic announces its own chip before 2028? | $100 | 7,186 | 0 | 14:49:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,649 | 0 | 14:49:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,805 | 0 | 14:48:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,349 | 4 | 14:49:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
