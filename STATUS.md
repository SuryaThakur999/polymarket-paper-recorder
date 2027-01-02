# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 01:44:42 UTC. Paper only, public data, no keys, no orders.

This shift so far: 44,133 events, 4,334 book snapshots, 46 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,444 | 0 | 01:38:41 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,761 | 0 | 01:44:35 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,062 | 2 | 01:44:37 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,992 | 0 | 01:44:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,879 | 0 | 01:44:09 |
| Anthropic announces its own chip before 2028? | $100 | 8,219 | 0 | 01:44:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,394 | 41 | 01:44:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,807 | 0 | 01:44:41 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,575 | 3 | 01:44:36 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
