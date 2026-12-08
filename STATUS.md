# Recorder status

Shift `20261208T1036-48041447979`, updated 2026-12-08 13:52:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 16,679 events, 3,566 book snapshots, 28 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 540 | 4 | 13:51:49 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 352 | 0 | 13:48:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,793 | 0 | 13:51:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,058 | 12 | 13:52:09 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,800 | 0 | 13:52:06 |
| Anthropic announces its own chip before 2028? | $100 | 2,547 | 0 | 13:52:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,674 | 4 | 13:52:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,002 | 4 | 13:48:08 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,913 | 4 | 13:51:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
