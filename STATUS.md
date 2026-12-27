# Recorder status

Shift `20261227T0512-52061217179`, updated 2026-12-27 10:58:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 81,533 events, 6,242 book snapshots, 40 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 13,181 | 0 | 10:58:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,317 | 0 | 10:57:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,653 | 0 | 10:58:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,532 | 4 | 10:57:56 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 752 | 0 | 10:57:35 |
| Anthropic announces its own chip before 2028? | $100 | 16,175 | 0 | 10:58:07 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,228 | 34 | 10:58:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,555 | 0 | 10:57:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 13,140 | 2 | 10:58:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
