# Recorder status

Shift `20261221T1048-50783888684`, updated 2026-12-21 15:05:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 140,556 events, 4,624 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,909 | 0 | 15:04:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,353 | 0 | 15:04:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,863 | 0 | 15:04:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,009 | 0 | 15:04:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,152 | 0 | 15:05:04 |
| Anthropic announces its own chip before 2028? | $100 | 76,481 | 4 | 15:04:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,906 | 0 | 15:05:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 714 | 0 | 15:04:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 15,169 | 38 | 15:05:04 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
