# Recorder status

Shift `20261210T0929-48515022146`, updated 2026-12-10 11:14:47 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,399 events, 1,982 book snapshots, 36 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 238 | 0 | 11:14:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 191 | 0 | 11:10:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,389 | 30 | 11:13:26 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,623 | 3 | 11:12:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,241 | 0 | 11:14:44 |
| Anthropic announces its own chip before 2028? | $100 | 1,437 | 0 | 11:14:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,184 | 0 | 11:14:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 8,095 | 0 | 11:14:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,001 | 3 | 11:14:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
