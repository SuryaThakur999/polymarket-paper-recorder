# Recorder status

Shift `20261230T1906-52819810650`, updated 2026-12-30 22:38:11 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,450 events, 3,810 book snapshots, 38 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,881 | 2 | 22:37:45 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 28 | 0 | 22:00:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,082 | 2 | 22:38:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,915 | 0 | 22:37:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,921 | 0 | 22:37:58 |
| Anthropic announces its own chip before 2028? | $100 | 11,732 | 0 | 22:38:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,062 | 0 | 22:38:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 849 | 0 | 22:38:03 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,980 | 34 | 22:38:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
