# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 00:29:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 30,132 events, 2,974 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,401 | 0 | 00:29:04 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,669 | 0 | 00:26:10 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,080 | 0 | 00:28:36 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,051 | 0 | 00:29:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,418 | 0 | 00:29:23 |
| Anthropic announces its own chip before 2028? | $100 | 5,190 | 0 | 00:29:27 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,571 | 2 | 00:29:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,914 | 0 | 00:29:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,838 | 3 | 00:29:18 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
