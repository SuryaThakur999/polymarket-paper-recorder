# Recorder status

Shift `20261221T0543-50737278785`, updated 2026-12-21 11:14:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 93,359 events, 6,010 book snapshots, 69 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,567 | 2 | 11:14:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 19,671 | 0 | 11:14:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,381 | 0 | 11:14:18 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,654 | 0 | 11:14:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,857 | 0 | 11:14:04 |
| Anthropic announces its own chip before 2028? | $100 | 6,684 | 66 | 11:14:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 19,226 | 0 | 11:13:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,933 | 0 | 11:14:14 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,386 | 1 | 11:14:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
