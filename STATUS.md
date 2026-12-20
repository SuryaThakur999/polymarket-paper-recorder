# Recorder status

Shift `20261220T1017-50612398032`, updated 2026-12-20 14:34:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 79,279 events, 4,634 book snapshots, 11 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 14,245 | 5 | 14:34:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,128 | 0 | 14:34:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,596 | 0 | 14:34:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,495 | 0 | 14:34:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,051 | 2 | 14:33:46 |
| Anthropic announces its own chip before 2028? | $100 | 6,714 | 0 | 14:33:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,347 | 0 | 14:33:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,676 | 0 | 14:34:06 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,027 | 4 | 14:34:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
