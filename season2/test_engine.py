#!/usr/bin/env python3
"""Checks for engine.py on made-up prices. Run: python3 season2/test_engine.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import decide

def series(start, daily, n=260):
    out, p = [], start
    for _ in range(n):
        out.append(round(p, 4)); p *= 1 + daily
    return out

UNI = {"trend_universe": ["A", "B", "C", "D", "E", "F", "G", "H"], "theme_universe": ["T1", "T2", "T3", "T4", "A"]}

def prices(qqq_daily=0.001):
    p = {"QQQ": series(100, qqq_daily)}
    for i, t in enumerate(UNI["trend_universe"]):           # A strongest ... F weakest riser; G, H falling
        p[t] = series(50, 0.004 - 0.0006 * i if i < 6 else -0.002)
    p["T1"], p["T2"], p["T3"], p["T4"] = series(20, 0.003), series(20, 0.002), series(20, 0.001), series(20, -0.002)
    return p

def check(name, cond):
    print(("ok   " if cond else "FAIL ") + name)
    return cond

def main():
    ok = True
    d = decide(prices(), {"trend": [], "theme": []}, UNI)
    ok &= check("fair weather: buys the 5 strongest risers", d["trend"]["target"] == ["A", "B", "C", "D", "E"])
    ok &= check("never buys a stock below its 50-day average", not {"G", "H"} & set(d["trend"]["target"]))
    ok &= check("theme test holds at most 3, all rising", d["theme"]["target"] == ["T1", "T2", "T3"])
    ok &= check("theme test does not double up on a trend holding", "A" not in d["theme"]["target"])
    d = decide(prices(), {"trend": ["F", "G"], "theme": ["T4"]}, UNI)
    ok &= check("keeps a holding that is still top 10 and rising", "F" in d["trend"]["target"])
    ok &= check("sells a holding below its 50-day average", "G" in d["trend"]["sell"] and "T4" in d["theme"]["sell"])
    ok &= check("holds no more than 5", len(d["trend"]["target"]) == 5)
    d = decide(prices(-0.001), {"trend": ["A", "B", "C"], "theme": ["T1"]}, UNI)
    ok &= check("bad weather is detected", d["bad_weather"] is True)
    ok &= check("bad weather: trend engine holds only 2", d["trend"]["target"] == ["A", "B"])
    ok &= check("bad weather: theme test holds nothing", d["theme"]["target"] == [] and d["theme"]["sell"] == ["T1"])
    p = prices(); p["NEW"] = series(10, 0.01, n=30)
    d = decide(p, {"trend": [], "theme": []}, dict(UNI, trend_universe=UNI["trend_universe"] + ["NEW"]))
    ok &= check("skips a stock with too little price history", "NEW" not in d["trend"]["target"])
    print("all checks passed" if ok else "SOME CHECKS FAILED"); sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
