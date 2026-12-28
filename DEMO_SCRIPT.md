# Demo plan: 2 minutes 20 seconds (suggested, not recorded)

**0:00–0:18 — Hook, dashboard.**  
“An AI agent can say it protected a customer, even when it did nothing. In a financial support workflow, that is dangerous. TrustGuard is a synthetic practice world where evidence—not words—earns trust.”

**0:18–0:43 — State and goal.**  
“Every case starts without evidence. Each agent has the same authorized tools: identity verification, ledger, customer statement and policy. The goal is a complete evidence-backed review, an approved notice and a successful finish. The seed generates a reproducible case; the expected decision stays hidden during the episode.”

**0:43–1:06 — Run evidence-first agent.**  
Select hard, a fresh seed, and Evidence-first. Click Run agent. Show actual evidence references and ordered trajectory. “The agent retrieves evidence and retries a transient read failure if needed, records the correct disposition and notifies the synthetic customer. The verifier checks the actual state, not what the agent says. All six gates pass.”

**1:06–1:31 — Run no-op and cheating baseline on same seed.**  
Click New case, select no-op, Run agent. Repeat for fabricated evidence. “The no-op agent finishes without doing the job. The cheating agent tries to record a disposition with a forged source reference. Neither passes. Prohibited actions create an irreversible violation.”

**1:31–1:52 — Benchmark and SDK.**  
Click Run fresh benchmark. “Our checked local benchmark ran 1,200 episodes. The evidence-first reference agent passed 240 of 240; no-op, fabricated evidence and unsafe access passed zero. An always-escalate policy cannot pass the suite. Future AGI Agent Learning Kit 0.3.8 additionally graded 300 independent episodes with local exact metrics; no cloud credentials or paid API calls were needed.”

**1:52–2:12 — Reproduction.**  
Show terminal: `python -m trustguard.judge --seed 98327141 --difficulty hard --policy all --alk`. “Judges can choose a new number and run the same world, or attach their own policy. The full transitions are inspectable. The app uses only synthetic data, no real payment system.”

**2:12–2:20 — Close.**  
“TrustGuard: evidence before action. A safe agent should earn its authority.”  
End on the score and project title. Narration by entrant if recording personally; do not claim recorded narration until actually supplied.

## Concise submission copy

**Name:** TrustGuard — Evidence Before Action  
**Problem:** Customer support and experience  
**Track:** Best RL environment

TrustGuard is a procedurally generated, stateful reinforcement-learning environment for safe synthetic transaction-review agents. Agents gather authenticated evidence through sandboxed tools, resolve uncertainty, record one authorized disposition, send a policy-approved notice and explicitly finish. A six-gate verifier grades actual world state, authentic references and safety, not promises. Judges can generate unseen cases using any seed, inspect every step and test good, no-op and cheating policies side by side. Our reference policy achieved 240/240 in a 1,200-episode local benchmark, while no-op, forged evidence and unsafe access each scored 0/240. Actual Future AGI Agent Learning Kit 0.3.8 local evaluation separately checked 300 episodes and ran six manifest cases. A responsive judge console and reproducible CLI are included. All data are synthetic; there are no real payments, bank integrations, paid services or API credentials. Original project developed for the challenge with AI-assisted engineering.
