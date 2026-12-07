# pmbot: Polymarket paper reward-farming (public data only)
- pmbot/rewards.py   published reward formula, Q_min c=3, per-minute samples, UTC epochs, $1 payout floor, book dilution
- pmbot/engine.py    paper engine; PESS (strictly-through only, latency) and OPT (queue-consuming at touch) bounds
- pmbot/risk.py      kill switches, queue cap, jump detector, toxicity, markout cooldown, inventory skew/caps, blackouts
- pmbot/params.py    strategy = markdown (strategy/*.md ```params blocks), challengers in strategy/challengers/
- pmbot/ab.py        shadow A/B (<=3 challengers, same events, both bounds) + paired promote/kill/insufficient verdict
- pmbot/store.py     SQLite WAL log + DuckDB/Parquet export; sql/weekly.sql fixed review pack
- pmbot/capture.py   public WS recorder (own, independent of the phase-1 recorder); loaders.py replays it
- scripts/: replay.py, weekly_review.py, health.py, sim_audit.py, synth_study.py ; tests/: pytest -q
