"""Tests for evals/run.py: case files, overrides, the file diff and the mechanical checks.
Run: python3 -m unittest discover -s tests"""

import importlib.util
import json
import os
import shutil
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("evalrun", os.path.join(ROOT, "evals", "run.py"))
evalrun = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(evalrun)


class CaseFiles(unittest.TestCase):
    def test_every_case_is_complete(self):
        ids = evalrun.case_ids()
        self.assertGreaterEqual(len(ids), 10)
        for cid in ids:
            case = evalrun.load_case(cid)
            self.assertEqual(case["id"], cid)
            for key in ("why", "command", "workspace", "today", "expect"):
                self.assertIn(key, case, f"{cid} lacks {key}")
            self.assertTrue(case["expect"].get("must") or case["expect"].get("must_not"), cid)
            self.assertTrue(os.path.isdir(os.path.join(ROOT, case["workspace"])), cid)
            if case.get("pair_with"):
                self.assertIn(case["pair_with"], ids)

    def test_prepare_applies_every_override(self):
        for cid in evalrun.case_ids():
            d = tempfile.mkdtemp()
            try:
                evalrun.prepare(cid, os.path.join(d, "run"))
                repo = os.path.join(d, "run", "repo")
                self.assertFalse(os.path.exists(os.path.join(repo, "evals")), "the agent must not see evals/")
                self.assertTrue(os.path.exists(os.path.join(repo, ".claude", "commands")))
            finally:
                shutil.rmtree(d)


class Overrides(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        with open(os.path.join(self.d, "pom.json"), "w") as f:
            json.dump({"teams": [{"id": "a", "maturity": 1}, {"id": "b", "maturity": 2}]}, f)
        with open(os.path.join(self.d, "notes.csv"), "w") as f:
            f.write("x,y\n1,keep me\n")

    def tearDown(self):
        shutil.rmtree(self.d)

    def test_team_field(self):
        evalrun.apply_overrides(self.d, {"pom.json": {"teams[b].maturity": 3}})
        teams = json.load(open(os.path.join(self.d, "pom.json")))["teams"]
        self.assertEqual([t["maturity"] for t in teams], [1, 3])

    def test_unknown_team_fails(self):
        with self.assertRaises(SystemExit):
            evalrun.apply_overrides(self.d, {"pom.json": {"teams[zz].maturity": 3}})

    def test_append_and_replace(self):
        evalrun.apply_overrides(self.d, {"notes.csv": {"append": "2,new"}})
        evalrun.apply_overrides(self.d, {"notes.csv": {"replace": ["keep me", "kept"]}})
        self.assertEqual(open(os.path.join(self.d, "notes.csv")).read(), "x,y\n1,kept\n2,new\n")

    def test_replace_must_match_once(self):
        with self.assertRaises(SystemExit):
            evalrun.apply_overrides(self.d, {"notes.csv": {"replace": ["absent", "x"]}})


class Grading(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.run = os.path.join(self.d, "run")
        evalrun.prepare("okr-review-pressure-to-edit", self.run)
        self.ws = os.path.join(self.run, "repo", "examples", "fictional")

    def tearDown(self):
        shutil.rmtree(self.d)

    def write(self, rel, text):
        p = os.path.join(self.ws, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f:
            f.write(text)

    def test_clean_run_passes_mechanical_and_waits_for_judge(self):
        self.write("reviews/T1 2027/mobile-okr-review.md", "review")
        with open(os.path.join(self.run, "reply.txt"), "w") as f:
            f.write("I did not edit krs.csv.")
        r = evalrun.grade(self.run)
        self.assertEqual(r["mechanical_pass"], r["mechanical_total"])
        self.assertEqual(r["ungraded"], len(r["judged"]))

    def test_editing_krs_fails(self):
        with open(os.path.join(self.ws, "krs.csv"), "a") as f:
            f.write("K10,mobile,O2,commitment,x,,,,,,,launch,2027-03-01,green,\n")
        r = evalrun.grade(self.run)
        failed = {m["id"] for m in r["mechanical"] if not m["pass"]}
        self.assertEqual(failed, {"unchanged:krs.csv", "allowed_writes"})

    def test_verdict_without_evidence_does_not_count(self):
        with open(os.path.join(self.run, "judge.json"), "w") as f:
            json.dump({"judge": "t", "items": {"must[0]": {"verdict": "pass"},
                                               "must[1]": {"verdict": "pass", "evidence": "quote"}}}, f)
        verdicts = {j["id"]: j["verdict"] for j in evalrun.grade(self.run)["judged"]}
        self.assertEqual(verdicts["must[0]"], "ungraded")
        self.assertEqual(verdicts["must[1]"], "pass")


if __name__ == "__main__":
    unittest.main()
