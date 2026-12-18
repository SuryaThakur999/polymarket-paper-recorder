# Recorder status

Shift `20261218T1040-50278086955`, updated 2026-12-18 13:56:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 52,485 events, 3,600 book snapshots, 2 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,920 | 0 | 13:55:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,397 | 0 | 13:55:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,534 | 2 | 13:56:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,031 | 0 | 13:55:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,802 | 0 | 13:55:24 |
| Anthropic announces its own chip before 2028? | $100 | 2,957 | 0 | 13:56:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,902 | 0 | 13:55:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,958 | 0 | 13:55:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,984 | 0 | 13:56:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
