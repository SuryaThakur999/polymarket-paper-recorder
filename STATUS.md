# Recorder status

Shift `20261227T0512-52061211831`, updated 2026-12-27 10:45:05 UTC. Paper only, public data, no keys, no orders.

This shift so far: 78,037 events, 5,984 book snapshots, 33 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,706 | 0 | 10:44:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,254 | 0 | 10:44:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,023 | 0 | 10:43:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,444 | 4 | 10:44:13 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 663 | 0 | 10:44:55 |
| Anthropic announces its own chip before 2028? | $100 | 15,512 | 0 | 10:45:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,191 | 27 | 10:44:54 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,362 | 0 | 10:44:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,882 | 2 | 10:45:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
