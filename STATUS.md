# Recorder status

Shift `20261220T0410-50579309428`, updated 2026-12-20 09:11:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 80,640 events, 5,410 book snapshots, 11 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,597 | 0 | 09:11:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,494 | 0 | 09:11:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 18,057 | 4 | 09:11:34 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,938 | 0 | 09:11:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,910 | 0 | 09:11:24 |
| Anthropic announces its own chip before 2028? | $100 | 6,276 | 4 | 09:11:35 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 13,855 | 0 | 09:11:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,920 | 2 | 09:11:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,593 | 1 | 09:11:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
