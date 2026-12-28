# Recorder status

Shift `20261227T2307-52185669567`, updated 2026-12-28 00:08:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,159 events, 1,100 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 446 | 0 | 00:08:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 234 | 0 | 00:08:45 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,554 | 0 | 00:08:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 490 | 0 | 00:08:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 444 | 0 | 00:08:44 |
| Anthropic announces its own chip before 2028? | $100 | 1,771 | 3 | 00:08:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,773 | 1 | 00:08:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 241 | 1 | 00:07:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,206 | 0 | 00:08:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
