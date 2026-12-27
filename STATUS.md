# Recorder status

Shift `20261226T2341-52026370797`, updated 2026-12-27 02:57:36 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,408 events, 3,512 book snapshots, 4 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 3,098 | 0 | 02:56:56 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 768 | 2 | 02:57:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 7,013 | 0 | 02:57:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 611 | 0 | 02:56:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,723 | 0 | 02:57:04 |
| Anthropic announces its own chip before 2028? | $100 | 7,560 | 0 | 02:57:28 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,929 | 2 | 02:57:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,339 | 0 | 02:57:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 15,367 | 0 | 02:57:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
