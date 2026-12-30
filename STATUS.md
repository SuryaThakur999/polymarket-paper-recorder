# Recorder status

Shift `20261230T1907-52819802098`, updated 2026-12-30 22:53:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 39,666 events, 4,080 book snapshots, 38 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,939 | 2 | 22:52:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 32 | 0 | 22:42:36 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,378 | 2 | 22:53:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,103 | 0 | 22:53:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,054 | 0 | 22:53:07 |
| Anthropic announces its own chip before 2028? | $100 | 12,643 | 0 | 22:53:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,220 | 0 | 22:52:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 902 | 0 | 22:53:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,395 | 34 | 22:53:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
