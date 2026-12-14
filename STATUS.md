# Recorder status

Shift `20261214T1730-49348375978`, updated 2026-12-14 20:00:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,096 events, 2,722 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,314 | 0 | 20:00:33 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 643 | 2 | 20:00:04 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,884 | 0 | 19:59:22 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 594 | 0 | 20:00:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,066 | 0 | 19:59:43 |
| Anthropic announces its own chip before 2028? | $100 | 1,847 | 0 | 20:00:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,568 | 24 | 20:00:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,538 | 2 | 20:00:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,642 | 0 | 20:00:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
