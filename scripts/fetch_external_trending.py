#!/usr/bin/env python3
"""External search-ranking home spots (instruction 751, A안 지시서대로).
External public rankings only (Google Trends Daily RSS, free, no key).
No GA4, saves, clicks or any KTB internal data. Matching <3 daily -> weekly
7-day aggregate from accumulated history; no match -> market spots=[] (section hidden).
cn: no Google Trends geo; filled only from supplied external research rows
(hub/data/external-trending-supply.json, format: term|platform|geo|window|date|rank|URL as objects).
Tie-break: daily>weekly, termRank asc, approxTraffic desc, spot no asc.
Run daily ~06:00 KST after home sync; weekly aggregate Mondays (same run).
"""
import json, re, sys, urllib.request, xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent; KST=timezone(timedelta(hours=9))
MARKETS={"en":["US"],"ja":["JP"],"tw":["TW","HK"],"es":["ES"],"cn":[]}
def load(p,d):
    try: return json.loads((ROOT/p).read_text())
    except Exception: return d
def norm(s): return re.sub(r"[^0-9a-z가-힣ぁ-んァ-ヶ一-鿿]+","",str(s).lower())
def closed_today(no,closures,today):
    hol={h["date"]:h.get("kind") for h in closures.get("holidays",[])}
    e=closures.get("spots",{}).get(str(no),{}); wd=(today.weekday()+1)%7; kind=hol.get(today.isoformat())
    if kind and ("ph" in e.get("hol",[]) or kind in e.get("hol",[])): return True
    if wd in e.get("w",[]):
        nth=e.get("nth")
        if nth and ((today.day-1)//7+1) not in nth: return False
        if e.get("shift") and kind: return False
        return True
    if e.get("shift") and wd not in e.get("w",[]):
        prev=today-timedelta(days=1)
        while prev.isoformat() in hol: prev-=timedelta(days=1)
        if ((prev.weekday()+1)%7) in e.get("w",[]) and prev.isoformat() in hol: return True
    return False
def fetch(geo):
    req=urllib.request.Request(f"https://trends.google.com/trending/rss?geo={geo}",headers={"User-Agent":"KTB-external-trending/1.0"})
    root=ET.fromstring(urllib.request.urlopen(req,timeout=20).read()); out=[]
    for i,it in enumerate(root.iter("item"),1):
        t=it.findtext("title","").strip(); tr=it.findtext("{https://trends.google.com/trending/rss}approx_traffic","")
        if t: out.append({"term":t,"termRank":i,"approxTraffic":tr,"source":"Google Trends","geo":geo,"url":f"https://trends.google.com/trending?geo={geo}"})
    return out
def traffic(s):
    m=re.search(r"([\d,.]+)\s*([KM]?)",s or ""); 
    return float(m.group(1).replace(",",""))*({"K":1e3,"M":1e6}.get(m.group(2),1)) if m else 0
def match(terms,aliases,spots,closures,today,window,period):
    found={}
    for t in terms:
        nt=norm(t["term"])
        for no,als in aliases.items():
            if any(len(norm(a))>=3 and norm(a) in nt for a in als):
                no=int(no)
                if closed_today(no,closures,today): continue
                cand={**t,"no":no,"window":window,"period":period,"matchedBy":"alias"}
                if no not in found or cand["termRank"]<found[no]["termRank"]: found[no]=cand
    ranked=sorted(found.values(),key=lambda x:(x["termRank"],-traffic(x.get("approxTraffic")),x["no"]))[:5]
    for i,r in enumerate(ranked,1):
        r["rank"]=i; s=spots.get(r["no"],{}); r["name"]={k:s.get(k,"") for k in ("en","ja","zh","cn","es")}; r["photoUrl"]=s.get("photoUrl","")
    return ranked
def main():
    today=datetime.now(KST).date(); yesterday=(today-timedelta(days=1)).isoformat()
    spots={s["no"]:s for s in load("hub/data/spots.json",{}).get("spots",[])}
    aliases=load("hub/data/external-trending-aliases.json",{}).get("aliases",{})
    closures=load("hub/data/spot-closures.json",{})
    hist=load("hub/data/external-trending-history.json",{"days":{}}); supply=load("hub/data/external-trending-supply.json",{"rows":[]})
    markets={}
    for market,geos in MARKETS.items():
        terms=[]
        for g in geos:
            try: terms+=fetch(g)
            except Exception as e: print(f"fetch {g} failed: {e}",file=sys.stderr)
        for r in supply.get("rows",[]):
            if r.get("market")==market: terms.append({"term":r["term"],"termRank":r["rank"],"approxTraffic":"","source":r["platform"],"geo":r["geo"],"url":r["url"]})
        hist["days"].setdefault(yesterday,{})[market]=terms
        daily=match(terms,aliases,spots,closures,today,"daily",yesterday)
        if len(daily)>=3: markets[market]={"window":"daily","period":yesterday,"spots":daily}; continue
        week=[]; seen={}
        for d in sorted(hist["days"])[-7:]:
            for t in hist["days"][d].get(market,[]):
                k=(t["term"],t["geo"])
                if k not in seen or t["termRank"]<seen[k]["termRank"]: seen[k]=t
        weekly=match(list(seen.values()),aliases,spots,closures,today,"weekly",f"{(today-timedelta(days=7)).isoformat()}..{yesterday}")
        markets[market]={"window":"weekly","period":f"{(today-timedelta(days=7)).isoformat()}..{yesterday}","spots":weekly}
    hist["days"]={d:hist["days"][d] for d in sorted(hist["days"])[-14:]}
    out={"meta":{"updatedAt":datetime.now(KST).isoformat(timespec="seconds"),"asOf":yesterday,"window":"daily","sources":["google_trends_rss"],"rule":"External public search rankings only. No GA4, saves, clicks or any KTB internal data. Empty spots = section hidden."},"markets":markets}
    (ROOT/"hub/data/external-trending.json").write_text(json.dumps(out,ensure_ascii=False,indent=1)+"\n")
    (ROOT/"hub/data/external-trending-history.json").write_text(json.dumps(hist,ensure_ascii=False,indent=1)+"\n")
    print({m:len(v["spots"]) for m,v in markets.items()})
if __name__=="__main__": main()
