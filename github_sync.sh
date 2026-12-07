#!/bin/bash
# Push source + completed-day exports + small tables to the GitHub repo. Token read from vault file, never stored in git config.
set -e
R=/home/sandbox/pmrec-git; S=/home/sandbox/pmrec; A=$(ls -d $S/site/a-*/ | head -1)
G=$(cat /home/sandbox/.vault/github-token-polymarket-paper-recorder-43342e/password)
HDR="Authorization: Basic $(printf 'x-access-token:%s' "$G" | base64 -w0)"
cd $R
[ -d .git ] || { echo "clone missing"; exit 1; }
git -c http.extraheader="$HDR" pull -q --rebase origin main || true
for f in recorder.py select_markets.py pick.py run_forever.sh health.sh ensure_running.sh publish.py publish_loop.sh status_page.py github_sync.sh README.md; do [ -f $S/$f ] && cp $S/$f $R/$f; done
mkdir -p state data/exports; cp $S/state/markets.json $S/state/candidates.json state/
today=$(date -u +%Y%m%d)
for f in $A*.csv.gz; do b=$(basename $f); case $b in *_$today.csv.gz) ;; *) cp -n $f data/exports/$b;; esac; done
cp ${A}schema.sql ${A}README.txt data/exports/
for t in markets sessions ws_conns gaps gap_minutes; do cp $A$t.csv.gz data/exports/$t.csv.gz; done
printf 'data/pmrec.sqlite*\nlogs/\n__pycache__/\n' > .gitignore
git add -A
if git diff --cached --quiet; then echo "nothing to commit"; else
 git -c user.name="Instinct recorder" -c user.email="noreply@instinct.invalid" commit -q -m "sync $(date -u +%FT%TZ)"
fi
git -c http.extraheader="$HDR" push -q origin HEAD:main
git log --oneline | head -1
