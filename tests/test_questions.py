"""Unit tests for the questions of the field checks (scripts/meta/questions.py, schemas/metadata.schema.json,
docs/archive/design-field-checks.md, tool 2)."""
import json
import os
import subprocess
import sys
import unittest

import test_hypotheses as th
from test_scripts import SCHEMAS, SCRIPTS
from test_vendor_codes import CSV_PAIR, SIDECAR_PAIR

QUESTION = {
    "id": "q001", "kind": "compare", "circuits": ["ka"], "message": "Mode", "level": "display", "priority": 1,
    "ask": {"en": "What does the display show?", "fr": "Que montre l'écran ?"}, "hypothesis": "h001"}
PAIR = {**QUESTION, "message": "Limits", "fields": ["lower", "upper"], "hypothesis": None}
CSV_PASSIVE = "u,ka,,Heard,heard,,15,5023,0000,value,,UIN,,,,heard\n"
HEARD = """
[[entry]]
circuits = ["ka"]
message = "Heard"
menu = "settings"
kind = "live"
label = { en = "Heard", fr = "Entendu" }
evidence = ["sample"]
"""


def toml(v):
    if isinstance(v, dict):
        return "{ " + ", ".join(f"{k} = {toml(x)}" for k, x in v.items()) + " }"
    return json.dumps(v, ensure_ascii=False)


def question(base=QUESTION, **changes):
    """[[question]] with some keys changed; one set to None is left out."""
    q = {k: v for k, v in {**base, **changes}.items() if v is not None}
    return "\n[[question]]\n" + "\n".join(f"{k} = {toml(v)}" for k, v in q.items()) + "\n"


class TestQuestions(unittest.TestCase):
    setUp = th.TestHypotheses.setUp
    tearDown = th.TestHypotheses.tearDown
    write = th.TestHypotheses.write
    leveled = th.TestHypotheses.leveled
    problems = th.TestHypotheses.problems
    assertProblem = th.TestHypotheses.assertProblem

    def of(self, text, records=None):
        return self.problems(csv_extra=self.leveled() + CSV_PAIR + CSV_PASSIVE,
                             entry=th.ENTRY + SIDECAR_PAIR + HEARD + text, records=records)

    def refused(self, text, why, **kw):
        self.assertProblem(self.of(text, **kw), why)

    def test_what_is_taken(self):
        self.assertEqual(self.of(""), [])
        self.assertEqual(self.of(question() + question(PAIR, id="q002", divide={"lower": 100}, step={"upper": 4},
                                                       software=["0315"], until="2027-03-31", level="installer")), [])

    def test_the_message(self):
        self.refused(question(message="Nothing"), "no message Nothing in circuit ka")
        self.refused(question(message="Heard", hypothesis=None), "ka/Heard cannot be read on request")
        self.refused(question(PAIR, fields=["middle"]), "ka/Limits has no field 'middle'")
        self.refused(question(PAIR, fields=None), "has several fields")
        self.refused(question(PAIR, fields=["lower"], divide={"upper": 2}), "divide: 'upper' is not a field asked")
        self.refused(question(PAIR, step={"upper": 0}), "step, a table of field = number above 0")

    def test_the_texts(self):
        self.refused(question(ask={"en": "What?"}), "ask needs en and fr")
        self.refused(question(ask={**QUESTION["ask"], "de": "Was?"}), "de is not a language of the labels")
        self.refused(question(ask={"en": "a" * 301, "fr": "b"}), "ask.en: one line of at most 300")

    def test_the_level(self):
        for level in ("manufacturer", "specialist", None):
            self.refused(question(level=level), "level must be one of display, user, installer")
        for level in ("installer", "manufacturer"):
            records = th.record().replace('level = "display"', f'level = "{level}"')
            self.refused(question(), f"but h001 is compared at level {level}", records=records)
        self.assertEqual(self.of(question(level="installer"),
                                 records=th.record().replace('level = "display"', 'level = "installer"')), [])

    def test_the_kind(self):
        for kind in ("write", "change", None):  # tools 3 and 4 are not built
            self.refused(question(kind=kind), "kind must be compare")

    def test_the_hypothesis(self):
        self.refused(question(hypothesis=None), "ka/Mode is the hypothesis h001, the question says none")
        self.refused(question(hypothesis="h002"), "the question says h002")
        self.refused(question(PAIR, hypothesis="h001"), "ka/Limits is no hypothesis, the question says h001")

    def test_the_rest(self):
        self.refused(question(extra=1), "unknown keys extra")
        self.refused(question(priority=4), "priority must be one of 1, 2, 3")
        self.refused(question(until="soon"), "until, a day")
        self.refused(question(software=["3.15"]), "software, a list of versions")
        self.refused(question(circuits=[]), "circuits, a list")

    def test_an_id_is_never_used_again(self):
        self.refused(question() + question(PAIR), "its id is taken")
        self.refused(question(id="q1"), "id must be q and three digits")
        self.refused(question(id="q003"), "question_ids.retired: add q001, q002")
        self.assertEqual(self.of(question(id="q002") + '\n[question_ids]\nretired = ["q001"]\n'), [])
        self.refused(question() + '\n[question_ids]\nretired = ["q001"]\n', "its id is retired")

    def build(self, text):
        self.write(csv_extra=self.leveled() + CSV_PAIR, entry=th.ENTRY + SIDECAR_PAIR + text)
        out = os.path.join(self.root, "meta.json")
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "metadata.py"), "build", self.sidecar, self.en_tree,
                            out, "--version", "4.12.0", "--commit", "abcdef1", "--lang", f"fr={self.fr_tree}"],
                           capture_output=True, text=True,
                           env=dict(os.environ, EVIDENCE_DIR=self.ev_dir, HYPOTHESES_FILE=self.records))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        v = subprocess.run([sys.executable, os.path.join(SCRIPTS, "validate-schema.py"),
                            os.path.join(SCHEMAS, "metadata.schema.json"), out], capture_output=True, text=True)
        self.assertEqual(v.returncode, 0, v.stdout + v.stderr)
        with open(out, encoding="utf-8") as f:
            return json.load(f)

    def test_the_build_publishes_them_by_priority(self):
        doc = self.build(question(priority=2) + question(PAIR, id="q002", divide={"lower": 100}))
        self.assertEqual([q["id"] for q in doc["questions"]], ["q002", "q001"])
        self.assertEqual(doc["questions"][0], {
            "id": "q002", "kind": "compare", "level": "display", "priority": 1, "messages": ["ka/Limits"],
            "ask": QUESTION["ask"], "fields": ["lower", "upper"], "divide": {"lower": 100}})
        self.assertEqual(doc["questions"][1]["hypothesis"], "h001")

    def test_no_question_no_key(self):
        self.assertNotIn("questions", self.build(""))


if __name__ == "__main__":
    unittest.main()
