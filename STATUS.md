# Recorder status

Shift `20261228T1244-52297593826`, updated 2026-12-28 16:31:08 UTC. Paper only, public data, no keys, no orders.

This shift so far: 57,536 events, 4,116 book snapshots, 47 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,363 | 0 | 16:30:54 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,596 | 0 | 16:30:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 9,676 | 0 | 16:31:00 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,797 | 0 | 16:30:49 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,016 | 0 | 16:30:51 |
| Anthropic announces its own chip before 2028? | $100 | 22,168 | 29 | 16:31:06 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,697 | 16 | 16:31:05 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,451 | 0 | 16:29:46 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 7,775 | 2 | 16:31:08 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
