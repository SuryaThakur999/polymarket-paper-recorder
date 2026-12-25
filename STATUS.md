# Recorder status

Shift `20261225T1715-51820260075`, updated 2026-12-25 20:31:30 UTC. Paper only, public data, no keys, no orders.

This shift so far: 45,001 events, 3,512 book snapshots, 5 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,799 | 0 | 20:29:29 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 84 | 3 | 20:31:24 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 8,846 | 0 | 20:31:30 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 1,063 | 0 | 20:30:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 1,728 | 0 | 20:31:27 |
| Anthropic announces its own chip before 2028? | $100 | 14,261 | 0 | 20:31:16 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 7,009 | 0 | 20:31:17 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 1,929 | 0 | 20:29:05 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,282 | 2 | 20:31:01 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
