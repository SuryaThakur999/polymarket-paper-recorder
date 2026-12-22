# Recorder status

Shift `20261222T1229-51057542164`, updated 2026-12-22 14:45:10 UTC. Paper only, public data, no keys, no orders.

This shift so far: 50,330 events, 2,484 book snapshots, 41 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,945 | 0 | 14:45:06 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 9,204 | 0 | 14:44:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,250 | 0 | 14:44:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,738 | 32 | 14:44:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 4,093 | 0 | 14:45:06 |
| Anthropic announces its own chip before 2028? | $100 | 6,454 | 2 | 14:45:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,038 | 0 | 14:45:09 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,875 | 0 | 14:44:55 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,733 | 7 | 14:45:00 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
