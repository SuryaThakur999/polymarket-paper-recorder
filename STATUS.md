# Recorder status

Shift `20261228T0639-52241159282`, updated 2026-12-28 11:56:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 85,476 events, 5,742 book snapshots, 37 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,063 | 0 | 11:55:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,932 | 0 | 11:56:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 17,060 | 0 | 11:56:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,186 | 0 | 11:55:50 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,631 | 0 | 11:56:17 |
| Anthropic announces its own chip before 2028? | $100 | 32,447 | 5 | 11:56:21 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,494 | 29 | 11:56:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,278 | 0 | 11:55:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 14,385 | 3 | 11:56:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
