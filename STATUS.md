# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 12:22:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,815 events, 3,858 book snapshots, 59 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 512 | 0 | 12:21:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 342 | 0 | 12:21:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,223 | 30 | 12:20:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,825 | 4 | 12:22:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,547 | 0 | 12:22:07 |
| Anthropic announces its own chip before 2028? | $100 | 2,552 | 0 | 12:21:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,010 | 17 | 12:22:08 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,702 | 0 | 12:16:57 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,102 | 8 | 12:21:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
