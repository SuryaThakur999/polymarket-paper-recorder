# Recorder status

Shift `20261209T1055-48286104637`, updated 2026-12-09 15:11:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,212 events, 4,656 book snapshots, 49 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 876 | 0 | 15:11:24 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 907 | 0 | 15:10:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,192 | 0 | 15:11:25 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,890 | 9 | 15:11:27 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,610 | 0 | 15:11:23 |
| Anthropic announces its own chip before 2028? | $100 | 3,947 | 0 | 15:11:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,917 | 30 | 15:08:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,020 | 2 | 15:11:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,855 | 8 | 15:11:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
