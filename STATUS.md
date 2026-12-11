# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 02:11:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 23,182 events, 3,860 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 412 | 0 | 02:11:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,873 | 0 | 02:00:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,904 | 0 | 02:11:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,238 | 1 | 02:11:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,723 | 0 | 02:11:13 |
| Anthropic announces its own chip before 2028? | $100 | 2,028 | 0 | 02:10:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,801 | 5 | 02:11:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,042 | 2 | 01:58:00 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,161 | 4 | 02:10:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
