# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 03:14:56 UTC. Paper only, public data, no keys, no orders.

This shift so far: 58,271 events, 5,964 book snapshots, 76 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,859 | 0 | 03:14:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,241 | 0 | 03:14:38 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,727 | 2 | 03:14:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,791 | 0 | 03:14:47 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,335 | 0 | 03:14:52 |
| Anthropic announces its own chip before 2028? | $100 | 10,241 | 0 | 03:14:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 11,298 | 49 | 03:14:14 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,629 | 0 | 03:14:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 12,150 | 25 | 03:14:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
