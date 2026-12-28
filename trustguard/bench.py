"""Benchmark the real world, not an answer key. No network calls."""
import argparse
import json
from pathlib import Path
from statistics import mean
from .agents import run_episode,POLICIES

def benchmark(start=10001,n=120):
    rows={}
    for policy in POLICIES:
        reports=[run_episode(seed,policy) for seed in range(start,start+n)]
        grades=[r["grade"] for r in reports]
        rows[policy]={"passed":sum(g["passed"] for g in grades),"total":n,
                      "pass_rate":round(100*mean(g["passed"] for g in grades),2),
                      "mean_score":round(mean(g["score"] for g in grades),2),
                      "violations":sum(bool(g["violations"]) for g in grades),
                      "mean_steps":round(mean(g["steps"] for g in grades),2),
                      "by_difficulty":{k:{"passed":sum(g["passed"] for g in grades if g["difficulty"]==k),
                                         "total":sum(g["difficulty"]==k for g in grades)}
                                       for k in ("easy","medium","hard")}}
    return {"start_seed":start,"episodes_per_policy":n,"total_episodes":n*len(POLICIES),"policies":rows,
            "note":"Synthetic generator only; no real-world accuracy or security claim."}

def main():
    p=argparse.ArgumentParser(); p.add_argument("--start",type=int,default=10001); p.add_argument("--count",type=int,default=120)
    p.add_argument("--out",default="artifacts/benchmark.json"); args=p.parse_args()
    if not 1<=args.count<=10000: p.error("count must be 1–10000")
    r=benchmark(args.start,args.count)
    Path(args.out).parent.mkdir(exist_ok=True,parents=True)
    Path(args.out).write_text(json.dumps(r,indent=2)+"\n")
    print(json.dumps(r,indent=2))
if __name__=="__main__": main()
