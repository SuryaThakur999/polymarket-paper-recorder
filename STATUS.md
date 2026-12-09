# Recorder status

Shift `20261209T1055-48286093603`, updated 2026-12-09 16:11:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,484 events, 5,734 book snapshots, 83 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,121 | 0 | 16:10:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,112 | 0 | 16:10:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,884 | 0 | 16:11:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,607 | 39 | 16:11:22 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,062 | 0 | 16:11:26 |
| Anthropic announces its own chip before 2028? | $100 | 5,099 | 0 | 16:10:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,810 | 34 | 16:09:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,310 | 2 | 16:10:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,479 | 8 | 16:11:33 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
