# Recorder status

Shift `20261209T0645-48246245833`, updated 2026-12-09 09:30:53 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,725 events, 3,122 book snapshots, 27 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 693 | 0 | 09:30:32 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 568 | 0 | 09:30:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 1,055 | 2 | 09:30:33 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 11,660 | 15 | 09:30:53 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 5,547 | 0 | 09:30:27 |
| Anthropic announces its own chip before 2028? | $100 | 2,871 | 4 | 09:30:47 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 1,767 | 4 | 09:30:40 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,210 | 2 | 09:30:53 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,354 | 0 | 09:30:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
