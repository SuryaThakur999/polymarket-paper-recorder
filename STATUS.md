# Recorder status

Shift `20261211T0840-48746996012`, updated 2026-12-11 10:26:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,836 events, 2,002 book snapshots, 16 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 150 | 0 | 10:23:14 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 447 | 6 | 10:25:29 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 263 | 0 | 10:26:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,974 | 4 | 10:26:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,586 | 0 | 10:25:53 |
| Anthropic announces its own chip before 2028? | $100 | 1,544 | 0 | 10:25:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,044 | 0 | 10:26:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,359 | 2 | 10:26:12 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,469 | 4 | 10:26:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
