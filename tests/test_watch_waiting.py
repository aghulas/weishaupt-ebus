"""What `scripts/tools/watch-waiting.py` takes for an item that waits for an answer."""
import importlib.util
import unittest
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "watch_waiting", Path(__file__).resolve().parents[1] / "scripts" / "tools" / "watch-waiting.py")
watch = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(watch)


def said(who, when, key="created_at"):
    return {"user": {"login": who}, key: when}


class Waiting(unittest.TestCase):
    ITEM = {**said("someone", "2026-12-29T17:00:00Z"), "html_url": "link"}

    def test_a_new_item_without_a_comment_waits(self):
        who, when = watch.last_message(self.ITEM, [], [])
        self.assertTrue(watch.waiting(self.ITEM, who, when, {}))

    def test_answered_by_a_comment_or_a_review(self):
        for comments, reviews in (([said("aghulas", "2026-12-30T08:00:00Z")], []),
                                  ([], [said("aghulas", "2026-12-30T08:00:00Z", "submitted_at")])):
            who, when = watch.last_message(self.ITEM, comments, reviews)
            self.assertFalse(watch.waiting(self.ITEM, who, when, {}))

    def test_set_aside_until_the_next_message(self):
        aside = {"link": "2026-12-29T17:00:00Z"}
        self.assertFalse(watch.waiting(self.ITEM, *watch.last_message(self.ITEM, [], []), aside))
        later = watch.last_message(self.ITEM, [said("someone", "2026-12-31T09:00:00Z")], [])
        self.assertTrue(watch.waiting(self.ITEM, *later, aside))


if __name__ == "__main__":
    unittest.main()
