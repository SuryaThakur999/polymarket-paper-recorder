# Recorder status

Shift `20261210T2240-48664799988`, updated 2026-12-11 01:26:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 18,866 events, 3,068 book snapshots, 12 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 310 | 0 | 01:23:48 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,680 | 0 | 01:24:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,878 | 0 | 01:26:10 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,771 | 1 | 01:26:06 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,830 | 0 | 01:26:09 |
| Anthropic announces its own chip before 2028? | $100 | 1,572 | 0 | 01:25:33 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,200 | 5 | 01:24:31 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,870 | 2 | 01:25:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,755 | 4 | 01:26:05 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
