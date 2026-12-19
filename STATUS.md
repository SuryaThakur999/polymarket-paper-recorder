# Recorder status

Shift `20261218T2123-50391242494`, updated 2026-12-19 01:24:38 UTC. Paper only, public data, no keys, no orders.

This shift so far: 56,325 events, 4,362 book snapshots, 48 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,638 | 16 | 01:24:16 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,346 | 0 | 01:24:32 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 12,675 | 0 | 01:24:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,772 | 16 | 01:24:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,962 | 0 | 01:24:27 |
| Anthropic announces its own chip before 2028? | $100 | 3,776 | 0 | 01:24:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,235 | 3 | 01:24:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,261 | 0 | 01:24:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,660 | 13 | 01:24:38 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
