# Recorder status

Shift `20261229T1327-52530541586`, updated 2026-12-29 18:44:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 67,889 events, 5,740 book snapshots, 24 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 8,703 | 12 | 18:43:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 691 | 0 | 18:41:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,910 | 9 | 18:43:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,555 | 0 | 18:43:46 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,342 | 0 | 18:43:59 |
| Anthropic announces its own chip before 2028? | $100 | 20,274 | 0 | 18:43:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,698 | 0 | 18:44:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 862 | 2 | 18:43:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,854 | 1 | 18:43:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
