# Recorder status

Shift `20261229T1327-52530541586`, updated 2026-12-29 14:28:06 UTC. Paper only, public data, no keys, no orders.

This shift so far: 14,466 events, 1,134 book snapshots, 2 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,191 | 0 | 14:28:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 148 | 0 | 14:27:44 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 752 | 1 | 14:27:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 621 | 0 | 14:27:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 233 | 0 | 14:28:01 |
| Anthropic announces its own chip before 2028? | $100 | 4,555 | 0 | 14:28:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,475 | 0 | 14:27:58 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 99 | 0 | 14:27:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,392 | 1 | 14:27:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
