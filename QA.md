# Verification report
Environment: Python 3.12.16, ALK 0.3.8 installed in isolated virtual environment; Node JS syntax check.

| Test | Actual result |
|---|---|
| Python state and HTTP suite | 14/14 PASS |
| State-machine benchmark | 1,200 complete episodes; evidence 240/240, no-op 0/240, forged 0/240, unsafe access 0/240, always-escalate 94/240 |
| Future AGI ALK local metrics | 300 episodes; evidence 60/60, no-op 0/60, forged 0/60, unsafe access 0/60, always-escalate 25/60 |
| Future AGI ALK simulation manifest | 6 complete callback episodes; all six expected positive/negative outcomes verified |
| Local HTTP assets + new, step, auto, benchmark | PASS for endpoint integration and auth-free synthetic world viewer |
| JS syntax | PASS (node --check) |
| Browser visual and mobile test | PASS on actual Chromium using locally installed test runtime: desktop 1440×1120 good agent PASS, cheater FAIL, benchmark displayed and three real ALK metrics visible; no page errors. Mobile touch 390×844 PASS, no horizontal overflow. See artifacts/demo-pass.png, demo-bench.png, demo-mobile.png and browser-qa.log. |
| Future AGI Cloud / hosting | Not run; local open-source ALK only. |
| Real data / live payments | Not used or applicable. |

See machine-readable artifacts, not only this summary. The evidence agent is an explicit reference policy for a generated training world; no model performance guarantee is asserted.
