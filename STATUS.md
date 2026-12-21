# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 03:36:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 66,606 events, 4,330 book snapshots, 21 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 11,910 | 0 | 03:36:30 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 14,349 | 0 | 03:36:30 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,353 | 1 | 03:36:16 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,051 | 0 | 03:35:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,437 | 1 | 03:36:36 |
| Anthropic announces its own chip before 2028? | $100 | 6,724 | 19 | 03:36:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,939 | 0 | 03:36:30 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,607 | 0 | 03:36:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,238 | 0 | 03:36:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
