import json
c=json.load(open("state/candidates.json"))
keys=["NSA move up post-quantum","BLS12-381","Curve25519 be broken by December 31, 2027","Dejan","Karmine Corp","own chip before 2028","Bank of England make no change to the Bank Rate at the April","La Rioja","no change to the target for the Selic"]
sel=[]
for k in keys:
    m=[x for x in c if k.lower() in x["question"].lower()]
    if m: sel.append(m[0])
    else: print("MISSING",k)
json.dump(sel,open("state/markets.json","w"),indent=1)
for x in sel: print(x["condition_id"][:10],x["question"][:70],x["mid"],x["rate_per_day"])
