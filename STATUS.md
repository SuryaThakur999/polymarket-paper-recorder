# Recorder status

Shift `20270102T1222-53296692023`, updated 2027-01-02 14:23:12 UTC. Paper only, public data, no keys, no orders.

This shift so far: 22,662 events, 2,280 book snapshots, 17 trades, 3 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 588 | 0 | 14:20:43 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 824 | 0 | 14:22:48 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 443 | 0 | 14:23:11 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,170 | 0 | 14:22:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,248 | 0 | 14:23:05 |
| Anthropic announces its own chip before 2028? | $100 | 1,842 | 0 | 14:22:45 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 4,635 | 2 | 14:22:55 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,559 | 0 | 14:23:11 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 10,353 | 15 | 14:23:11 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
