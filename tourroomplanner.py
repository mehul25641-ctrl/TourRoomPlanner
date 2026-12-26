"""Allocate a group of travelers among available room capacities, minimizing room cost and then unused beds."""

import argparse
import json
from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class Room:
    name:str
    capacity:int
    nightly_rate:Decimal
    available:int

def plan(guests, rooms, nights=1):
    """Bounded dynamic programming; cheapest feasible plan, then fewer vacancies."""
    if not isinstance(guests,int) or not isinstance(nights,int) or guests<1 or nights<1:
        raise ValueError("guests and nights must be positive integers")
    if not rooms or len({r.name for r in rooms}) != len(rooms):
        raise ValueError("Provide unique room types")
    for r in rooms:
        if not isinstance(r.capacity,int) or not isinstance(r.available,int) or r.capacity<1 or r.available<0 or not r.nightly_rate.is_finite() or r.nightly_rate<0:
            raise ValueError("Invalid room specification")
    max_beds=guests+max(r.capacity for r in rooms)-1
    states={0:(Decimal(0),())}
    for r in rooms:
        updated={}
        for beds,(cost,counts) in states.items():
            for n in range(min(r.available,(max_beds-beds)//r.capacity)+1):
                b=beds+n*r.capacity
                v=(cost+n*r.nightly_rate,counts+(n,))
                if b not in updated or v<updated[b]:
                    updated[b]=v
        states=updated
    feasible=[(cost,beds,counts) for beds,(cost,counts) in states.items() if beds>=guests]
    if not feasible:
        raise ValueError("Insufficient room inventory")
    cost,beds,counts=min(feasible)
    return {"guests":guests,"beds":beds,"unused_beds":beds-guests,
            "rooms":dict(zip((r.name for r in rooms),counts)),
            "total_cost":str(cost*nights),"nights":nights}

def main():
    p=argparse.ArgumentParser(description="Room allocation from JSON inventory")
    p.add_argument("json_file")
    a=p.parse_args()
    with open(a.json_file, encoding="utf-8") as f: d=json.load(f,parse_float=Decimal)
    rooms=[Room(r["name"],r["capacity"],Decimal(str(r["nightly_rate"])),r["available"]) for r in d["rooms"]]
    print(json.dumps(plan(d["guests"],rooms,d.get("nights",1)),indent=2))

if __name__ == "__main__":
    main()
