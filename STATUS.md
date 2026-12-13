# Recorder status

Shift `20261212T2000-49019502572`, updated 2026-12-13 01:16:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 69,707 events, 5,744 book snapshots, 74 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,403 | 0 | 01:16:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,920 | 0 | 01:14:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,768 | 0 | 01:16:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,742 | 0 | 01:15:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,222 | 0 | 01:15:24 |
| Anthropic announces its own chip before 2028? | $100 | 8,086 | 0 | 01:16:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,122 | 20 | 01:16:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,980 | 16 | 01:15:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,464 | 38 | 01:16:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
