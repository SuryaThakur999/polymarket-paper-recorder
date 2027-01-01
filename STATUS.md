# Recorder status

Shift `20261231T2356-53058625598`, updated 2027-01-01 01:58:00 UTC. Paper only, public data, no keys, no orders.

This shift so far: 20,228 events, 2,182 book snapshots, 42 trades, 0 flagged gaps.

| Market | Reward/day | Events | Trades | Last event (UTC) |
|---|---|---|---|---|
| Will the NSA move up post-quantum deadlines by June 30, 2027? | $40 | 1,512 | 0 | 01:57:32 |
| Will BLS12-381 be broken by June 30, 2027? | $20 | 2,957 | 0 | 01:57:58 |
| Will Curve25519 be broken by December 31, 2027? | $20 | 2,959 | 0 | 01:57:57 |
| Will Dejan Šoškić be the next Serbian Minister of Finance? | $60 | 960 | 0 | 01:57:59 |
| Will Karmine Corp win the LEC 2027 season? | $38 | 856 | 0 | 01:57:45 |
| Anthropic announces its own chip before 2028? | $100 | 4,745 | 0 | 01:57:57 |
| Will the Bank of England make no change to the Bank Rate at the April meeting? | $31 | 2,377 | 2 | 01:58:00 |
| Will Partido Popular (PP) win the La Rioja regional election? | $52 | 875 | 0 | 01:57:58 |
| Will the Bank of Brazil make no change to the target for the Selic rate at the April meeting? | $60 | 2,988 | 40 | 01:57:55 |

Runs: https://github.com/SuryaThakur999/polymarket-paper-recorder/actions/workflows/record.yml
Gaps are flagged in meta/<shift>/gaps.csv.gz and never filled in. Overlapping shifts both record; dedupe when loading.
