# Recorder status

Shift `20261209T1055-48286104637`, updated 2026-12-09 13:56:17 UTC. Paper only, public data, no keys, no orders.

This shift so far: 15,825 events, 3,312 book snapshots, 37 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 612 | 0 | 13:55:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 626 | 0 | 13:55:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,582 | 0 | 13:56:13 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,043 | 9 | 13:56:04 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,267 | 0 | 13:56:01 |
| Anthropic announces its own chip before 2028? | $100 | 2,740 | 0 | 13:56:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,947 | 26 | 13:56:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,312 | 2 | 13:56:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,696 | 0 | 13:55:52 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
