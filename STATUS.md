# Recorder status

Shift `20261219T1907-50527708360`, updated 2026-12-20 00:53:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 75,132 events, 6,234 book snapshots, 28 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 16,915 | 0 | 00:52:44 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 5,891 | 0 | 00:52:23 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 15,943 | 0 | 00:52:54 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 7,082 | 0 | 00:52:34 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 2,863 | 0 | 00:52:54 |
| Anthropic announces its own chip before 2028? | $100 | 6,411 | 2 | 00:52:50 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 5,324 | 0 | 00:52:42 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 7,723 | 0 | 00:52:33 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 6,980 | 26 | 00:52:56 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
