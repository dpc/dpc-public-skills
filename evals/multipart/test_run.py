"""Verify the reviewer prompt without making a provider request."""

from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

from run import COMMON, reviewer_config, save


@unittest.skipUnless(shutil.which("tau"), "Tau is not on PATH")
class ReviewerPrompt(unittest.TestCase):
    def test_selected_bundle_supplies_common_instructions_and_reference_path(self):
        with TemporaryDirectory() as work:
            root = Path(work)
            bodies = {}
            for label, bom, fence in (("a", "\ufeff", "---"), ("b", "", "--- \t")):
                skill = root / label / "skills" / COMMON / "SKILL.md"
                skill.parent.mkdir(parents=True)
                bodies[label] = (
                    f'Bundle marker {label}: 📋 `{{{{role.name}}}}` and "quoted text".'
                    "\n\n---\n\nInstructions after the horizontal rule."
                )
                skill.write_text(
                    f"{bom}---\nname: {COMMON}\ndescription: Description.\n"
                    f"editor-notes: Not for the reviewer.\n{fence}\n\n"
                    f"{bodies[label]}\n", encoding="utf-8",
                )
            for label, other in (("a", "b"), ("b", "a")):
                with self.subTest(bundle=label):
                    bundle = root / label
                    config = bundle / "harness.yaml"
                    save(config, reviewer_config("test/fixture", bundle))
                    prompt = subprocess.check_output([
                        "tau", "--harness-config-file", config,
                        "--harness-state-dir", bundle / "state",
                        "--role", "reviewer", "--agents-dir", bundle,
                        "dev", "print-system-prompt",
                    ], cwd=root, encoding="utf-8", timeout=30)
                    self.assertIn(bodies[label], prompt)
                    self.assertNotIn(f"Bundle marker {other}:", prompt)
                    ref_path = "skills/multipart-review-prose/references/phrases.md"
                    self.assertIn(str(bundle / ref_path), prompt)
                    self.assertNotIn(str(root / other / ref_path), prompt)
                    self.assertNotIn("Not for the reviewer.", prompt)
