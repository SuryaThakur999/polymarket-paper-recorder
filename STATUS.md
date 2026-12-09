# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 10:31:04 UTC. Paper only, public data, no keys, no orders.

This shift so far: 38,911 events, 4,204 book snapshots, 30 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 864 | 0 | 10:30:09 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 736 | 0 | 10:30:39 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,684 | 2 | 10:30:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 12,173 | 18 | 10:30:38 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 6,284 | 0 | 10:30:43 |
| Anthropic announces its own chip before 2028? | $100 | 3,909 | 4 | 10:30:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,907 | 4 | 10:30:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,527 | 2 | 10:30:56 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,827 | 0 | 10:30:40 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
