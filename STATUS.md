# Recorder status

Shift `20261209T0205-48210101490`, updated 2026-12-09 03:50:20 UTC. Paper only, public data, no keys, no orders.

This shift so far: 8,547 events, 1,916 book snapshots, 8 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 464 | 1 | 03:50:10 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 280 | 0 | 03:49:14 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 646 | 0 | 03:50:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 132 | 2 | 03:49:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,677 | 0 | 03:50:12 |
| Anthropic announces its own chip before 2028? | $100 | 1,252 | 2 | 03:49:56 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,204 | 0 | 03:50:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,709 | 3 | 03:49:48 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 183 | 0 | 03:39:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
