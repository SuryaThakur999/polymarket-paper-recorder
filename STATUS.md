# Recorder status

Shift `20261228T1244-52297593826`, updated 2026-12-28 17:46:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 76,979 events, 5,472 book snapshots, 56 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 7,321 | 0 | 17:44:07 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,175 | 7 | 17:46:20 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 14,720 | 0 | 17:46:23 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,373 | 0 | 17:46:11 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,443 | 0 | 17:46:14 |
| Anthropic announces its own chip before 2028? | $100 | 27,218 | 31 | 17:46:02 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 3,800 | 16 | 17:46:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,757 | 0 | 17:46:23 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,172 | 2 | 17:46:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
