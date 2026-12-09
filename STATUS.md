# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 06:20:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,515 events, 4,600 book snapshots, 29 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,117 | 2 | 06:19:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 725 | 0 | 06:20:29 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,647 | 0 | 06:20:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 446 | 2 | 06:19:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 7,538 | 0 | 06:20:41 |
| Anthropic announces its own chip before 2028? | $100 | 3,011 | 2 | 06:20:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,911 | 16 | 06:20:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,489 | 7 | 06:19:38 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,631 | 0 | 06:20:29 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
