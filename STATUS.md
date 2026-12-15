# Recorder status

Shift `20261215T1420-49561559937`, updated 2026-12-15 19:22:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 41,161 events, 5,446 book snapshots, 48 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 9,928 | 0 | 19:21:55 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 7,405 | 0 | 19:21:54 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,907 | 0 | 19:21:59 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,211 | 0 | 19:21:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,350 | 0 | 19:21:33 |
| Anthropic announces its own chip before 2028? | $100 | 4,291 | 2 | 19:21:59 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,347 | 32 | 19:21:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,859 | 0 | 19:21:51 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,863 | 14 | 19:21:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
