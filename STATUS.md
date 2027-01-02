# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 02:14:46 UTC. Paper only, public data, no keys, no orders.

This shift so far: 47,736 events, 4,882 book snapshots, 54 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,446 | 0 | 02:14:08 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 6,023 | 0 | 02:14:37 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 5,307 | 2 | 02:13:52 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,256 | 0 | 02:14:45 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,027 | 0 | 02:14:37 |
| Anthropic announces its own chip before 2028? | $100 | 8,933 | 0 | 02:14:38 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 10,147 | 49 | 02:14:44 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 5,095 | 0 | 02:14:09 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,502 | 3 | 02:14:44 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
