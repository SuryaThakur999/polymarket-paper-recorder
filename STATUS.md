# Recorder status

Shift `20261209T1055-48286093603`, updated 2026-12-09 15:11:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 24,208 events, 4,620 book snapshots, 49 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 872 | 0 | 15:11:23 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 905 | 0 | 15:10:15 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,190 | 0 | 15:11:17 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,886 | 9 | 15:11:16 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 3,623 | 0 | 15:11:23 |
| Anthropic announces its own chip before 2028? | $100 | 3,938 | 0 | 15:11:22 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,915 | 30 | 15:08:59 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,018 | 2 | 15:11:17 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,862 | 8 | 15:11:23 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
