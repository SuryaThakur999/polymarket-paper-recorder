# Recorder status

Shift `20261230T0002-52642038623`, updated 2026-12-30 01:18:18 UTC. Paper only, public data, no keys, no orders.

This shift so far: 12,833 events, 1,374 book snapshots, 13 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,187 | 0 | 01:18:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 164 | 0 | 01:15:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,825 | 1 | 01:18:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 681 | 0 | 01:18:02 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 105 | 0 | 01:18:16 |
| Anthropic announces its own chip before 2028? | $100 | 4,558 | 0 | 01:18:11 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,025 | 0 | 01:18:15 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 412 | 0 | 01:18:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,876 | 12 | 01:18:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
