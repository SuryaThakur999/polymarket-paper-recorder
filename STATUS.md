# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 10:26:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,698 events, 4,378 book snapshots, 7 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,082 | 0 | 10:26:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,445 | 0 | 10:21:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,729 | 0 | 10:26:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,506 | 0 | 10:26:54 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,059 | 0 | 10:26:55 |
| Anthropic announces its own chip before 2028? | $100 | 10,912 | 0 | 10:26:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,674 | 0 | 10:26:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,132 | 0 | 10:26:43 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,159 | 7 | 10:26:51 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
