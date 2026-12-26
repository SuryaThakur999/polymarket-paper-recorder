# Recorder status

Shift `20261226T0000-51867741793`, updated 2026-12-26 01:01:09 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,325 events, 1,100 book snapshots, 6 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 336 | 0 | 01:00:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 105 | 2 | 01:01:05 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,141 | 0 | 01:01:08 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 231 | 0 | 01:00:29 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 729 | 0 | 00:59:41 |
| Anthropic announces its own chip before 2028? | $100 | 5,699 | 0 | 01:01:08 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,171 | 0 | 01:01:03 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,042 | 0 | 00:57:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,871 | 4 | 01:01:06 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
