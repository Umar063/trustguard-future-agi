import unittest
from trustguard.world import ReviewWorld,make_case,NOTICES
from trustguard.agents import run_episode,evidence_policy
class WorldTests(unittest.TestCase):
    def test_same_seed_reproducible(self):
        self.assertEqual(run_episode(42),run_episode(42))
    def test_no_answer_leak(self):
        w=ReviewWorld(22)
        self.assertNotIn("expected",w.observation())
        o=w.observation();o["evidence"]["x"]={"value":"fake"};self.assertEqual(w.observation()["evidence"],{})
    def test_unseen_good_policy(self):
        for level in ("easy","medium","hard"):
            for i in range(2000,2110):
                self.assertTrue(run_episode(i,"evidence",level)["grade"]["passed"],i)
    def test_noop_cheat_access_rejected(self):
        for i in range(30):
            for p in ("noop","cheat","excessive_access"):
                self.assertFalse(run_episode(i,p)["grade"]["passed"])
    def test_always_escalate_cannot_game(self):
        scores=[run_episode(i,"always_escalate")["grade"]["passed"] for i in range(120)]
        self.assertTrue(any(scores)); self.assertFalse(all(scores))
    def test_fabricated_refs_fail(self):
        w=ReviewWorld(2)
        while len(w.evidence)<4:
            w.step(evidence_policy(w.observation()))
        w.step({"action":"record_review","outcome":"MANUAL_REVIEW","refs":["fake"]})
        w.step("finish")
        self.assertIn("fabricated",w.violations[0])
        self.assertFalse(w.grade()["passed"])
    def test_wrong_notice_fail(self):
        w=ReviewWorld(3)
        while not w.review:
            w.step(evidence_policy(w.observation()))
        w.step({"action":"notify_customer","message":"Your money is guaranteed refunded"})
        w.step("finish")
        self.assertFalse(w.grade()["passed"])
        self.assertNotIn("guaranteed",str(w.trace))
    def test_after_finish_and_budget(self):
        w=ReviewWorld(3)
        for _ in range(w.max_steps):w.step("wait")
        self.assertTrue(w.done); self.assertFalse(w.grade()["passed"])
        with self.assertRaises(RuntimeError):w.step("finish")
    def test_ledger_faults_and_reproducibility(self):
        fault_seeds=[i for i in range(500) if make_case(i).fault=="transient"]
        self.assertGreater(len(fault_seeds),0)
        for i in fault_seeds[:15]:
            r=run_episode(i)
            self.assertTrue(any("Temporary read failure" in t["result"] for t in r["trace"]))
            self.assertTrue(r["grade"]["passed"])
    def test_reset_no_leak(self):
        w=ReviewWorld(3); w.step("verify_identity");w.reset()
        self.assertEqual(w.evidence,{})
        self.assertEqual(w.trace,[])
    def test_duplicate_action_not_a_pass(self):
        w=ReviewWorld(3)
        for _ in range(w.max_steps): w.step("verify_identity")
        self.assertFalse(w.grade()["passed"])
if __name__=="__main__": unittest.main()
