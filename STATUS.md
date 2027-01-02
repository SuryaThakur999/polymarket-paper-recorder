# Recorder status

Shift `20270102T0621-53259466780`, updated 2027-01-02 07:52:37 UTC. Paper only, public data, no keys, no orders.

This shift so far: 13,871 events, 1,654 book snapshots, 19 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 312 | 0 | 07:48:34 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 415 | 0 | 07:52:33 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 766 | 0 | 07:52:01 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 235 | 0 | 07:52:08 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 319 | 0 | 07:49:18 |
| Anthropic announces its own chip before 2028? | $100 | 1,513 | 0 | 07:52:26 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 8,103 | 19 | 07:52:29 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,154 | 0 | 07:52:21 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 1,054 | 0 | 07:52:21 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
