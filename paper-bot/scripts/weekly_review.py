"""Fixed SQL pack over runs.sqlite parquet export -> reports/weekly-<date>.md (findings only; never changes config)."""
import sys, re, datetime, duckdb
sys.path.insert(0, '.')
d = duckdb.connect()
for t in ('runs', 'fills', 'markouts', 'epochs', 'events_log'):
    d.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('data/parquet/{t}.parquet')")
out = [f'# Weekly review {datetime.date.today()}', 'Findings only. A config change needs a commit citing this file + paired stats (pmbot.ab.paired_test).', '']
for blk in re.split(r'-- name: ', open('sql/weekly.sql').read())[1:]:
    name, sql = blk.split('\n', 1)
    df = d.execute(sql).df()
    out += [f'## {name}', '', df.to_markdown(index=False) if len(df) else '(no rows)', '']
open(f'reports/weekly-{datetime.date.today()}.md', 'w').write('\n'.join(out)); print('\n'.join(out)[:2500])
