"""Unit tests for `write.trial` (scripts/metadata.py, schemas/metadata.schema.json, docs/archive/design-field-checks.md, tool 4):
the closed list of the settings a write trial may be made on."""
import copy
import json
import os
import unittest

import jsonschema

from test_scripts import SCHEMAS, md

WRITE = {"source": "ff", "risk": "comfort", "proof": "change-observed", "trial": {"step": 0.5}}


def entry(message="RoomNormalTemp", circuits=("fs1",), trial=None, **write):
    e = {"message": message, "circuits": list(circuits), "write": {**copy.deepcopy(WRITE), **write}}
    if trial is not None:
        e["write"]["trial"] = trial
    return e


class TestTrial(unittest.TestCase):
    def refused(self, e, why):
        self.assertTrue(any(why in p for p in md.trial_problems(e)), md.trial_problems(e))

    def test_what_is_taken(self):
        for e in (entry(), entry("RoomSetbackTemp", ("em2", "em8")),
                  entry("DHWSetpoint", ("fs2",), {"step": 1, "down": True}),
                  {"message": "SupplyMaxTemp", "circuits": ["ka"], "write": {"source": "ff"}}):
            self.assertEqual(md.trial_problems(e), [])

    def test_no_other_setting_and_no_other_device(self):
        for name in ("OperatingMode", "HeatingCircuitType", "HolidayStartDay", "LegionellaSetpoint", "SupplyMaxTemp",
                     "RoomFrostProtectionTemp", "DHWMaxTemp", None):
            self.refused(entry(name), "write.trial is only for")
        for circuit in ("ka", "bc1", "ga12", "fs9", "em", "em1"):
            self.refused(entry(circuits=("fs1", circuit)), "only for room units")
        self.refused({"message": "RoomNormalTemp", "write": WRITE}, "only for room units")

    def test_hot_water_never_hotter(self):
        self.refused(entry("DHWSetpoint", trial={"step": 1}), "never hotter")

    def test_only_a_settled_comfort_setting(self):
        self.refused(entry(risk="regulation"), "risk comfort")
        self.refused(entry(open=["copy-in-use"]), "risk comfort")

    def test_form(self):
        with open(os.path.join(SCHEMAS, "metadata.schema.json"), encoding="utf-8") as f:
            schema = json.load(f)
        name = next(k for k, v in schema["$defs"].items() if "trial" in v.get("properties", {}))
        check = jsonschema.Draft202012Validator(schema["$defs"][name]["properties"]["trial"])
        for bad in ({}, {"step": 0}, {"step": True}, {"step": "1"}, {"step": 1, "down": False}, {"step": 1, "up": True}, [], 1):
            self.refused(entry(trial=bad), "write.trial must be")
            self.assertFalse(check.is_valid(bad), bad)
        self.assertTrue(check.is_valid({"step": 0.5}) and check.is_valid({"step": 1, "down": True}))


if __name__ == "__main__":
    unittest.main()
