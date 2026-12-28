# Recorder status

Shift `20261228T1244-52297593826`, updated 2026-12-28 16:01:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 48,709 events, 3,594 book snapshots, 47 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,975 | 0 | 16:00:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,487 | 0 | 16:00:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,797 | 0 | 16:01:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,541 | 0 | 16:00:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 812 | 0 | 16:00:44 |
| Anthropic announces its own chip before 2028? | $100 | 18,801 | 29 | 16:01:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,395 | 16 | 16:00:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,364 | 0 | 16:01:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,537 | 2 | 16:00:54 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
