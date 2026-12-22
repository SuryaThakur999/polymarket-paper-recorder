# Recorder status

Shift `20261222T1243-51060351443`, updated 2026-12-22 14:29:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,100 events, 1,916 book snapshots, 33 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,546 | 0 | 14:27:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,304 | 0 | 14:28:56 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,877 | 0 | 14:28:56 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,898 | 26 | 14:28:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,185 | 0 | 14:28:46 |
| Anthropic announces its own chip before 2028? | $100 | 5,193 | 2 | 14:28:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,865 | 0 | 14:28:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,582 | 0 | 14:28:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,650 | 5 | 14:28:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
