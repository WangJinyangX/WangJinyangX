import io
import json
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree

import merged_prs


def pull(repo, number):
    return {
        "repository_url": f"https://api.github.com/repos/{repo}",
        "number": number,
        "user": {"login": "WangJinyangX"},
        "created_at": "2026-01-01T12:00:00Z",
        "pull_request": {"merged_at": "2026-01-02T12:00:00Z"},
    }


def response(total, items, incomplete=False):
    payload = {"total_count": total, "items": items, "incomplete_results": incomplete}
    return io.BytesIO(json.dumps(payload).encode())


class MergedPRsTest(unittest.TestCase):
    @patch.object(merged_prs, "urlopen")
    def test_discovers_new_upstreams_across_pages(self, fetch):
        fetch.side_effect = [
            response(101, [pull("alpha/tools", n) for n in range(1, 101)]),
            response(101, [pull("beta/tools", 1)]),
        ]
        self.assertEqual(merged_prs.discover(), {"alpha/tools": 100, "beta/tools": 1})
        queries = [parse_qs(urlsplit(call.args[0].full_url).query) for call in fetch.call_args_list]
        self.assertEqual([q["page"][0] for q in queries], ["1", "2"])
        for query in queries:
            self.assertLessEqual(
                {"author:WangJinyangX", "is:pr", "is:merged", "is:public", "-user:WangJinyangX"},
                set(query["q"][0].split()),
            )

    @patch.object(merged_prs, "urlopen")
    def test_counts_each_pr_once_across_the_search_limit(self, fetch):
        items = [pull("alpha/tools", n) for n in range(1, 1002)]
        for item in items[-2:]:
            item["created_at"] = "2026-01-01T13:00:00Z"
        pages = [response(1001, items[i:i + 100]) for i in range(0, 1000, 100)]
        fetch.side_effect = pages + [response(2, items[-2:])]
        self.assertEqual(merged_prs.discover(), {"alpha/tools": 1001})
        last = parse_qs(urlsplit(fetch.call_args.args[0].full_url).query)
        self.assertIn("created:>=2026-01-01T13:00:00Z", last["q"][0].split())
        self.assertEqual(last["page"], ["1"])

    @patch.object(merged_prs, "urlopen")
    def test_rejects_incomplete_search(self, fetch):
        fetch.return_value = response(1, [pull("alpha/tools", 1)], incomplete=True)
        with self.assertRaises(RuntimeError):
            merged_prs.discover()

    @patch.object(merged_prs, "avatar", return_value=None)
    def test_chart_keeps_all_totals_when_grouping_smaller_projects(self, avatar):
        counts = {f"org/project-{i}": i for i in range(2, 12)}
        svg = ElementTree.fromstring(merged_prs.chart(counts))
        labels = ["".join(node.itertext()).strip() for node in svg.findall(".//{*}text")]
        self.assertIn("65 Merged PRs · 10 Projects", labels)
        rows = svg.findall(".//{*}g[{*}title]")
        names = [row.find("{*}text").text for row in rows]
        self.assertEqual(names, [f"project-{i}" for i in range(11, 3, -1)] + ["Others"])
        self.assertEqual([int(s) for s in labels if s.isdigit()], [11, 10, 9, 8, 7, 6, 5, 4, 5])
        for row in rows[:-1]:
            self.assertIsNotNone(row.find("{*}path"))
        self.assertTrue(avatar.called)


if __name__ == "__main__":
    unittest.main()
