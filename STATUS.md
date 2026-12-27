# Recorder status

Shift `20261227T0512-52061211831`, updated 2026-12-27 10:30:02 UTC. Paper only, public data, no keys, no orders.

This shift so far: 75,456 events, 5,714 book snapshots, 33 trades, 1 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 12,369 | 0 | 10:29:38 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 3,205 | 0 | 10:28:59 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 11,692 | 0 | 10:29:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 5,407 | 4 | 10:29:15 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 586 | 0 | 10:29:50 |
| Anthropic announces its own chip before 2028? | $100 | 14,823 | 0 | 10:29:53 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,686 | 27 | 10:30:02 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,109 | 0 | 10:30:02 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,579 | 2 | 10:29:43 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
