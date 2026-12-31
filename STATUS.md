# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 09:56:51 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,863 events, 3,838 book snapshots, 7 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,825 | 0 | 09:56:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,428 | 0 | 09:55:08 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,991 | 0 | 09:56:48 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,097 | 0 | 09:56:51 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,776 | 0 | 09:56:51 |
| Anthropic announces its own chip before 2028? | $100 | 9,678 | 0 | 09:56:43 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,314 | 0 | 09:56:51 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 941 | 0 | 09:56:47 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,815 | 7 | 09:56:49 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
