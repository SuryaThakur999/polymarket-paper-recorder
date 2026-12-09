# Recorder status

Shift `20261209T1055-48286104637`, updated 2026-12-09 15:41:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,609 events, 5,216 book snapshots, 62 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 943 | 0 | 15:41:33 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,026 | 0 | 15:41:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,589 | 0 | 15:41:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,464 | 18 | 15:41:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,178 | 0 | 15:41:14 |
| Anthropic announces its own chip before 2028? | $100 | 4,651 | 0 | 15:41:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,407 | 34 | 15:41:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,161 | 2 | 15:39:04 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,190 | 8 | 15:41:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
