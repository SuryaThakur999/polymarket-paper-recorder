# Recorder status

Shift `20261220T0503-50583890356`, updated 2026-12-20 09:34:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 74,699 events, 4,956 book snapshots, 8 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,346 | 0 | 09:34:22 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,294 | 0 | 09:34:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,196 | 2 | 09:34:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,997 | 0 | 09:34:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,074 | 0 | 09:34:21 |
| Anthropic announces its own chip before 2028? | $100 | 5,644 | 4 | 09:33:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 12,217 | 0 | 09:34:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,795 | 2 | 09:34:29 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,136 | 0 | 09:34:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
