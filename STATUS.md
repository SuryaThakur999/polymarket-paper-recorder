# Recorder status

Shift `20261213T2126-49166023585`, updated 2026-12-14 00:27:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,904 events, 3,254 book snapshots, 21 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,644 | 0 | 00:27:17 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,383 | 10 | 00:26:26 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,772 | 0 | 00:27:06 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 125 | 0 | 00:12:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,862 | 0 | 00:24:24 |
| Anthropic announces its own chip before 2028? | $100 | 1,802 | 4 | 00:26:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,582 | 0 | 00:27:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,430 | 0 | 00:23:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,304 | 7 | 00:27:03 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
