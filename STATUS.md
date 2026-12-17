# Recorder status

Shift `20261217T0125-49950456804`, updated 2026-12-17 05:56:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,082 events, 4,878 book snapshots, 48 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,652 | 0 | 05:56:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,967 | 0 | 05:56:39 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,470 | 15 | 05:55:31 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,955 | 0 | 05:56:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,863 | 0 | 05:55:44 |
| Anthropic announces its own chip before 2028? | $100 | 4,408 | 0 | 05:56:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,966 | 31 | 05:56:27 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,944 | 0 | 05:56:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,857 | 2 | 05:56:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
