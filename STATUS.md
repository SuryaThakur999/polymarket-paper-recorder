# Recorder status

Shift `20261221T0543-50737278785`, updated 2026-12-21 11:28:39 UTC. Paper only, public data, no keys, no orders.

This shift so far: 96,887 events, 6,298 book snapshots, 69 trades, 2 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 17,058 | 2 | 11:28:18 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 20,340 | 0 | 11:28:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 10,709 | 0 | 11:28:25 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,747 | 0 | 11:28:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,066 | 0 | 11:27:36 |
| Anthropic announces its own chip before 2028? | $100 | 6,859 | 66 | 11:28:04 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 19,748 | 0 | 11:28:32 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,961 | 0 | 11:27:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,399 | 1 | 11:28:27 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
