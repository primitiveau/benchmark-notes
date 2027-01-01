"""Verify this publication offline with Python 3.9+ and the standard library."""
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent

def require(value, context):
    if not value:
        raise ValueError(context)

def calculate(item):
    rows = item["measurements"]
    a = [r["baseline_value"] for r in rows]
    b = [r["candidate_value"] for r in rows]
    method = item["method"]
    if method == "time_ratio":
        return f"{a[0]/b[0]:,.2f}×"
    if method == "reduction":
        return f"−{100*(a[0]-b[0])/a[0]:.2f}%"
    if method == "score":
        return f"{b[0]*100:.2f}%"
    if method == "percent":
        return f"{b[0]:.2f}%"
    if method == "count":
        return f"{b[0]:.0f}/{item['total']}"
    if method == "compression":
        return f"{item['input_bytes']/b[0]:.2f}∶1"
    if method == "hit_gain":
        return f"+{100*(sum(b[:2])/sum(a[:2])-1):.2f}%"
    if method == "energy_reduction":
        return f"−{100*(1-sum(b[:2])/sum(a[:2])):.2f}%"
    if method == "crossover":
        require([sum(a[i:i+2]) < sum(b[i:i+2]) for i in (0,2,4)] == [True,False,False], "energy crossover")
        return "1% → 10%"
    if method == "paired_median":
        pairs = item["paired_seconds"]
        require(len(pairs) == 10, "expected ten pairs")
        for values, total in zip(zip(*pairs), [a[0],b[0]]):
            require(math.isclose(sum(values), total), "decode totals")
        return f"−{100*(1-median(y/x for x,y in pairs)):.2f}%"
    raise ValueError(method)

def main():
    for line in (ROOT/"SHA256SUMS").read_text(encoding="utf-8").splitlines():
        sha, name = line.split("  ",1)
        require(hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha, name)
    results=json.loads((ROOT/"results.json").read_text(encoding="utf-8"))
    with (ROOT/"measurements.csv").open(encoding="utf-8", newline="") as f:
        all_rows=list(csv.DictReader(f))
    require([r["id"] for r in results] == [f"{n:02}" for n in range(1,51)],"IDs")
    distinct={}
    total=0
    for item in results:
        key=item["id"]
        require(calculate(item)==item["headline"],key)
        page=(ROOT/"receipts"/(key+".md")).read_text(encoding="utf-8")
        require(item["headline"] in page and item["limits"] in page,key+" receipt")
        rows=[r for r in all_rows if r["id"]==key]
        require(len(rows)==len(item["measurements"]),key+" CSV rows")
        for r,other in zip(item["measurements"],rows):
            require(all(other[k]==str(v) for k,v in r.items()),key+" CSV values")
            comparable={k:v for k,v in r.items() if k!="measure"}
            require(distinct.setdefault(r["record"],comparable)==comparable,key+" conflicting record")
            total+=1
    require(total==len(all_rows)==146 and len(distinct)==145,"comparison count")
    print("PASS | 50 headlines | 145 distinct comparisons | 146 CSV rows | file checksums")
    print("Checks the published arithmetic and file contents. Original workloads are outside this check.")

if __name__=="__main__":
    main()
