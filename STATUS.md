# Recorder status

Shift `20261231T1226-52964299274`, updated 2026-12-31 17:42:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 87,340 events, 5,720 book snapshots, 99 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,198 | 0 | 17:42:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 27,747 | 3 | 17:42:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,674 | 5 | 17:42:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,706 | 0 | 17:42:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,752 | 0 | 17:41:51 |
| Anthropic announces its own chip before 2028? | $100 | 16,710 | 0 | 17:42:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,085 | 85 | 17:42:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,674 | 0 | 17:42:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,794 | 6 | 17:42:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
