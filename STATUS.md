# Recorder status

Shift `20261222T1229-51057532491`, updated 2026-12-22 17:30:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 96,899 events, 5,472 book snapshots, 41 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 4,922 | 0 | 17:30:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 16,135 | 0 | 17:30:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 16,456 | 0 | 17:30:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 3,485 | 32 | 17:30:18 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 10,795 | 0 | 17:30:30 |
| Anthropic announces its own chip before 2028? | $100 | 13,865 | 2 | 17:30:44 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 20,837 | 0 | 17:30:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,474 | 0 | 17:30:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,930 | 7 | 17:30:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
