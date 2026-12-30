# Recorder status

Shift `20261230T0002-52642038623`, updated 2026-12-30 02:48:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 26,835 events, 2,996 book snapshots, 40 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,804 | 0 | 02:48:20 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 285 | 0 | 02:47:18 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,051 | 1 | 02:48:29 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,018 | 0 | 02:48:21 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 238 | 0 | 02:47:22 |
| Anthropic announces its own chip before 2028? | $100 | 9,899 | 0 | 02:48:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,051 | 2 | 02:48:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 797 | 0 | 02:48:14 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,692 | 37 | 02:48:28 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
