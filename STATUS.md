# Recorder status

Shift `20261223T0603-51261877972`, updated 2026-12-23 10:49:28 UTC. Paper only, public data, no keys, no orders.

This shift so far: 62,808 events, 5,248 book snapshots, 16 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,285 | 0 | 10:48:40 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 15,426 | 0 | 10:49:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,910 | 0 | 10:49:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,331 | 8 | 10:49:05 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,071 | 0 | 10:49:27 |
| Anthropic announces its own chip before 2028? | $100 | 6,334 | 0 | 10:49:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,244 | 8 | 10:49:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,720 | 0 | 10:49:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,487 | 0 | 10:49:19 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
