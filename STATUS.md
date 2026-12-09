# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 11:46:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,624 events, 5,536 book snapshots, 30 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,079 | 0 | 11:46:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 949 | 0 | 11:45:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,198 | 2 | 11:46:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,480 | 18 | 11:45:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,144 | 0 | 11:45:52 |
| Anthropic announces its own chip before 2028? | $100 | 4,756 | 4 | 11:45:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,857 | 4 | 11:46:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,655 | 2 | 11:44:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,506 | 0 | 11:45:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
