# Recorder status

Shift `20261209T1055-48286104637`, updated 2026-12-09 16:40:57 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,402 events, 6,296 book snapshots, 87 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,256 | 0 | 16:40:13 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,209 | 0 | 16:38:06 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,097 | 0 | 16:40:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,214 | 41 | 16:40:19 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,551 | 0 | 16:40:51 |
| Anthropic announces its own chip before 2028? | $100 | 5,668 | 0 | 16:40:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,101 | 34 | 16:39:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,565 | 2 | 16:38:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,741 | 10 | 16:40:45 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
