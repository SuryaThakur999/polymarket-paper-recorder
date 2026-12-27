# Recorder status

Shift `20261227T0512-52061217179`, updated 2026-12-27 09:59:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 70,376 events, 5,192 book snapshots, 33 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,916 | 0 | 09:58:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,085 | 0 | 09:58:55 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,758 | 0 | 09:58:53 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,378 | 4 | 09:58:42 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 538 | 0 | 09:57:38 |
| Anthropic announces its own chip before 2028? | $100 | 13,436 | 0 | 09:59:01 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,989 | 27 | 09:59:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,515 | 0 | 09:59:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,761 | 2 | 09:59:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
