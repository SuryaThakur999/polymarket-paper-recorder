# Recorder status

Shift `20261220T2335-50695530485`, updated 2026-12-21 02:06:22 UTC. Paper only, public data, no keys, no orders.

This shift so far: 40,761 events, 2,722 book snapshots, 12 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 6,770 | 0 | 02:06:21 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 8,401 | 0 | 02:06:09 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 4,857 | 1 | 02:05:39 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 725 | 0 | 02:06:10 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,033 | 1 | 02:06:21 |
| Anthropic announces its own chip before 2028? | $100 | 3,491 | 10 | 02:05:55 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 9,119 | 0 | 02:06:22 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 2,245 | 0 | 02:06:16 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 3,121 | 0 | 02:06:22 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
