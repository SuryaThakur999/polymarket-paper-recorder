# lessons.md  (every agent reads this first each session; append evidence-backed lessons only)

1. Live trading is blocked from Germany (close-only). This repo is paper only: no keys, wallet, signing, or order path. Never add one.
2. Jump detector: 30 bps at mid 0.50 is 0.0015, below one 1c tick, so a pure-bps rule fires on every tick flicker (observed: thousands of kills in a synthetic run). Threshold is now max(30 bps, 2 ticks).
3. Connectivity kill must key off stream heartbeat (PING/PONG + any message), not per-market book events; quiet markets are legitimately silent for minutes.
4. Under the PESSIMISTIC fill rule every fill is a through-trade, so the 1.5c toxicity gate and the two-strike halt fire often and park the bot for the epoch, collapsing reward share. Open question: recalibrate toxic_threshold per market tick/volatility on REAL data before judging.
5. With risk gates on, pessimistic can beat optimistic (path dependence). Strict bound ordering only holds with risk disabled (scripts/sim_audit.py). Report both; never average.
6. Risk-doc tension: queue_share_cap 0.25 vs the plan's "be the only maker in a quiet market". Settled by the sole_maker challenger (cap 0.6), not by opinion.
7. Synthetic results (scripts/synth_study.py) test plumbing only. They are not evidence of edge.
8. Background processes die when a tool call returns on the build box: collection needs a persistent host/watchdog.
9. (red team) Reward midpoint must include OUR orders; pooled vs per-level-split dilution is a RANGE, neither a bound. Fixed in rewards.sample_share.
10. Toxicity is post-fill drift (5s markout), not sweep depth. Epoch toxicity halt is wired (needs >=5 fills that UTC day) and flattens.
11. Verdict excludes rewards. But in an EMPTY band the sole maker has share 1.0 and a $60/day pool pays ~$0.04/min: rewards are NOT negligible there, only in crowded books. Keep the verdict conservative, report rewards as a range.
12. Quote only after a fresh book: recorded gaps emit book_invalid; liveness comes from data actually present, never from the absence of gap rows.
13. Strategy params are validated (types, ranges); challengers may not touch risk keys; zero-key or CRLF-broken challenger files raise.
14. Rewards config drifts (Serbian minister 60 -> 69/day, La Rioja 52 -> 60, v_cents changed): refresh at every session (selection.refresh_rewards).
