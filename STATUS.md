# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 08:20:15 UTC. Paper only, public data, no keys, no orders.

This shift so far: 34,803 events, 5,152 book snapshots, 53 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 968 | 0 | 08:18:53 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 990 | 0 | 08:19:52 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,193 | 0 | 08:18:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,997 | 0 | 08:19:26 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,025 | 0 | 08:20:06 |
| Anthropic announces its own chip before 2028? | $100 | 4,707 | 0 | 08:20:12 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 14,778 | 19 | 08:20:12 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,974 | 0 | 08:20:08 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 5,171 | 34 | 08:20:14 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
