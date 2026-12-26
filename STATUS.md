# Recorder status

Shift `20261226T1104-51938534850`, updated 2026-12-26 15:20:59 UTC. Paper only, public data, no keys, no orders.

This shift so far: 49,955 events, 4,586 book snapshots, 25 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,633 | 0 | 15:20:01 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 551 | 0 | 15:20:31 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,721 | 0 | 15:20:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 915 | 0 | 15:20:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,745 | 0 | 15:20:55 |
| Anthropic announces its own chip before 2028? | $100 | 10,496 | 0 | 15:20:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,662 | 19 | 15:20:57 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,346 | 0 | 15:20:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,886 | 6 | 15:20:58 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
