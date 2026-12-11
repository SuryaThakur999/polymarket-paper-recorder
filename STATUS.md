# Recorder status

Shift `20261211T1401-48797847304`, updated 2026-12-11 18:02:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 29,157 events, 4,352 book snapshots, 32 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,719 | 0 | 18:00:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,029 | 0 | 18:01:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,617 | 6 | 18:02:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,308 | 0 | 18:02:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,395 | 0 | 18:02:01 |
| Anthropic announces its own chip before 2028? | $100 | 3,347 | 0 | 18:01:39 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,934 | 6 | 18:01:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,236 | 2 | 18:00:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,572 | 18 | 18:01:59 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
