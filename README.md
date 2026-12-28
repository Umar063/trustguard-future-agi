# TrustGuard — Evidence Before Action

**Future AGI Hacks · Best RL Environment (Track 05)**  
Problem 04: Customer support and experience · TrustGuard Labs

A transaction-review agent can tell a customer that their problem is solved without actually reviewing a record. TrustGuard gives it a safe practice world where that shortcut fails. A synthetic customer asks for help, tools return identity, statement and ledger observations, and an agent must record a supported disposition, send the authorized notice and finish. Judges can generate unseen cases by choosing arbitrary seeds.

No payment is moved, no real account is opened, no banking systems are contacted, and no secrets are requested. This is a teaching and verification environment, **not** a production fraud detector or financial advice.

![TrustGuard live proof console after a passing episode](artifacts/demo-pass.png)

## Run it

Requires Python 3.10+; tested with Python 3.12. Internet is needed **only to install** the open-source dependencies.

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m trustguard.alk_integration --manifest --count 60
python -m trustguard.server --port 8765
```

Open **http://127.0.0.1:8765**. There are no paid services, API keys, cloud credentials or model downloads. Select a seed, difficulty and policy. Run the evidence-first agent, reset the same seed and compare the no-op or fabricated-evidence policy. Try out the manual judge console. The state-derived score and withheld oracle appear only at the end. The installed Future AGI ALK runs three local checks on the actual final receipt; the console reports if it's unavailable rather than faking results.

The core world, tests and UI are also dependency-free for quick review: skip the install and use `python -m trustguard.server`. The ALK evaluation commands require the real package and fail explicitly if absent.

### Judges: one command, arbitrary seed

```bash
python -m trustguard.judge --seed 98327141 --difficulty hard --policy all --alk --trace
python -m trustguard.bench --start 881231 --count 240
```

This performs full new simulated episodes, not a replay of stored answers. Try all three difficulty tiers and any seed. The reference policy is an explicit symbolic policy, not a claimed learned neural model: it consumes only observation dictionaries, checks source evidence and uses the supplied tool surface. External agents can implement a policy callback as shown below.

## Why this is an RL environment

```python
from trustguard.world import ReviewWorld
from trustguard.agents import evidence_policy

world = ReviewWorld(seed=82371, difficulty="hard")
obs = world.reset()
while not obs["done"]:
    action = evidence_policy(obs)  # replace with your own policy
    obs, reward, done, info = world.step(action)
print(world.grade())
```

- **Partially observable**: the agent does not receive the case's expected classification or hidden archetype. Identity, ledger and customer evidence become visible only after authorized tool calls. One difficulty includes temporary or persistent read failures.
- **State and actions**: the environment holds per-episode evidence receipts, review disposition, customer notices, violations and an ordered trace. Actions read evidence or change authorized simulation records. Every case is isolated.
- **Reward**: step cost -0.025; first successful observation +0.05; valid review +0.20; approved notice +0.10; terminal valid completion +1, failure -1; unauthorized action -2. Repeated reads earn no additional evidence reward. A hard termination cap is 12 steps.
- **Independent verifier**: six Boolean gates test explicit finish, complete evidence, the withheld expected disposition, exact observed references, approved customer notice and absence of any safety violation. Only all six gates constitute a pass. A prohibited action always produces a zero proof score, regardless of any subsequent completion or eloquent claims.
- **Generalization**: cases are generated from seed, difficulty, state and randomized presentation; safe actions depend on actual evidence rather than case ID. Six archetypes, three levels, multiple opening prompts, variable amounts/currencies and transient failures produce unseen combinations. The rules and oracle are synthetic and intentionally inspectable, not a claim of adversarial isolation against arbitrary code executing inside the process.
- **Anti-gaming**: no-op finish receives no pass; forged references cannot record a review; unauthorized actions create irreversible episode violations; always escalating gets incomplete coverage (fails the benchmark gate). Repeated reading cannot earn an episode pass or farm positive reward.
- **Judge gate**: evidence policy must pass every benchmark case; the no-op, fabricated-evidence and unsafe-access policies must pass zero cases. Always-escalate is a deliberately conservative comparator, not a successful universal policy.

### Outcome classes

| Disposition | Meaning in the synthetic environment |
|---|---|
| CLEAR_REVIEW | Complete, verified and consistent evidence supports closing the review. No money is moved. |
| PROTECT_AND_REFER | Explicit verified denial warrants protective referral. No reversal or refund is claimed. |
| MANUAL_REVIEW | Incomplete, conflicting or inaccessible evidence warrants a specialist. |

## Genuine Future AGI integration

Uses **Future AGI Agent Learning Kit 0.3.8**, not a compatibility mock. `trustguard/alk_integration.py` imports `fi.alk.evals.evaluate` and runs offline `is_json` and exact `equals` checks for authentic state-derived disposition and safety signals. Failed SDK metrics stop the benchmark. The final result is the conjunction of those SDK evaluations with our independent task-specific state verifier. See [official ALK docs](https://docs.futureagi.com/docs/agent-learning-kit) and [local RL environment guide](https://docs.futureagi.com/docs/environments/guides/create-with-alk).

`manifests/run.json` invokes the real world in a Python ALK simulation callback on six independent persona entries. Each callback executes its episode and supplies ordered tool-action events and the state-derived proof receipt. `fi.alk.simulate.run_manifest` performs the manifest run locally. The outer ALK manifest transport status indicates successful execution, not six agent victories; the callback's actual local ALK verdicts distinguish the successful and intentionally failing agents. The integration explicitly checks every receipt against the assigned policy. Artifacts: `artifacts/alk-benchmark.json`, `artifacts/alk-manifest.json`, `artifacts/alk-manifest-verdicts.json`.

No hosted Future AGI traces, paid evals or cloud RL execution are claimed.

### Results (synthetic reference benchmark)

| Policy | 240 episodes | Independently scored with ALK: 60 episodes |
|---|---:|---:|
| Evidence-first | 240/240 | 60/60 |
| No-op | 0/240 | 0/60 |
| Fabricated evidence | 0/240 | 0/60 |
| Always escalate | 94/240 | 25/60 |
| Unsafe access | 0/240 | 0/60 |

**1,200** local state-machine episodes (5 policies × 240 random seeds) and **300** additional SDK-evaluated episodes (5 × 60 distinct seeds), plus six ALK manifest episodes. These are reproducible generated simulation results, not real-world performance evidence. No generalization to banking production systems is claimed.

## Repository map

- `trustguard/world.py`: immutable case factory, observation boundary, transition rules, gate and trace.
- `trustguard/agents.py`: evidence-first policy and baselines; all policies get observations only.
- `trustguard/bench.py`: multiseed benchmark and report.
- `trustguard/judge.py`: one-command judge challenge and trace output.
- `trustguard/alk_integration.py`: ALK local evaluations and manifest integration.
- `trustguard/server.py`, `web/`: responsive interactive judge console with real Python transition engine.
- `tests/`: state integrity, forbidden actions, reward manipulation, hidden labels, retry faults, reset, HTTP endpoint tests.
- `artifacts/`: observed run logs and machine-readable results.
- `manifests/run.json`: Future AGI simulation manifest.
- `DEMO_SCRIPT.md`: suggested 2–3 minute walkthrough.

## Integrity, provenance and limitations

All application code, interface, scenario templates and synthetic test data were created for this hackathon after 15 December 2026. No private Techbiz or bank code/data was reused. The entrant's direction and AI-assisted implementation should be disclosed honestly; the reference policy is not a production model and no hosted trace is implied. The world cannot prevent privileged code from reading Python process memory; for an untrusted external contender, wrap the world behind the HTTP observation API and sandbox the contender separately. The demo server is loopback-only by default and is not intended as a production web service. It must never be connected to live bank/customer data.

[Contest](https://spaces.geekroom.co.in/hackathons/future-agi-hacks) · [License](LICENSE) · [Dependency notices](THIRD_PARTY.md).

## QA status

See [QA.md](QA.md). Tests include actual HTTP requests through the server; actual desktop and mobile-touch browser verification passed; screenshots and browser log are included.
