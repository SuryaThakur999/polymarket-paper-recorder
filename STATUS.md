# Recorder status

Shift `20261229T0710-52470469054`, updated 2026-12-29 12:56:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 81,667 events, 6,286 book snapshots, 65 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,723 | 0 | 12:56:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,203 | 0 | 12:53:29 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,793 | 27 | 12:56:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,668 | 0 | 12:56:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,357 | 0 | 12:56:00 |
| Anthropic announces its own chip before 2028? | $100 | 25,175 | 3 | 12:56:15 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 20,689 | 0 | 12:56:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,031 | 0 | 12:51:01 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 17,028 | 35 | 12:56:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
