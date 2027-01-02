"""Unit tests for the modules split out of bench.py and toolsim.py, and for scripts/sync_shared.py."""
import contextlib
import io
import os
import re
import sys
import tempfile
import types
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS)
import bench  # noqa: E402
import bench_cache  # noqa: E402
import bench_checks  # noqa: E402
import sync_shared  # noqa: E402
import toolsim  # noqa: E402


class Ebusd:
    def __init__(self, answer):
        self.answer = answer

    def logs(self):
        return ""

    def ask(self, command):
        return self.answer


class CheckRun(unittest.TestCase):
    def run_one(self, answer, holders=("ob/Status",)):
        profile = types.SimpleNamespace(expected_reads=[("ob", "Guess", {"evidence": "e"})], devices={})
        msgs = {"ob/Guess": {"levels": {"r": "NOT_YET_CONFIRMED"}, "fields": []}}
        with mock.patch.object(bench, "settle", lambda *a, **k: {"08": "log"}), \
                mock.patch.object(bench, "loaded_file", lambda log: "x/08.a.ob.csv"), \
                mock.patch.object(bench, "status_holders", lambda e: list(holders)):
            return bench.check_run(Ebusd(answer), profile, {"status": {"message": "ob/Status"}}, None, msgs)

    def test_the_bench_module_is_found_when_imported(self):
        self.assertIs(bench_checks._bn(), bench)

    def test_the_result_names_the_holders_as_the_summary_reads_them(self):
        result, bad = self.run_one("ERR: element not found")
        self.assertEqual(bad, [])
        self.assertEqual(result["status_holders"], ["ob/Status"])

    def test_a_hypothesis_that_answers_and_another_holder_are_reported(self):
        _, bad = self.run_one("ob Guess value=1", holders=())
        self.assertEqual(len(bad), 2, bad)


class CacheKey(unittest.TestCase):
    def test_every_module_split_out_of_the_bench_is_in_the_key(self):
        def imports(name):
            with open(os.path.join(SCRIPTS, name), encoding="utf-8") as f:
                text = f.read()
            found = re.findall(r"^from (bench_checks|meta(?:\.\w+)?) import", text, re.M)
            return {m.replace(".", "/") + ".py" for m in found if m != "meta"}

        needed = imports("bench.py") | imports("metadata.py")
        self.assertIn("bench_checks.py", needed)
        self.assertIn("meta/builder.py", needed)
        self.assertEqual(needed - set(bench_cache.CODE), set())


class ToolReadings(unittest.TestCase):
    def test_none_means_no_reading_and_the_default_is_the_file(self):
        self.assertEqual(toolsim.tool_readings(None), [])
        self.assertTrue(toolsim.tool_readings())


class SyncShared(unittest.TestCase):
    def test_the_named_side_wins_even_when_older(self):
        with tempfile.TemporaryDirectory() as ha, tempfile.TemporaryDirectory() as w2m:
            for folder, text, stamp in ((ha, "ha", 1000), (w2m, "w2m", 2000)):
                for name in sync_shared.EXACT_PARITY:
                    path = os.path.join(folder, name)
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(text)
                    os.utime(path, (stamp, stamp))
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(sync_shared.main(["--ha", ha, "--w2m", w2m]), 1)
                self.assertEqual(sync_shared.main(["--sync-from", "ha", "--ha", ha, "--w2m", w2m]), 0)
                self.assertEqual(sync_shared.main(["--ha", ha, "--w2m", w2m]), 0)
            with open(os.path.join(w2m, sync_shared.EXACT_PARITY[0]), encoding="utf-8") as f:
                self.assertEqual(f.read(), "ha")


if __name__ == "__main__":
    unittest.main()
