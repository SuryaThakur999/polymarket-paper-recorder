# Recorder status

Shift `20261231T1226-52964305908`, updated 2026-12-31 18:11:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 99,811 events, 6,248 book snapshots, 108 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,455 | 0 | 18:11:02 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 35,985 | 3 | 18:11:40 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,749 | 5 | 18:11:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,862 | 0 | 18:11:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,925 | 0 | 18:11:36 |
| Anthropic announces its own chip before 2028? | $100 | 17,597 | 0 | 18:11:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,170 | 94 | 18:11:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,846 | 0 | 18:11:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,222 | 6 | 18:11:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
