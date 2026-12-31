# Recorder status

Shift `20261231T0320-52892971652`, updated 2026-12-31 08:06:26 UTC. Paper only, public data, no keys, no orders.

This shift so far: 55,120 events, 5,156 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,015 | 0 | 08:06:25 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,495 | 0 | 08:01:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 6,103 | 0 | 08:06:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,095 | 0 | 08:06:20 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,663 | 0 | 08:06:17 |
| Anthropic announces its own chip before 2028? | $100 | 14,388 | 0 | 08:06:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,534 | 0 | 08:06:21 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,335 | 0 | 08:06:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 8,492 | 39 | 08:06:20 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
