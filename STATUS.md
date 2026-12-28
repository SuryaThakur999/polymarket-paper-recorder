# Recorder status

Shift `20261228T1244-52297593826`, updated 2026-12-28 18:01:26 UTC. Paper only, public data, no keys, no orders.

This shift so far: 79,040 events, 5,742 book snapshots, 56 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,452 | 0 | 18:01:15 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,213 | 7 | 18:00:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,204 | 0 | 18:01:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,475 | 0 | 18:00:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,534 | 0 | 18:01:16 |
| Anthropic announces its own chip before 2028? | $100 | 27,731 | 31 | 18:01:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,025 | 16 | 18:01:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,871 | 0 | 18:00:37 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,536 | 2 | 18:01:15 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
