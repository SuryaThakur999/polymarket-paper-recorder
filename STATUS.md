# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 08:19:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,891 events, 2,520 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,346 | 0 | 08:18:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,381 | 0 | 08:18:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,319 | 0 | 08:18:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,890 | 2 | 08:18:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,618 | 0 | 08:18:52 |
| Anthropic announces its own chip before 2028? | $100 | 3,774 | 0 | 08:18:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,806 | 0 | 08:18:36 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,121 | 0 | 08:16:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,636 | 0 | 08:18:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
