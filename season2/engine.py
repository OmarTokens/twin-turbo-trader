#!/usr/bin/env python3
"""Twin Turbo season 2 engine. Pure arithmetic on daily closes, no network.

Input: --prices prices.json  {"TICKER": [close, close, ...]} oldest first, completed days only
       --state state.json    {"trend": ["AAA", ...], "theme": ["BBB", ...]}  current holdings by sleeve
       --universe universe.json
Output (stdout, JSON): target holdings per sleeve, sells, buys, and the ranking behind them.
"""
import json, argparse

def sma(c, n): return sum(c[-n:]) / n if len(c) >= n else None
def ret(c, n): return c[-1] / c[-1 - n] - 1 if len(c) > n else None

def rank(prices, names):
    rows = []
    for t in names:
        c = prices.get(t)
        if not c: continue
        r3, m50 = ret(c, 63), sma(c, 50)
        if r3 is None or m50 is None: continue
        rows.append({"t": t, "r3m": round(100 * r3, 1), "above50": c[-1] > m50})
    rows.sort(key=lambda r: -r["r3m"])
    for i, r in enumerate(rows): r["rank"] = i + 1
    return rows

def decide(prices, state, uni):
    qqq = prices["QQQ"]; m200 = sma(qqq, 200)
    bad_weather = m200 is not None and qqq[-1] < m200
    out = {"bad_weather": bad_weather}
    # Trend engine: top 5 above the 50-day average (top 2 in bad weather). Keep a holding while it is in the top 10 and above its 50-day average.
    tr = rank(prices, uni["trend_universe"]); slots = 2 if bad_weather else 5
    by = {r["t"]: r for r in tr}
    keep = [t for t in state.get("trend", []) if t in by and by[t]["rank"] <= 10 and by[t]["above50"]]
    keep = sorted(keep, key=lambda t: by[t]["rank"])[:slots]
    for r in tr:
        if len(keep) >= slots: break
        if r["above50"] and r["rank"] <= slots * 2 and r["t"] not in keep: keep.append(r["t"])
    out["trend"] = {"target": keep, "sell": [t for t in state.get("trend", []) if t not in keep],
                    "buy": [t for t in keep if t not in state.get("trend", [])], "weight_each_pct": 14, "top10": tr[:10]}
    # Theme test: up to 3 AI build-out names above their 50-day average, strongest first. Sell when below the 50-day average. None in bad weather.
    th = rank(prices, uni["theme_universe"]); thby = {r["t"]: r for r in th}
    tkeep = [] if bad_weather else [t for t in state.get("theme", []) if t in thby and thby[t]["above50"]]
    if not bad_weather:
        for r in th:
            if len(tkeep) >= 3: break
            if r["above50"] and r["t"] not in tkeep and r["t"] not in keep: tkeep.append(r["t"])
    out["theme"] = {"target": tkeep, "sell": [t for t in state.get("theme", []) if t not in tkeep],
                    "buy": [t for t in tkeep if t not in state.get("theme", [])], "weight_each_pct": 10, "ranking": th}
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--prices", required=True); ap.add_argument("--state", required=True); ap.add_argument("--universe", required=True)
    a = ap.parse_args()
    print(json.dumps(decide(json.load(open(a.prices)), json.load(open(a.state)), json.load(open(a.universe))), indent=1))
