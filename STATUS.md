# Recorder status

Shift `20261210T2240-48664785924`, updated 2026-12-11 03:41:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,186 events, 5,430 book snapshots, 16 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,053 | 2 | 03:41:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,188 | 0 | 03:40:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,645 | 0 | 03:41:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,769 | 1 | 03:41:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,267 | 0 | 03:40:37 |
| Anthropic announces its own chip before 2028? | $100 | 3,109 | 0 | 03:41:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,314 | 5 | 03:41:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,121 | 4 | 03:41:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,720 | 4 | 03:41:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
