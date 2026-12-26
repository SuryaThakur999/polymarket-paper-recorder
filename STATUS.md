# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 02:16:21 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,095 events, 2,450 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,543 | 0 | 02:16:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 190 | 2 | 02:11:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,642 | 0 | 02:16:20 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 823 | 0 | 02:16:01 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,787 | 0 | 02:16:20 |
| Anthropic announces its own chip before 2028? | $100 | 12,078 | 0 | 02:16:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,202 | 0 | 02:16:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,512 | 0 | 02:14:52 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,318 | 4 | 02:16:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
