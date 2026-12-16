# Recorder status

Shift `20261216T0045-49686391000`, updated 2026-12-16 01:30:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 6,175 events, 840 book snapshots, 23 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,979 | 0 | 01:30:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 609 | 0 | 01:29:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,220 | 0 | 01:30:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 245 | 0 | 01:30:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 785 | 0 | 01:30:45 |
| Anthropic announces its own chip before 2028? | $100 | 592 | 2 | 01:30:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 245 | 21 | 01:30:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 222 | 0 | 01:30:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 278 | 0 | 01:30:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
