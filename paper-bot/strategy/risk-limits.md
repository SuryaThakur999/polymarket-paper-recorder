# risk-limits (champion)
From the risk-layer design doc. Toxicity = adverse distance (how far through our price the trade printed), not the doc's sign-ambiguous formula.
stale_s = connectivity kill threshold: set to the recorded book cadence in replay (WS books arrive sub-second; 60s REST snapshots need stale_s>=90).
```params
toxic_threshold = 0.015
toxic_cooldown_s = 0.8
toxic_widen = 1.5
toxic_window_s = 600
toxic_halve_s = 900
jump_bps = 30.0
jump_window_s = 10.0
jump_freeze_s = 60.0
stale_s = 5.0
daily_loss_frac = 0.02
deployed_capital = 1000.0
pair_window_s = 300.0
blackout_t4h_frac = 0.25
blackout_t4h_s = 14400
blackout_t1h_s = 3600
markout_cooldown = True
epoch_tox_halt = True
```
