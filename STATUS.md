# Recorder status

Shift `20261212T2000-49019502572`, updated 2026-12-13 00:31:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 63,680 events, 4,928 book snapshots, 68 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,305 | 0 | 00:30:32 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,560 | 0 | 00:31:01 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 13,770 | 0 | 00:30:40 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 4,642 | 0 | 00:23:28 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,383 | 0 | 00:30:59 |
| Anthropic announces its own chip before 2028? | $100 | 6,620 | 0 | 00:30:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 6,639 | 20 | 00:30:39 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 6,598 | 16 | 00:30:59 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 11,163 | 32 | 00:31:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
