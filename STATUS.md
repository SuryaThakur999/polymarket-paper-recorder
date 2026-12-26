# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 02:31:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,790 events, 2,720 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,657 | 0 | 02:31:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 204 | 2 | 02:31:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,757 | 0 | 02:31:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 995 | 0 | 02:31:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,059 | 0 | 02:31:18 |
| Anthropic announces its own chip before 2028? | $100 | 13,320 | 0 | 02:31:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,609 | 0 | 02:31:11 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,536 | 0 | 02:25:28 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,653 | 4 | 02:31:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
