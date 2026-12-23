# Recorder status

Shift `20261223T1115-51318418396`, updated 2026-12-23 16:01:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 69,943 events, 5,204 book snapshots, 50 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,220 | 0 | 16:01:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 13,350 | 0 | 16:01:19 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,326 | 0 | 16:01:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,508 | 4 | 16:01:32 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,776 | 0 | 16:01:28 |
| Anthropic announces its own chip before 2028? | $100 | 7,381 | 26 | 16:01:31 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,354 | 14 | 16:01:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,030 | 0 | 16:01:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,999 | 6 | 16:01:30 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
