# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 12:11:24 UTC. Paper only, public data, no keys, no orders.

This shift so far: 73,127 events, 6,240 book snapshots, 23 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,055 | 0 | 12:11:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,161 | 0 | 12:10:02 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 26,413 | 16 | 12:11:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,772 | 0 | 12:11:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,891 | 0 | 12:11:02 |
| Anthropic announces its own chip before 2028? | $100 | 16,046 | 0 | 12:11:19 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,822 | 0 | 12:11:16 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,446 | 0 | 12:11:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,521 | 7 | 12:11:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
