-- name: per_variant_summary
SELECT variant, bound, count(*) AS runs,
  sum(json_extract(summary,'$.fills')::INT) AS fills,
  round(sum(json_extract(summary,'$.reward_accrued')::DOUBLE),4) AS reward,
  round(sum(json_extract(summary,'$.trading_pnl_mark')::DOUBLE),4) AS trading_pnl,
  round(sum(json_extract(summary,'$.total_pnl_incl_rewards')::DOUBLE),4) AS total_pnl
FROM runs GROUP BY 1,2 ORDER BY 1,2;
-- name: markout_by_horizon
SELECT r.variant, r.bound, m.horizon_s, count(*) n, round(sum(m.value),4) AS markout_sum
FROM markouts m JOIN runs r USING(run_id) GROUP BY 1,2,3 ORDER BY 1,2,3;
-- name: adverse_by_side
SELECT r.variant, r.bound, f.side, count(*) n, round(avg(f.adverse),4) avg_adverse
FROM fills f JOIN runs r USING(run_id) GROUP BY 1,2,3;
-- name: kill_switch_counts
SELECT r.variant, e.kind, count(*) n FROM events_log e JOIN runs r USING(run_id) GROUP BY 1,2 ORDER BY 1,3 DESC;
-- name: toxicity_vs_reward_per_epoch
SELECT r.variant, r.bound, ep.day, round(ep.accrued,4) AS reward_accrued, round(ep.paid,4) AS reward_paid
FROM epochs ep JOIN runs r USING(run_id) ORDER BY 1,2,3;
-- name: markout_by_queue_share_bucket
SELECT r.variant, r.bound, CASE WHEN f.qshare<=0.10 THEN '0-10%' WHEN f.qshare<=0.25 THEN '10-25%' WHEN f.qshare<=0.5 THEN '25-50%' ELSE '>50%' END AS bucket,
  count(*) n, round(sum(m.value),4) AS markout_30m
FROM fills f JOIN runs r USING(run_id) JOIN markouts m ON m.run_id=f.run_id AND m.horizon_s=1800
WHERE NOT f.taker GROUP BY 1,2,3 ORDER BY 1,2,3;
