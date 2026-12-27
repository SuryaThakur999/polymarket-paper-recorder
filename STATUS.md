# Recorder status

Shift `20261227T0512-52061211831`, updated 2026-12-27 09:44:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 67,168 events, 4,904 book snapshots, 33 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,656 | 0 | 09:44:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,003 | 0 | 09:44:53 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,682 | 0 | 09:44:44 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,281 | 4 | 09:44:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 515 | 0 | 09:38:14 |
| Anthropic announces its own chip before 2028? | $100 | 12,764 | 0 | 09:44:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,688 | 27 | 09:44:45 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,351 | 0 | 09:44:42 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,228 | 2 | 09:44:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
