# quoting (champion)
How we quote. Changes only by commit with evidence in lessons.md / reports/.
Two-sided quotes at fair -/+ spread_frac * v (v = reward max spread). Join, don't improve. Replace-in-place: requote
only when target moves >= requote_tick_threshold ticks (keeps queue position). Latency is an ASSUMPTION (250 ms), unmeasured.
```params
spread_frac = 0.5
join_not_improve = True
requote_min_s = 5.0
requote_tick_threshold = 1
latency_ms = 250
```
