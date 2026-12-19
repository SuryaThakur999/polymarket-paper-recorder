# Recorder status

Shift `20261218T2123-50391251267`, updated 2026-12-19 02:09:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 71,223 events, 5,172 book snapshots, 48 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,502 | 16 | 02:09:46 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,669 | 0 | 02:09:47 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,304 | 0 | 02:09:47 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,279 | 16 | 02:09:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,276 | 0 | 02:09:06 |
| Anthropic announces its own chip before 2028? | $100 | 4,620 | 0 | 02:09:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,595 | 3 | 02:09:50 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,170 | 0 | 02:08:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,808 | 13 | 02:09:50 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
