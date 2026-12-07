"""Public read-only market selection. No auth, no keys."""
import requests, json, sys, time, datetime as dt, re
S = requests.Session()
def rewards():
    out, cur = [], ""
    while True:
        r = S.get("https://clob.polymarket.com/rewards/markets/current", params={"next_cursor": cur}, timeout=30); r.raise_for_status()
        d = r.json(); out += d["data"]; cur = d.get("next_cursor")
        if not cur or cur == "LTE=" or not d["data"]: break
    return out
def gamma(cids):
    res = []
    for i in range(0, len(cids), 40):
        b = cids[i:i+40]
        r = S.get("https://gamma-api.polymarket.com/markets", params=[("condition_ids", c) for c in b] + [("limit", 100)], timeout=30)
        r.raise_for_status(); res += r.json()
    return res
BAD = re.compile(r"bitcoin|btc|ethereum|\beth\b|solana|crypto|up or down|price of|vs\.?|\bnfl\b|\bnba\b|\bnhl\b|\bmlb\b|\bufc\b|win on 20|o/u|spread:|fifa|world cup|super bowl|election night|fed |fomc|cpi|earnings|tweet|post[s]? on|elon musk", re.I)
def main(n=8):
    rw = rewards(); print("reward markets:", len(rw), file=sys.stderr)
    byc = {r["condition_id"]: r for r in rw}
    now = dt.datetime.now(dt.timezone.utc); cands = []
    for g in gamma(list(byc)):
        try:
            r = byc[g["conditionId"]]; prices = json.loads(g["outcomePrices"]); toks = json.loads(g["clobTokenIds"])
            mid = float(prices[0]); end = dt.datetime.fromisoformat(g["endDate"].replace("Z", "+00:00"))
        except Exception: continue
        if not g.get("active") or g.get("closed") or not g.get("enableOrderBook") or len(toks) != 2: continue
        days = (end - now).days
        text = g["question"] + " " + (g.get("slug") or "")
        if BAD.search(text) or days < 60 or days > 400 or not (0.15 <= mid <= 0.85): continue
        rate = sum(c["rate_per_day"] for c in r["rewards_config"]); liq = float(g.get("liquidity") or 0); v24 = float(g.get("volume24hr") or 0)
        if rate <= 0 or liq <= 0: continue
        # reward per $ of competing liquidity; skip dead (no 24h volume) markets so we see trades
        if v24 < 500: continue
        cands.append(dict(condition_id=g["conditionId"], question=g["question"], slug=g["slug"], end=g["endDate"], days=days, mid=mid,
            rate_per_day=rate, max_spread=r["rewards_max_spread"], min_size=r["rewards_min_size"], liquidity=liq, vol24=v24,
            tokens=toks, outcomes=json.loads(g["outcomes"]), tick=g.get("orderPriceMinTickSize"), score=rate/liq))
    cands.sort(key=lambda c: -c["score"])
    print("candidates:", len(cands), file=sys.stderr)
    return cands
if __name__ == "__main__":
    c = main()
    json.dump(c, open("state/candidates.json", "w"), indent=1)
    for x in c[:25]: print(f'{x["score"]*1000:.2f} rate={x["rate_per_day"]} liq={x["liquidity"]:.0f} v24={x["vol24"]:.0f} d={x["days"]} mid={x["mid"]:.2f} sp={x["max_spread"]} min={x["min_size"]} | {x["question"][:80]}')
