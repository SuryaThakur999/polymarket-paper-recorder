# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 00:06:03 UTC. Paper only, public data, no keys, no orders.

This shift so far: 5,993 events, 558 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,169 | 0 | 00:06:03 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 577 | 0 | 00:05:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,184 | 1 | 00:05:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 257 | 0 | 00:05:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 247 | 1 | 00:05:26 |
| Anthropic announces its own chip before 2028? | $100 | 525 | 6 | 00:06:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 898 | 0 | 00:06:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 499 | 0 | 00:05:56 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 637 | 0 | 00:05:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
