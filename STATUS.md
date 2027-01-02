# Recorder status

Shift `20270102T0333-53242660483`, updated 2027-01-02 09:05:23 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,230 events, 5,962 book snapshots, 53 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,273 | 0 | 09:04:42 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,125 | 0 | 09:05:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,682 | 0 | 09:05:14 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,190 | 0 | 09:04:30 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,205 | 0 | 09:05:07 |
| Anthropic announces its own chip before 2028? | $100 | 5,534 | 0 | 09:05:17 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 16,753 | 19 | 09:05:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,411 | 0 | 09:05:19 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,057 | 34 | 09:05:17 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
