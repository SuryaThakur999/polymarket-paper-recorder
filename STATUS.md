# Recorder status

Shift `20261227T0512-52061217179`, updated 2026-12-27 10:29:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 75,508 events, 5,714 book snapshots, 33 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,398 | 0 | 10:29:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,211 | 0 | 10:28:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,645 | 0 | 10:28:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,457 | 4 | 10:28:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 582 | 0 | 10:29:05 |
| Anthropic announces its own chip before 2028? | $100 | 14,847 | 0 | 10:29:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,706 | 27 | 10:29:04 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,088 | 0 | 10:29:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,574 | 2 | 10:29:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
