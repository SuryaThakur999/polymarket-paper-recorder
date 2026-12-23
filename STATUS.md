# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 17:00:48 UTC. Paper only, public data, no keys, no orders.

This shift so far: 86,192 events, 6,304 book snapshots, 51 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,442 | 0 | 17:00:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 15,205 | 0 | 17:00:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,823 | 0 | 17:00:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,906 | 4 | 17:00:33 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,748 | 0 | 17:00:37 |
| Anthropic announces its own chip before 2028? | $100 | 9,376 | 26 | 17:00:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 22,798 | 15 | 17:00:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,714 | 0 | 17:00:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,180 | 6 | 17:00:37 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
