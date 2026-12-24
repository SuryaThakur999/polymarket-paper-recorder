# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 01:24:49 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,624 events, 1,104 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,041 | 0 | 01:24:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,289 | 1 | 01:24:43 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,664 | 0 | 01:24:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 425 | 2 | 01:24:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,051 | 0 | 01:24:49 |
| Anthropic announces its own chip before 2028? | $100 | 2,688 | 2 | 01:24:49 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,406 | 3 | 01:24:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 159 | 0 | 01:24:44 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 903 | 0 | 01:24:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
