# Recorder status

Shift `20261228T1244-52297593826`, updated 2026-12-28 17:31:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,512 events, 5,202 book snapshots, 56 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,087 | 0 | 17:31:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,131 | 7 | 17:31:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,222 | 0 | 17:31:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,277 | 0 | 17:30:57 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,349 | 0 | 17:31:13 |
| Anthropic announces its own chip before 2028? | $100 | 26,635 | 31 | 17:31:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,586 | 16 | 17:31:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,701 | 0 | 17:30:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,524 | 2 | 17:31:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
