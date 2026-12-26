# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 02:01:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,994 events, 2,180 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,317 | 0 | 02:01:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 178 | 2 | 01:56:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,501 | 0 | 02:01:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 689 | 0 | 02:00:39 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,468 | 0 | 02:01:15 |
| Anthropic announces its own chip before 2028? | $100 | 10,518 | 0 | 02:01:18 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,751 | 0 | 02:01:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,460 | 0 | 02:01:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,113 | 4 | 02:01:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
