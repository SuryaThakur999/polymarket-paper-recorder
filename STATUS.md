# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 05:55:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 89,532 events, 5,946 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,937 | 0 | 05:55:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 19,076 | 1 | 05:54:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,644 | 0 | 05:55:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,843 | 2 | 05:55:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,147 | 0 | 05:55:33 |
| Anthropic announces its own chip before 2028? | $100 | 14,627 | 2 | 05:55:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,172 | 3 | 05:55:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,056 | 0 | 05:55:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,030 | 0 | 05:55:33 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
