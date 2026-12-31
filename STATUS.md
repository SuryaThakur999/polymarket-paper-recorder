# Recorder status

Shift `20261230T2125-52843134715`, updated 2026-12-31 00:42:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,770 events, 3,546 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,655 | 2 | 00:41:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 326 | 5 | 00:41:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,860 | 2 | 00:42:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,305 | 0 | 00:42:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,044 | 0 | 00:42:19 |
| Anthropic announces its own chip before 2028? | $100 | 13,252 | 0 | 00:42:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,301 | 0 | 00:42:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,079 | 0 | 00:42:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,948 | 16 | 00:42:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
