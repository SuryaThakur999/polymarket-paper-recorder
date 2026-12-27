# Recorder status

Shift `20261227T0512-52061217179`, updated 2026-12-27 10:14:07 UTC. Paper only, public data, no keys, no orders.

This shift so far: 72,848 events, 5,462 book snapshots, 33 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,160 | 0 | 10:13:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,137 | 0 | 10:13:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,137 | 0 | 10:13:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,420 | 4 | 10:13:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 547 | 0 | 10:13:25 |
| Anthropic announces its own chip before 2028? | $100 | 14,078 | 0 | 10:14:06 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,351 | 27 | 10:13:54 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,804 | 0 | 10:13:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,214 | 2 | 10:13:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
