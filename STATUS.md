# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 00:14:27 UTC. Paper only, public data, no keys, no orders.

This shift so far: 27,642 events, 2,704 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,340 | 0 | 00:14:24 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 4,213 | 0 | 00:10:57 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 3,956 | 0 | 00:14:27 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 894 | 0 | 00:14:14 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,340 | 0 | 00:13:32 |
| Anthropic announces its own chip before 2028? | $100 | 4,676 | 0 | 00:14:20 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,129 | 2 | 00:14:23 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,443 | 0 | 00:14:25 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,651 | 3 | 00:14:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
