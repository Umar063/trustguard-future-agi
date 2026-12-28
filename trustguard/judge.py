"""Judge entry point: compare agents on genuinely new seeded world episodes."""
import argparse,json
from .agents import run_episode,POLICIES
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--seed",type=int,default=887221)
    p.add_argument("--difficulty",choices=["easy","medium","hard"],default="hard")
    p.add_argument("--policy",choices=list(POLICIES)+["all"],default="all")
    p.add_argument("--alk",action="store_true",help="Run exact local Future AGI ALK metrics")
    p.add_argument("--trace",action="store_true",help="Output full ordered trajectory and evidence")
    a=p.parse_args()
    rows={}
    for name in POLICIES if a.policy=="all" else [a.policy]:
        r=run_episode(a.seed,name,a.difficulty)
        if a.alk:
            from .alk_integration import alk_grade
            r["alk"]=alk_grade(r)
        rows[name]=r if a.trace else {"grade":r["grade"],"reward":r["total_reward"],**({"alk":r["alk"]} if a.alk else {})}
    print(json.dumps(rows,indent=2))
if __name__=="__main__":main()
