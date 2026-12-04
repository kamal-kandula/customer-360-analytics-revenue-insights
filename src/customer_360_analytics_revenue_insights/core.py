from __future__ import annotations
from collections import defaultdict
from typing import Any

def validate_records(records: list[dict[str,Any]]) -> list[str]:
    if not isinstance(records,list): return ["records must be a list"]
    return [f"record[{i}] must be an object" for i,r in enumerate(records) if not isinstance(r,dict)]
def analyze(records: list[dict[str,Any]]) -> list[dict[str,Any]]:
    customers=defaultdict(lambda:{"orders":0,"revenue":0.0,"channels":set(),"first_order":None,"last_order":None})
    for r in records:
        cid=r.get("customer_id");
        if not cid: continue
        try: amount=float(r.get("amount",0))
        except (TypeError,ValueError): continue
        if amount<0: continue
        c=customers[cid]; c["orders"]+=1; c["revenue"]+=amount
        if r.get("channel"): c["channels"].add(str(r["channel"]))
        date=str(r.get("order_date","")) or None
        if date and (c["first_order"] is None or date<c["first_order"]): c["first_order"]=date
        if date and (c["last_order"] is None or date>c["last_order"]): c["last_order"]=date
    return [{"customer_id":cid,"orders":v["orders"],"lifetime_revenue":round(v["revenue"],2),"average_order_value":round(v["revenue"]/v["orders"],2),"channels":sorted(v["channels"]),"first_order":v["first_order"],"last_order":v["last_order"]} for cid,v in sorted(customers.items())]

