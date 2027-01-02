# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 01:14:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,446 events, 3,794 book snapshots, 46 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,426 | 0 | 01:14:28 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,471 | 0 | 01:09:27 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,939 | 2 | 01:13:55 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,618 | 0 | 01:14:36 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,702 | 0 | 01:14:21 |
| Anthropic announces its own chip before 2028? | $100 | 7,129 | 0 | 01:14:37 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,722 | 41 | 01:14:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,413 | 0 | 01:14:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,027 | 3 | 01:14:31 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
