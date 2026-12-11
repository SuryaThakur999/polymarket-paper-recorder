# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 03:56:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,872 events, 5,756 book snapshots, 18 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,438 | 2 | 03:56:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,213 | 0 | 03:56:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,868 | 0 | 03:56:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,819 | 1 | 03:56:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,476 | 0 | 03:56:20 |
| Anthropic announces its own chip before 2028? | $100 | 3,330 | 0 | 03:56:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,417 | 5 | 03:56:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,426 | 6 | 03:56:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,885 | 4 | 03:56:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
