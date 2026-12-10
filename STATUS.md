# Recorder status

Shift `20261210T2240-48664785924`, updated 2026-12-10 23:55:59 UTC. Paper only, public data, no keys, no orders.

This shift so far: 9,103 events, 1,412 book snapshots, 12 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 139 | 0 | 23:54:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,397 | 0 | 23:44:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 738 | 0 | 23:55:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 931 | 1 | 23:44:48 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 958 | 0 | 23:55:07 |
| Anthropic announces its own chip before 2028? | $100 | 773 | 0 | 23:55:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,165 | 5 | 23:55:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,029 | 2 | 23:55:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 973 | 4 | 23:55:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
