# Recorder status

Shift `20261231T1754-53012253907`, updated 2026-12-31 21:56:26 UTC. Paper only, public data, no keys, no orders.

This shift so far: 53,462 events, 4,304 book snapshots, 13 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,301 | 0 | 21:55:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 17,906 | 0 | 21:56:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,670 | 0 | 21:56:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,758 | 0 | 21:56:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,642 | 0 | 21:56:10 |
| Anthropic announces its own chip before 2028? | $100 | 7,686 | 0 | 21:56:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,316 | 13 | 21:56:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,123 | 0 | 21:56:15 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,060 | 0 | 21:56:24 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
