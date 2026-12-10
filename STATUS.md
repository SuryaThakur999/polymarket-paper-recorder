# Recorder status

Shift `20261209T2330-48431134819`, updated 2026-12-10 04:01:31 UTC. Paper only, public data, no keys, no orders.

This shift so far: 28,256 events, 4,918 book snapshots, 67 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,443 | 28 | 04:00:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 555 | 4 | 04:00:46 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,407 | 31 | 04:00:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 6,730 | 0 | 04:01:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,781 | 0 | 04:01:12 |
| Anthropic announces its own chip before 2028? | $100 | 3,927 | 2 | 04:01:23 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,043 | 0 | 04:01:28 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,197 | 0 | 03:54:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,173 | 2 | 04:01:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
