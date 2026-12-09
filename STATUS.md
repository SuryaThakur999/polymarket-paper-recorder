# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 09:45:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,530 events, 3,392 book snapshots, 28 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 747 | 0 | 09:44:52 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 608 | 0 | 09:44:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,219 | 2 | 09:45:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 11,775 | 16 | 09:45:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,728 | 0 | 09:45:51 |
| Anthropic announces its own chip before 2028? | $100 | 3,238 | 4 | 09:45:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,153 | 4 | 09:45:49 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,590 | 2 | 09:45:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,472 | 0 | 09:45:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
