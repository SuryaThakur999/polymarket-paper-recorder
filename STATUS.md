# Recorder status

Shift `20261231T0625-52915599238`, updated 2026-12-31 10:57:01 UTC. Paper only, public data, no keys, no orders.

This shift so far: 47,407 events, 4,926 book snapshots, 23 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,355 | 0 | 10:56:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,486 | 0 | 10:52:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,677 | 16 | 10:57:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,843 | 0 | 10:56:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,282 | 0 | 10:56:58 |
| Anthropic announces its own chip before 2028? | $100 | 12,097 | 0 | 10:57:00 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,014 | 0 | 10:56:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,206 | 0 | 10:56:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,447 | 7 | 10:56:48 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
