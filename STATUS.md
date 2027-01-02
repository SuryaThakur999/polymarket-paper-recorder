# Recorder status

Shift `20270101T2142-53203930743`, updated 2027-01-02 00:59:35 UTC. Paper only, public data, no keys, no orders.

This shift so far: 36,487 events, 3,530 book snapshots, 31 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,409 | 0 | 00:57:57 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,333 | 0 | 00:59:34 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,835 | 2 | 00:58:41 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,401 | 0 | 00:59:35 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,613 | 0 | 00:58:41 |
| Anthropic announces its own chip before 2028? | $100 | 6,389 | 0 | 00:59:29 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,042 | 26 | 00:59:34 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,879 | 0 | 00:59:24 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 4,586 | 3 | 00:59:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
