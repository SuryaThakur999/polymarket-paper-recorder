# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 01:36:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,133 events, 2,182 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,013 | 0 | 01:36:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,033 | 0 | 01:35:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,584 | 1 | 01:36:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 618 | 0 | 01:35:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,441 | 1 | 01:35:22 |
| Anthropic announces its own chip before 2028? | $100 | 3,151 | 10 | 01:36:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,654 | 0 | 01:36:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,878 | 0 | 01:36:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,761 | 0 | 01:36:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
