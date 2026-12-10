# Recorder status

Shift `20261210T1735-48606084869`, updated 2026-12-10 22:36:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 32,935 events, 5,418 book snapshots, 27 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 812 | 0 | 22:32:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 650 | 8 | 22:36:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,822 | 8 | 22:36:58 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,900 | 2 | 22:35:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 8,438 | 0 | 22:36:32 |
| Anthropic announces its own chip before 2028? | $100 | 3,457 | 0 | 22:36:54 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,787 | 5 | 22:36:54 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,313 | 4 | 22:35:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,756 | 0 | 22:36:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
