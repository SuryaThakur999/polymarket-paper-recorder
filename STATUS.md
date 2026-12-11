# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 04:25:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,329 events, 6,278 book snapshots, 18 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,645 | 2 | 04:25:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,301 | 0 | 04:25:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,162 | 0 | 04:23:09 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,054 | 1 | 04:25:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,777 | 0 | 04:24:41 |
| Anthropic announces its own chip before 2028? | $100 | 3,951 | 0 | 04:25:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,704 | 5 | 04:25:46 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,715 | 6 | 04:25:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,020 | 4 | 04:24:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
