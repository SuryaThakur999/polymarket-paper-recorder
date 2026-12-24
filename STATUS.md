# Recorder status

Shift `20261224T0023-51472491972`, updated 2026-12-24 00:39:40 UTC. Paper only, public data, no keys, no orders.

This shift so far: 5,502 events, 288 book snapshots, 2 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 278 | 0 | 00:39:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,747 | 1 | 00:38:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 618 | 0 | 00:39:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 108 | 0 | 00:39:12 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 270 | 0 | 00:39:33 |
| Anthropic announces its own chip before 2028? | $100 | 669 | 0 | 00:39:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 464 | 1 | 00:39:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 48 | 0 | 00:39:35 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 300 | 0 | 00:39:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
