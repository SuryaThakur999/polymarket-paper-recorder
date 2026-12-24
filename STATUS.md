# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 01:54:54 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,211 events, 1,644 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,020 | 0 | 01:54:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 11,402 | 1 | 01:54:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,106 | 0 | 01:54:45 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 539 | 2 | 01:54:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,642 | 0 | 01:54:44 |
| Anthropic announces its own chip before 2028? | $100 | 4,218 | 2 | 01:54:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,272 | 3 | 01:54:53 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 188 | 0 | 01:51:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,824 | 0 | 01:54:53 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
