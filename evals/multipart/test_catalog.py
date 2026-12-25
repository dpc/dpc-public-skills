"""Exercise the fixture catalog with Python and Git, without a provider."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from fixture import PROJECTS, git, materialize


class Catalog(unittest.TestCase):
    def test_independent_histories(self):
        for project in PROJECTS.iterdir():
            with TemporaryDirectory() as work:
                root = Path(work)
                base, _ = materialize(project.name, root / "base")
                for case in (project / "cases").iterdir():
                    name = f"{project.name}/{case.name}"
                    with self.subTest(name):
                        repo = root / case.name
                        ids = materialize(name, repo)
                        self.assertEqual(ids[0], base)
                        self.assertEqual(ids, materialize(name, root / "second" / case.name))
                        self.assertEqual(git(repo, "rev-list", "HEAD").splitlines(), list(reversed(ids)))
                        self.assertFalse(git(repo, "status", "--porcelain"))
                        self.assertFalse(git(repo, "remote"))
                        self.assertFalse((repo / ".git/objects/info/alternates").exists())
                        self.assertTrue((case / "request.txt").read_text().strip())
                        rubric = json.loads((case / "expect.yaml").read_text())
                        self.assertTrue(rubric["purpose"].strip())
                        self.assertIn(rubric["verdict"], ("PASS", "FAIL"))
                        self.assertTrue(rubric["routing"])
                        for route in rubric["routing"]:
                            self.assertIn(route["mode"], ("direct", "coordinated"))
                            categories = route["categories"]
                            self.assertIsInstance(categories, list)
                            self.assertEqual(len(categories), len(set(categories)))
                            if route["mode"] == "direct":
                                self.assertLessEqual(len(categories), 3)
                            else:
                                self.assertTrue(categories)
                        self.assertTrue(rubric["forbidden"])
                        self.assertNotEqual(bool(rubric["required"]), rubric["verdict"] == "PASS")
                        for private in ("expect.yaml", "request.txt", "change.patch"):
                            self.assertFalse((repo / private).exists())
