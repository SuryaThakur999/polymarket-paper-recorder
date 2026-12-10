# Recorder status

Shift `20261210T1302-48551748298`, updated 2026-12-10 17:03:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 33,393 events, 4,392 book snapshots, 54 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 670 | 0 | 17:03:00 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 746 | 15 | 17:01:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,962 | 6 | 17:01:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 8,941 | 0 | 17:02:58 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,270 | 0 | 17:02:21 |
| Anthropic announces its own chip before 2028? | $100 | 2,330 | 0 | 17:02:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,282 | 21 | 17:02:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,027 | 12 | 17:02:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,165 | 0 | 17:03:02 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
