# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 11:16:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,428 events, 4,996 book snapshots, 30 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 971 | 0 | 11:13:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 857 | 0 | 11:16:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,945 | 2 | 11:16:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,388 | 18 | 11:15:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,830 | 0 | 11:16:01 |
| Anthropic announces its own chip before 2028? | $100 | 4,321 | 4 | 11:15:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,543 | 4 | 11:16:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,290 | 2 | 11:15:34 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,283 | 0 | 11:15:46 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
