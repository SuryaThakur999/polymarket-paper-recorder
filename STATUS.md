# Recorder status

Shift `20261221T0543-50737278785`, updated 2026-12-21 09:44:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 73,080 events, 4,354 book snapshots, 69 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,931 | 2 | 09:44:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,189 | 0 | 09:44:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,517 | 0 | 09:44:07 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,856 | 0 | 09:44:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,116 | 0 | 09:44:08 |
| Anthropic announces its own chip before 2028? | $100 | 5,496 | 66 | 09:43:46 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,501 | 0 | 09:43:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,958 | 0 | 09:44:07 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,516 | 1 | 09:43:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
