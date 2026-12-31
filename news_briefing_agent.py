import re, math, json
ARTICLES=[{"title":"ESP32 prices fall as supply improves","source":"MockWire","age_h":2,"tags":["esp32","price"]},
{"title":"ESP32 prices fall as supply improves again","source":"MockDaily","age_h":3,"tags":["esp32"]},
{"title":"New LoRa module launches in India","source":"MockWire","age_h":10,"tags":["lora","india"]},
{"title":"Campus hackathon registrations open","source":"MockCampus","age_h":30,"tags":["hackathon"]},
{"title":"Battery recycling rules updated","source":"MockGov","age_h":50,"tags":["battery","policy"]}]
def title_words(t): return set(re.findall(r"[a-z0-9]+",t.lower()))
def jaccard(a,b):
    A,B=title_words(a),title_words(b)
    return len(A&B)/max(1,len(A|B))
def dedup(articles,threshold=0.6):
    kept=[]
    for a in sorted(articles,key=lambda x:x["age_h"]):
        if any(jaccard(a["title"],k["title"])>=threshold for k in kept): continue
        kept.append(a)
    return kept
def rank(articles,interests):
    scored=[]
    for a in dedup(articles):
        rel=sum(1 for t in a["tags"] if t in interests)
        score=round((1+rel)*math.exp(-a["age_h"]/48),3)
        scored.append({**a,"score":score})
    return sorted(scored,key=lambda x:-x["score"])
def briefing(interests=("esp32","lora","hackathon"),approved=False):
    items=rank(ARTICLES,set(interests))
    return {"items":items,"status":"published_mock" if approved else "pending_approval",
            "audit":[f"{len(ARTICLES)-len(items)} duplicates/old dropped by dedup+rank",
                     "publish requires approval" if not approved else "approved"]}
def run_demo(): return json.dumps(briefing(),indent=2)
