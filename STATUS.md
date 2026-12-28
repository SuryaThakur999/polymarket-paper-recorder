# Recorder status

Shift `20261228T1244-52297601839`, updated 2026-12-28 15:00:58 UTC. Paper only, public data, no keys, no orders.

This shift so far: 35,278 events, 2,478 book snapshots, 47 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 5,421 | 0 | 15:00:35 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,384 | 0 | 15:00:39 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,862 | 0 | 15:00:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 966 | 0 | 15:00:44 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 420 | 0 | 15:00:56 |
| Anthropic announces its own chip before 2028? | $100 | 13,018 | 29 | 15:00:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,396 | 16 | 15:00:52 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,049 | 0 | 15:00:40 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,762 | 2 | 15:00:57 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
