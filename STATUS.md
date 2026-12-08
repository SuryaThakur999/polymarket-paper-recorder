# Recorder status

Shift `20261207T2141-47925635701`, updated 2026-12-08 00:11:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,361 events, 2,720 book snapshots, 1 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 50 | 0 | 23:57:58 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 29 | 0 | 00:03:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 250 | 0 | 00:11:24 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 151 | 0 | 23:58:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,457 | 0 | 00:11:02 |
| Anthropic announces its own chip before 2028? | $100 | 1,742 | 0 | 00:10:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,397 | 0 | 00:11:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 36 | 0 | 00:09:54 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,249 | 1 | 00:11:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
