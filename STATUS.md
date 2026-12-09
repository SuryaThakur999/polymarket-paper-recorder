# Recorder status

Shift `20261209T1055-48286104637`, updated 2026-12-09 15:56:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 31,213 events, 5,490 book snapshots, 72 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,059 | 0 | 15:56:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,066 | 0 | 15:56:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,747 | 0 | 15:56:05 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,843 | 28 | 15:56:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,417 | 0 | 15:56:21 |
| Anthropic announces its own chip before 2028? | $100 | 4,874 | 0 | 15:56:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,616 | 34 | 15:55:45 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,225 | 2 | 15:56:27 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,366 | 8 | 15:56:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
