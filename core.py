"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)

def audit(d):
    i=d["intent"]; digest(i["sha256"])
    for k in ("channel","request_id"): label(i[k])
    rows=sequence(d["receipts"])
    matches=[r for r in rows if r.get("request_id")==i["request_id"]]
    if not matches: return {"state":"unknown_do_not_retry"}
    if len(matches)!=1: return {"state":"ambiguous_do_not_retry"}
    r=matches[0]
    if r.get("channel")!=i["channel"] or r.get("sha256")!=i["sha256"]:
        return {"state":"identity_mismatch"}
    label(r["video_id"])
    if r.get("visibility") not in ("private","unlisted","public"):
        return {"state":"visibility_unknown"}
    return {"state":"confirmed_"+r["visibility"],"video_id":r["video_id"]}
