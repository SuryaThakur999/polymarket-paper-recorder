# Recorder status

Shift `20261228T1244-52297601839`, updated 2026-12-28 17:01:25 UTC. Paper only, public data, no keys, no orders.

This shift so far: 66,756 events, 4,622 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,639 | 0 | 17:00:36 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,628 | 0 | 17:01:25 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,233 | 0 | 17:01:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,079 | 0 | 17:00:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,201 | 0 | 17:01:21 |
| Anthropic announces its own chip before 2028? | $100 | 25,376 | 31 | 17:01:25 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,090 | 16 | 17:01:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,550 | 0 | 17:01:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,960 | 2 | 17:01:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
