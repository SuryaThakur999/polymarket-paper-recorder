# Recorder status

Shift `20261231T0320-52892971652`, updated 2026-12-31 09:05:55 UTC. Paper only, public data, no keys, no orders.

This shift so far: 64,899 events, 6,218 book snapshots, 39 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,695 | 0 | 09:05:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,567 | 0 | 09:02:49 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,509 | 0 | 09:05:46 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,709 | 0 | 09:05:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,153 | 0 | 09:05:41 |
| Anthropic announces its own chip before 2028? | $100 | 16,968 | 0 | 09:05:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,732 | 0 | 09:05:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,627 | 0 | 09:05:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 9,939 | 39 | 09:05:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
