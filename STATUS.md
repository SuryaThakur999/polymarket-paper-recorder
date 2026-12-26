# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 03:31:33 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,195 events, 3,800 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 2,590 | 0 | 03:30:50 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 287 | 2 | 03:28:16 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,816 | 0 | 03:31:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,279 | 0 | 03:30:55 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,204 | 0 | 03:31:23 |
| Anthropic announces its own chip before 2028? | $100 | 17,475 | 0 | 03:31:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,666 | 0 | 03:31:19 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,130 | 0 | 03:31:30 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,748 | 4 | 03:31:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
