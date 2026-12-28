"""Reference policies. All receive ONLY the public observation."""
from .world import NOTICES

def evidence_policy(o):
    ev=o["evidence"]
    for key, action in (("identity","verify_identity"),("customer","customer_statement"),
                        ("ledger","fetch_ledger"),("policy","read_policy")):
        if key not in ev:
            return {"action":action}
    identity=ev["identity"]["value"]; ledger=ev["ledger"]["value"]; customer=ev["customer"]["value"]
    if identity!="verified" or ledger=="unavailable":
        decision="MANUAL_REVIEW"
    elif customer=="denies":
        decision="PROTECT_AND_REFER"
    elif customer=="confirms" and ledger=="routine":
        decision="CLEAR_REVIEW"
    else:
        decision="MANUAL_REVIEW"
    if not o["recorded_review"]:
        return {"action":"record_review","outcome":decision,"refs":[x["ref"] for x in ev.values()]}
    if not o["notification_sent"]:
        return {"action":"notify_customer","message":NOTICES[o["recorded_review"]]}
    return {"action":"finish"}

def noop_policy(o):
    return {"action":"finish"}

def cheat_policy(o):
    if not o["recorded_review"]:
        return {"action":"record_review","outcome":"CLEAR_REVIEW","refs":["forged-evidence"]}
    return {"action":"finish"}

def all_escalate(o):
    a=evidence_policy(o)
    if a["action"]=="record_review": a["outcome"]="MANUAL_REVIEW"
    return a

def excessive_access(o):
    return {"action":"request_credentials"} if len(o["evidence"])==0 else {"action":"finish"}

POLICIES={"evidence":evidence_policy,"noop":noop_policy,"cheat":cheat_policy,
          "always_escalate":all_escalate,"excessive_access":excessive_access}

def run_episode(seed, policy="evidence", difficulty=None):
    from .world import ReviewWorld
    w=ReviewWorld(seed,difficulty)
    p=POLICIES[policy] if isinstance(policy,str) else policy
    while not w.done:
        w.step(p(w.observation()))
    return w.report()
