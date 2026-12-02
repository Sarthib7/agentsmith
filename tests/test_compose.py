"""Check that module fragments compose back to the canonical rules file."""
import contextlib
import importlib.util
import io
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
COMPOSE_PATH = ROOT / "scripts" / "compose.py"
spec = importlib.util.spec_from_file_location("compose", COMPOSE_PATH)
compose = importlib.util.module_from_spec(spec)
spec.loader.exec_module(compose)

LIVE_RULES = pathlib.Path.home() / "AGENTS.md"


def manifest(module_id, order, requires=(), targets=("claude",), fragment="text\n"):
    return {
        "id": module_id,
        "version": "1.0.0",
        "kind": "policy",
        "order": order,
        "requires": list(requires),
        "provides": [f"policy:{module_id}"],
        "targets": list(targets),
        "enabled": True,
        "fragment": fragment,
    }


class ComposeTests(unittest.TestCase):
    def test_manifests_validate(self):
        modules = compose.validate(compose.load_modules())
        self.assertEqual(len(modules), 10)
        self.assertEqual(
            [module["order"] for module in modules], sorted(module["order"] for module in modules)
        )

    def test_render_is_deterministic(self):
        modules = compose.load_modules()
        self.assertEqual(compose.render(modules), compose.render(modules))

    def test_render_matches_committed_build(self):
        modules = compose.validate(compose.load_modules())
        for name in compose.TARGET_FILES["claude"]:
            path = compose.DEFAULT_OUT / name
            with self.subTest(name=name):
                self.assertTrue(path.exists(), f"{path} is missing; run scripts/compose.py")
                self.assertEqual(path.read_text(encoding="utf-8"), compose.render(modules))

    @unittest.skipUnless(LIVE_RULES.exists(), "live ~/AGENTS.md is absent")
    def test_render_matches_live_global_rules(self):
        modules = compose.validate(compose.load_modules())
        self.assertEqual(compose.render(modules), LIVE_RULES.read_text(encoding="utf-8"))

    def test_duplicate_order_is_rejected(self):
        modules = [manifest("one", 10), manifest("two", 10)]
        with self.assertRaisesRegex(compose.ManifestError, "duplicate order"):
            compose.validate(modules)

    def test_requires_cycle_is_rejected(self):
        modules = [
            manifest("one", 10, requires=("two",)),
            manifest("two", 20, requires=("one",)),
        ]
        with self.assertRaisesRegex(compose.ManifestError, "cycle"):
            compose.validate(modules)

    def test_unknown_target_is_rejected(self):
        modules = [manifest("one", 10, targets=("codex",))]
        with self.assertRaisesRegex(compose.ManifestError, "no renderer"):
            compose.validate(modules)

    def test_unbalanced_fragment_is_rejected(self):
        modules = [manifest("one", 10, fragment="no trailing newline")]
        with self.assertRaisesRegex(compose.ManifestError, "end with a newline"):
            compose.validate(modules)

    def test_check_reports_missing_output(self):
        modules = compose.load_modules()
        with tempfile.TemporaryDirectory() as directory:
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(compose.main(["--check", "--out", directory]), 1)
                compose.write(modules, directory)
                self.assertEqual(compose.main(["--check", "--out", directory]), 0)


if __name__ == "__main__":
    unittest.main()
