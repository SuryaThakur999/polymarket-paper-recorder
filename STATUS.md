# Recorder status

Shift `20261227T0512-52061217179`, updated 2026-12-27 08:43:50 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,664 events, 3,832 book snapshots, 21 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,325 | 0 | 08:43:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,343 | 0 | 08:43:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,392 | 0 | 08:43:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,018 | 0 | 08:43:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 322 | 0 | 08:43:47 |
| Anthropic announces its own chip before 2028? | $100 | 9,788 | 0 | 08:43:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,485 | 19 | 08:43:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,696 | 0 | 08:43:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,295 | 2 | 08:43:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
