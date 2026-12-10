# Recorder status

Shift `20261210T0851-48508623101`, updated 2026-12-10 12:52:16 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,085 events, 4,398 book snapshots, 60 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 580 | 0 | 12:51:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 387 | 0 | 12:51:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,493 | 30 | 12:50:15 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,100 | 4 | 12:52:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,209 | 0 | 12:51:45 |
| Anthropic announces its own chip before 2028? | $100 | 2,850 | 0 | 12:52:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,424 | 18 | 12:52:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 11,738 | 0 | 12:51:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,304 | 8 | 12:51:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
