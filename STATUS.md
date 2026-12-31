# Recorder status

Shift `20261230T1907-52819802098`, updated 2026-12-31 00:23:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 55,233 events, 5,722 book snapshots, 43 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,825 | 2 | 00:23:33 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 302 | 5 | 00:22:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,925 | 2 | 00:23:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,078 | 0 | 00:23:17 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,030 | 0 | 00:23:26 |
| Anthropic announces its own chip before 2028? | $100 | 19,219 | 0 | 00:23:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,171 | 0 | 00:23:20 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,524 | 0 | 00:23:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,159 | 34 | 00:23:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
