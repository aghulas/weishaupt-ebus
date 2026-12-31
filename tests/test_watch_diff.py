"""The outside watch reports every message since the previous run, not only the last ones."""
import importlib.util
import unittest
from pathlib import Path
from unittest import mock

PATH = Path(__file__).resolve().parents[1] / "scripts/tools/watch-diff.py"
spec = importlib.util.spec_from_file_location("watch_diff", PATH)
watch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(watch)


def note(i, who, updated="2026-01-01T00:00:00Z"):
    return {"id": i, "user": {"login": who}, "html_url": f"https://example.test/1#issuecomment-{i}",
            "updated_at": updated}


class Threads(unittest.TestCase):
    def test_repo_message_under_more_than_five_of_ours(self):
        notes = [note(i, "aghulas") for i in range(20, 14, -1)] + [note(14, "visitor"), note(13, "aghulas")]
        old = {"comments": ["aghulas https://example.test/1#issuecomment-13"]}

        def gh(_, path):
            if "/issues/comments" in path:
                return notes
            return [] if "/issues?" in path else {"pushed_at": "x"}
        with mock.patch.object(watch, "gh", gh):
            fp, new, _ = watch.repo_activity("o/r", old)
        self.assertEqual(len(fp["comments"]), 5)
        self.assertEqual(len(new), 7)
        self.assertEqual(new[0].split()[0], "visitor")

    def test_repo_reads_further_pages(self):
        notes = [note(i, "visitor") for i in range(250, 0, -1)]

        def gh(_, path):
            if "/issues/comments" in path:
                page = int(path.rsplit("=", 1)[1])
                return notes[(page - 1) * 100:page * 100]
            return [] if "/issues?" in path else {"pushed_at": "x"}
        with mock.patch.object(watch, "gh", gh):
            _, new, _ = watch.repo_activity("o/r", {"comments": ["a https://example.test/1#issuecomment-100"]})
        self.assertEqual(len(new), 150)

    def test_issue_message_under_our_answer(self):
        notes = [note(i, "aghulas") for i in range(1, 121)] + [note(121, "visitor"), note(122, "aghulas")]

        def gh(_, path):
            if "/comments?" in path:
                page = int(path.rsplit("=", 1)[1])
                return notes[(page - 1) * 100:page * 100]
            return {"state": "open", "comments": len(notes), "user": {"login": "x"}, "html_url": "u"}
        with mock.patch.object(watch, "gh", gh):
            fp, new, _ = watch.issue("o/r#1", {"url": "https://example.test/1#issuecomment-120"})
        self.assertEqual(fp["last_by"], "aghulas")
        self.assertEqual([m.split()[0] for m in new], ["visitor", "aghulas"])

    def test_issue_closed_without_a_comment(self):
        def gh(_, path):
            return {"state": "closed", "comments": 0, "user": {"login": "aghulas"}, "html_url": "u",
                    "closed_by": {"login": "maintainer"}}
        with mock.patch.object(watch, "gh", gh):
            self.assertEqual(watch.issue("o/r#1", {"state": "open"})[1], ["maintainer u closed"])
            self.assertEqual(watch.issue("o/r#1", {"state": "closed"})[1], [])

    def test_discourse_posts_after_the_twentieth(self):
        posts = [{"id": i, "post_number": i, "username": "visitor" if i == 21 else "aghulas"} for i in range(1, 23)]

        def http_json(url):
            page = posts[:20] if url.endswith("/7.json") else [p for p in posts if f"post_ids[]={p['id']}" in url.split("?")[1].split("&")]
            return {"posts_count": 22, "post_stream": {"posts": page, "stream": [p["id"] for p in posts]}}
        for old in ({"posts": 20}, {"posts": 20, "last_id": 20}):
            with mock.patch.object(watch, "http_json", http_json):
                fp, new, _ = watch.discourse("https://f.test", "7", old)
            self.assertEqual(fp["last_by"], "aghulas")
            self.assertEqual(new, ["visitor https://f.test/t/7/21", "aghulas https://f.test/t/7/22"])


class Edited(unittest.TestCase):
    AT = "2026-02-01T00:00:00Z"
    LATER = "2026-02-02T00:00:00Z"

    def test_issue_and_repo_comments(self):
        notes = [note(1, "visitor", self.LATER), note(2, "visitor"), note(3, "aghulas"), note(4, "visitor", self.LATER)]

        def gh(_, path):
            if "/issues/comments" in path:
                return notes[::-1]
            if "/comments?" in path:
                return notes
            if "/issues?" in path:
                return []
            return {"pushed_at": "x", "state": "open", "comments": 4, "user": {"login": "x"}, "html_url": "u"}
        with mock.patch.object(watch, "gh", gh):
            for read, ref in ((watch.issue, "o/r#1"), (watch.repo_activity, "o/r")):
                old = {"url": "https://example.test/1#issuecomment-3"}
                _, new, edited = read(ref, old, self.AT)
                self.assertEqual((len(new), edited), (1, ["visitor https://example.test/1#issuecomment-1"]))
                self.assertEqual(read(ref, old)[2], [])

    def test_discussion(self):
        def m(i, edited):
            return {"databaseId": i, "lastEditedAt": edited, "author": {"login": "visitor"}, "url": f"u{i}"}
        node = {**m(1, None), "replies": {"totalCount": 2, "nodes": [m(2, self.LATER), m(3, "2026-01-02T00:00:00Z")]}}
        answer = {"data": {"repository": {"discussion": {"comments": {"totalCount": 1, "nodes": [node]}}}}}
        with mock.patch.object(watch, "gh", lambda *_: answer):
            _, new, edited = watch.discussion("o/r#1", {"last_id": 3}, self.AT)
        self.assertEqual((new, edited), ([], ["visitor u2"]))

    def test_discourse(self):
        posts = [{"id": i, "post_number": i, "username": "visitor", "version": 2 if i == 1 else 1, "updated_at": self.LATER}
                 for i in (1, 2)]
        page = {"posts_count": 2, "post_stream": {"posts": posts, "stream": [1, 2]}}
        with mock.patch.object(watch, "http_json", lambda _: page):
            _, new, edited = watch.discourse("https://f.test", "7", {"posts": 2, "last_id": 2}, self.AT)
        self.assertEqual((new, edited), ([], ["visitor https://f.test/t/7/1"]))


class Feed(unittest.TestCase):
    RSS = "".join(f"<item><title>{t}</title><link>https://forum.test/index.php?topic=1.msg{n}#msg{n}</link>"
                  f"<description><![CDATA[{d}]]></description></item>"
                  for n, t, d in [(30, "Aw: Klima", "nichts"), (20, "Aw: Heizung", "eine Weishaupt WTC"),
                                  (10, "ebusd am Kessel", "alt")])

    def read(self, old=None):
        with mock.patch.object(watch, "http_text", lambda _: self.RSS):
            return watch.feed("u", ["weishaupt", "ebusd"], old)

    def test_only_items_that_name_a_word(self):
        fp, new, _ = self.read()
        self.assertEqual(fp["last_id"], 20)
        self.assertEqual([m.split()[1].rsplit("msg", 1)[1] for m in new], ["10", "20"])

    def test_nothing_new_keeps_the_fingerprint(self):
        fp, _, _ = self.read()
        again, new, _ = self.read(fp)
        self.assertEqual((again, new), (fp, []))

    def test_items_gone_from_the_feed_keep_the_fingerprint(self):
        old = {"last_id": 40, "url": "x"}
        fp, new, _ = self.read(old)
        self.assertEqual((fp, new), (old, []))


if __name__ == "__main__":
    unittest.main()
