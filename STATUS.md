# Recorder status

Shift `20270102T0333-53242665837`, updated 2027-01-02 09:19:45 UTC. Paper only, public data, no keys, no orders.

This shift so far: 42,278 events, 6,196 book snapshots, 53 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,349 | 0 | 09:18:47 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 1,249 | 0 | 09:19:13 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,919 | 0 | 09:19:32 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 2,338 | 0 | 09:19:24 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,285 | 0 | 09:19:11 |
| Anthropic announces its own chip before 2028? | $100 | 5,783 | 0 | 09:19:32 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 17,290 | 19 | 09:19:37 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 3,536 | 0 | 09:19:26 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,529 | 34 | 09:19:35 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
