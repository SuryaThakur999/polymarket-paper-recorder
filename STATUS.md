# Recorder status

Shift `20261231T0319-52892965437`, updated 2026-12-31 09:05:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 64,886 events, 6,218 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,699 | 1 | 09:05:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,583 | 0 | 09:02:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,502 | 0 | 09:05:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,710 | 0 | 09:05:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,146 | 0 | 09:05:11 |
| Anthropic announces its own chip before 2028? | $100 | 16,940 | 0 | 09:05:30 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,731 | 0 | 09:05:33 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,626 | 0 | 09:05:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,949 | 39 | 09:05:16 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
