# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 01:59:44 UTC. Paper only, public data, no keys, no orders.

This shift so far: 46,075 events, 4,612 book snapshots, 54 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,445 | 0 | 01:53:31 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,991 | 0 | 01:57:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,161 | 2 | 01:59:38 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,166 | 0 | 01:59:40 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,953 | 0 | 01:59:35 |
| Anthropic announces its own chip before 2028? | $100 | 8,579 | 0 | 01:59:41 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,827 | 49 | 01:59:41 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 4,890 | 0 | 01:58:45 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,063 | 3 | 01:59:42 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
