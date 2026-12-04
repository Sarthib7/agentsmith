"""Tests for scripts/lint-agent-text.py.

Each check has a negative control: a fixture with a real violation must
fail, and the current tree must pass. A check that cannot fail on a
violation proves nothing.
"""
import importlib.util
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

LINT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "lint-agent-text.py"
spec = importlib.util.spec_from_file_location("lint_agent_text", LINT_PATH)
lint = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lint)


class DirNameMapTests(unittest.TestCase):
    def test_current_tree_passes(self):
        self.assertEqual(lint.check_dir_name_map(), [])

    def test_known_exceptions_are_exact(self):
        self.assertEqual(
            lint.DIR_NAME_EXCEPTIONS,
            {"spec-build": "build", "tempo-request": "tempo"},
        )

    def test_unexpected_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            skill = Path(directory) / "skills" / "renamed"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text(
                "---\nname: something-else\ndescription: Fixture skill.\n---\n",
                encoding="utf-8",
            )
            (Path(directory) / "my-skills").mkdir()
            with mock.patch.object(
                lint, "SKILLS_ROOTS", (str(Path(directory) / "skills"),
                                      str(Path(directory) / "my-skills"))
            ):
                errors = lint.check_dir_name_map()
        self.assertEqual(len(errors), 1)
        self.assertIn("dir-name-map", errors[0])
        self.assertIn("renamed", errors[0])


class BannedDashTests(unittest.TestCase):
    def test_current_tree_passes(self):
        self.assertEqual(lint.check_no_banned_dash(), [])

    def test_bare_em_dash_fails(self):
        self.assertTrue(lint.lint_text_for_dashes("one \u2014 two\n"))

    def test_bare_en_dash_fails(self):
        self.assertTrue(lint.lint_text_for_dashes("pages 3\u20136\n"))

    def test_dashes_inside_code_pass(self):
        self.assertFalse(lint.lint_text_for_dashes("Catch spaced ` \u2014 ` too.\n"))
        self.assertFalse(
            lint.lint_text_for_dashes("```\nrule \u2014 example\n```\n")
        )


class ContractFieldTests(unittest.TestCase):
    def test_current_workflow_passes(self):
        self.assertEqual(lint.check_contract_fields(), [])

    def test_removed_field_fails(self):
        text = lint.CONTRACT_FILE and Path(lint.CONTRACT_FILE).read_text(
            encoding="utf-8"
        )
        tampered = text.replace("Severity: Low | Medium | High | Critical", "")
        missing = lint.missing_contract_fields(tampered)
        self.assertIn(
            ("blocker", "Severity: Low | Medium | High | Critical"), missing
        )

    def test_each_contract_has_fields(self):
        for contract in ("blocker", "decision", "interface", "status"):
            self.assertTrue(lint.CONTRACT_FIELDS[contract], contract)


if __name__ == "__main__":
    unittest.main()
