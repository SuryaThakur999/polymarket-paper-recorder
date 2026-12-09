# Recorder status

Shift `20261209T1055-48286104637`, updated 2026-12-09 15:26:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,065 events, 4,930 book snapshots, 51 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 897 | 0 | 15:26:26 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 972 | 0 | 15:26:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,377 | 0 | 15:26:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,061 | 9 | 15:25:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,005 | 0 | 15:26:18 |
| Anthropic announces its own chip before 2028? | $100 | 4,290 | 0 | 15:26:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,016 | 32 | 15:26:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,111 | 2 | 15:26:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,336 | 8 | 15:26:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
