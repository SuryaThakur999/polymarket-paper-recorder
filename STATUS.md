# Recorder status

Shift `20261223T0205-51224540124`, updated 2026-12-23 07:36:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 78,117 events, 5,946 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,392 | 0 | 07:34:59 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 18,089 | 5 | 07:36:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,757 | 0 | 07:36:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,922 | 5 | 07:36:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,180 | 0 | 07:36:43 |
| Anthropic announces its own chip before 2028? | $100 | 13,531 | 2 | 07:36:42 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,923 | 0 | 07:36:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,028 | 0 | 07:36:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,295 | 0 | 07:36:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
