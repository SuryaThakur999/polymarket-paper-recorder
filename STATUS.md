# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 01:41:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,677 events, 3,338 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 358 | 0 | 01:40:05 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,853 | 0 | 01:40:11 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,291 | 0 | 01:41:02 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,916 | 1 | 01:40:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,253 | 0 | 01:41:11 |
| Anthropic announces its own chip before 2028? | $100 | 1,707 | 0 | 01:40:58 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,417 | 5 | 01:40:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,913 | 2 | 01:39:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,969 | 4 | 01:40:41 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
