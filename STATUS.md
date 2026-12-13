# Recorder status

Shift `20261213T2126-49166023585`, updated 2026-12-13 23:12:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 10,646 events, 1,920 book snapshots, 19 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 713 | 0 | 23:11:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,220 | 8 | 23:11:50 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 836 | 0 | 23:12:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 32 | 0 | 23:11:03 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,244 | 0 | 23:11:58 |
| Anthropic announces its own chip before 2028? | $100 | 999 | 4 | 23:11:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,174 | 0 | 23:12:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,047 | 0 | 23:12:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,381 | 7 | 23:12:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
