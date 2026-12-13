# Recorder status

Shift `20261212T2000-49019502572`, updated 2026-12-13 00:46:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 65,673 events, 5,200 book snapshots, 70 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,665 | 0 | 00:46:04 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,709 | 0 | 00:46:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,948 | 0 | 00:45:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,646 | 0 | 00:34:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,714 | 0 | 00:46:01 |
| Anthropic announces its own chip before 2028? | $100 | 7,005 | 0 | 00:45:05 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,833 | 20 | 00:46:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,910 | 16 | 00:44:49 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,243 | 34 | 00:45:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
