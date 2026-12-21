# Recorder status

Shift `20261221T1048-50783897406`, updated 2026-12-21 15:20:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 145,570 events, 4,896 book snapshots, 46 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 10,286 | 0 | 15:20:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 12,353 | 0 | 15:20:07 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,930 | 0 | 15:19:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,223 | 0 | 15:19:41 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,238 | 0 | 15:20:12 |
| Anthropic announces its own chip before 2028? | $100 | 76,706 | 4 | 15:20:13 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 15,296 | 2 | 15:20:13 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 995 | 0 | 15:20:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 15,543 | 40 | 15:20:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
