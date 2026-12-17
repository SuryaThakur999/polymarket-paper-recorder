# Recorder status

Shift `20261217T0125-49950456804`, updated 2026-12-17 05:11:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,556 events, 4,066 book snapshots, 46 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,917 | 0 | 05:11:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,310 | 0 | 05:11:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,110 | 15 | 05:11:28 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,151 | 0 | 05:11:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,352 | 0 | 05:11:28 |
| Anthropic announces its own chip before 2028? | $100 | 3,728 | 0 | 05:11:24 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,033 | 31 | 05:11:24 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,823 | 0 | 05:11:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,132 | 0 | 05:11:26 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
