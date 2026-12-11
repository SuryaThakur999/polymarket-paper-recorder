# Recorder status

Shift `20261210T2240-48664785924`, updated 2026-12-11 02:11:19 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,173 events, 3,824 book snapshots, 12 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 412 | 0 | 02:11:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,876 | 0 | 02:00:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,902 | 0 | 02:11:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,237 | 1 | 02:11:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,719 | 0 | 02:11:13 |
| Anthropic announces its own chip before 2028? | $100 | 2,026 | 0 | 02:10:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,798 | 5 | 02:11:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,041 | 2 | 01:58:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,162 | 4 | 02:10:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
