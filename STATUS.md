# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 09:34:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,617 events, 3,852 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,403 | 0 | 09:34:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,735 | 0 | 09:34:12 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,355 | 0 | 09:34:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,243 | 2 | 09:34:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,843 | 0 | 09:33:49 |
| Anthropic announces its own chip before 2028? | $100 | 4,932 | 0 | 09:34:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,763 | 0 | 09:34:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,486 | 0 | 09:29:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,857 | 0 | 09:34:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
