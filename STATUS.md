# Recorder status

Shift `20261210T1302-48551748298`, updated 2026-12-10 15:02:40 UTC. Paper only, public data, no keys, no orders.

This shift so far: 17,858 events, 2,192 book snapshots, 15 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 270 | 0 | 15:02:11 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 223 | 0 | 15:01:42 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,600 | 2 | 15:01:43 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,754 | 0 | 15:02:31 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,941 | 0 | 15:02:31 |
| Anthropic announces its own chip before 2028? | $100 | 1,112 | 0 | 15:01:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,569 | 13 | 15:01:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,164 | 0 | 15:02:13 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,225 | 0 | 15:02:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
