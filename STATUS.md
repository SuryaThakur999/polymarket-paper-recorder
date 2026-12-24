# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 01:09:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,615 events, 834 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 845 | 0 | 01:09:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,196 | 1 | 01:09:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,113 | 0 | 01:09:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 355 | 1 | 01:09:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 764 | 0 | 01:09:39 |
| Anthropic announces its own chip before 2028? | $100 | 1,914 | 2 | 01:09:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,633 | 2 | 01:09:43 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 128 | 0 | 01:08:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 667 | 0 | 01:09:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
