"""Unit tests for scripts/docker_lock.py: one bench at a time, checks together, never both."""
import os
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

SCRIPTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts")
sys.path.insert(0, SCRIPTS)
import docker_lock  # noqa: E402

HOLD = ("import sys, time; sys.path.insert(0, sys.argv[1]); import docker_lock\n"
        "with docker_lock.held('other', shared=sys.argv[2] == 'shared'):\n"
        "    print('held', flush=True); time.sleep(float(sys.argv[3]))")


class Lock(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        env = {"DOCKER_LOCK_FILE": os.path.join(self.tmp.name, "lock"), "DOCKER_LOCK": "1"}
        for p in (mock.patch.dict(os.environ, env), mock.patch.object(docker_lock, "POLL", 0.02)):
            p.start()
            self.addCleanup(p.stop)

    def other(self, mode, seconds):
        p = subprocess.Popen([sys.executable, "-c", HOLD, SCRIPTS, mode, str(seconds)],
                             stdout=subprocess.PIPE, text=True)
        self.addCleanup(p.stdout.close)
        self.addCleanup(p.wait)
        self.addCleanup(p.kill)
        self.assertEqual(p.stdout.readline(), "held\n")
        return p

    def wait(self, shared):
        said = []
        with docker_lock.held("mine", shared=shared, say=said.append) as waited:
            return waited, said

    def test_free(self):
        self.assertEqual(self.wait(False), (0.0, []))

    def test_checks_share(self):
        self.other("shared", 30)
        self.assertEqual(self.wait(True), (0.0, []))

    def test_a_bench_waits_for_a_bench_and_names_it(self):
        self.other("alone", 0.3)
        waited, said = self.wait(False)
        self.assertGreater(waited, 0)
        self.assertRegex(said[0], r"^\[lock\] mine: waiting for other \(process \d+, ")

    def test_a_bench_waits_for_a_check_and_a_check_for_a_bench(self):
        for mode, shared in (("shared", False), ("alone", True)):
            self.other(mode, 0.3)
            self.assertGreater(self.wait(shared)[0], 0, mode)

    def test_a_killed_holder_frees_it(self):
        p = self.other("alone", 60)
        p.kill()
        p.wait()
        start = time.monotonic()
        self.wait(False)
        self.assertLess(time.monotonic() - start, 5)

    def test_off(self):
        self.other("alone", 30)
        with mock.patch.dict(os.environ, {"DOCKER_LOCK": "0"}):
            self.assertEqual(self.wait(False), (0.0, []))


if __name__ == "__main__":
    unittest.main()
