# Recorder status

Shift `20261230T2125-52843134715`, updated 2026-12-31 01:12:41 UTC. Paper only, public data, no keys, no orders.

This shift so far: 37,705 events, 4,090 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,832 | 2 | 01:12:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 389 | 5 | 01:08:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,668 | 2 | 01:12:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,747 | 0 | 01:12:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,373 | 0 | 01:12:08 |
| Anthropic announces its own chip before 2028? | $100 | 14,816 | 1 | 01:12:34 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,798 | 0 | 01:12:35 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,313 | 0 | 01:12:32 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,769 | 18 | 01:12:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
