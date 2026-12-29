# Recorder status

Shift `20261229T1327-52530541586`, updated 2026-12-29 18:59:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 70,970 events, 6,010 book snapshots, 24 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,795 | 12 | 18:58:03 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 735 | 0 | 18:58:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,560 | 9 | 18:59:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,601 | 0 | 18:58:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,461 | 0 | 18:58:53 |
| Anthropic announces its own chip before 2028? | $100 | 21,028 | 0 | 18:58:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,458 | 0 | 18:59:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 908 | 2 | 18:58:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,424 | 1 | 18:59:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
