# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 09:00:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,476 events, 2,540 book snapshots, 22 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 609 | 0 | 08:58:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 443 | 0 | 08:58:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 794 | 2 | 09:00:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 11,429 | 14 | 08:59:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,829 | 0 | 09:00:43 |
| Anthropic announces its own chip before 2028? | $100 | 2,014 | 0 | 09:00:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,409 | 4 | 09:00:47 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,933 | 2 | 09:00:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,016 | 0 | 09:00:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
