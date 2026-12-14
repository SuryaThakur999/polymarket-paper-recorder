# Recorder status

Shift `20261213T2126-49166023585`, updated 2026-12-14 00:12:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 16,201 events, 2,982 book snapshots, 19 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,240 | 0 | 00:12:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,990 | 8 | 00:11:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,528 | 0 | 00:11:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 122 | 0 | 00:11:52 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,674 | 0 | 00:11:45 |
| Anthropic announces its own chip before 2028? | $100 | 1,454 | 4 | 00:12:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,247 | 0 | 00:12:01 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,387 | 0 | 00:08:10 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,559 | 7 | 00:11:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
