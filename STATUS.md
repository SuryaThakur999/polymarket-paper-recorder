# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 01:31:14 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,163 events, 1,640 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 709 | 0 | 01:31:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 153 | 2 | 01:30:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,270 | 0 | 01:31:03 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 434 | 0 | 01:30:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,209 | 0 | 01:31:07 |
| Anthropic announces its own chip before 2028? | $100 | 8,144 | 0 | 01:31:10 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,056 | 0 | 01:31:06 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,265 | 0 | 01:31:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,923 | 4 | 01:31:13 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
