import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

import merged_prs
from stage_contributions import stage


class StageContributionsTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.source = Path(directory.name)
        self.destination = self.source / "assets" / "contributions"
        self.images = {
            "merged-prs.svg": merged_prs.chart({"apache/skywalking": 2}).encode(),
            "github-snake.svg": b'<svg xmlns="http://www.w3.org/2000/svg"><rect fill="blue"/></svg>',
            "github-snake-dark.svg": b'<svg xmlns="http://www.w3.org/2000/svg"><rect fill="white"/></svg>',
        }

    def test_copies_only_the_three_images_without_reencoding(self):
        for name, data in self.images.items():
            (self.source / name).write_bytes(data)
        (self.source / "extra.svg").write_bytes(b"unrelated")
        stage(self.source, self.destination)
        self.assertEqual({p.name: p.read_bytes() for p in self.destination.iterdir()}, self.images)

    def test_incomplete_or_invalid_batch_is_not_staged(self):
        for name in ("merged-prs.svg", "github-snake.svg"):
            (self.source / name).write_bytes(self.images[name])
        for data, error in [
            (None, ValueError),
            (b"<svg>", ElementTree.ParseError),
            (b"<html>Service unavailable</html>", ValueError),
            (b'<svg xmlns="http://www.w3.org/2000/svg"/>', ValueError),
        ]:
            with self.subTest(data=data):
                if data is not None:
                    (self.source / "github-snake-dark.svg").write_bytes(data)
                with self.assertRaises(error):
                    stage(self.source, self.destination)
                self.assertFalse(self.destination.exists())
