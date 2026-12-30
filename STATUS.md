# Recorder status

Shift `20261230T0002-52642031424`, updated 2026-12-30 01:48:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 16,771 events, 1,914 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,493 | 0 | 01:48:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 205 | 0 | 01:48:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,379 | 1 | 01:48:21 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 789 | 0 | 01:48:00 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 148 | 0 | 01:41:38 |
| Anthropic announces its own chip before 2028? | $100 | 6,143 | 0 | 01:48:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,735 | 0 | 01:48:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 583 | 0 | 01:48:31 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,296 | 11 | 01:47:47 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
