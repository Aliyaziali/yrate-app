import json, urllib.request, datetime

KEYS = ["price_dollar_rl","price_eur","price_gbp","price_aed","price_try","price_iqd","price_cny",
"crypto-tether-irr","geram18","geram24","mesghal","sekee","sekeb","nim","rob","ons",
"crypto-bitcoin","crypto-ethereum","crypto-binance-coin","crypto-solana","crypto-ripple",
"crypto-dogecoin","crypto-cardano","crypto-toncoin","crypto-tron"]

def fetch():
    for url in ["https://call.tgju.org/ajax.json","https://call1.tgju.org/ajax.json"]:
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode())["current"]
        except Exception:
            pass
    raise SystemExit("TGJU unreachable")

cur = fetch()
out = {"updated": datetime.datetime.now(datetime.timezone.utc).isoformat(), "items": {}}
for k in KEYS:
    row = cur.get(k)
    if row:
        out["items"][k] = {"p": row.get("p"), "dp": row.get("dp"), "dt": row.get("dt")}
with open("prices.json","w") as f:
    json.dump(out, f)
print("ok", len(out["items"]))
