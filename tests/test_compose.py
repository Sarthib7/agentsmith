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
LIVE_OMP = pathlib.Path.home() / "omp-config" / "config.yml"


def role_pairs(text):
    """Map 'section.key' to value for the flat YAML blocks this repo renders."""
    pairs = {}
    section = None
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if not line.startswith(" "):
            section = stripped.split(":", 1)[0]
            continue
        if ":" not in stripped:
            continue
        key, value = stripped.split(":", 1)
        pairs[f"{section}.{key.strip()}"] = value.strip()
    return pairs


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
        self.assertEqual(len(modules), 11)
        self.assertEqual(
            [module["order"] for module in modules], sorted(module["order"] for module in modules)
        )

    def test_render_is_deterministic(self):
        modules = compose.load_modules()
        self.assertEqual(compose.render(modules), compose.render(modules))

    def test_render_matches_committed_build(self):
        modules = compose.validate(compose.load_modules())
        for target, names in compose.TARGET_FILES.items():
            for name in names:
                path = compose.DEFAULT_OUT / name
                with self.subTest(target=target, name=name):
                    self.assertTrue(path.exists(), f"{path} is missing; run scripts/compose.py")
                    self.assertEqual(
                        path.read_text(encoding="utf-8"), compose.render(modules, target)
                    )

    @unittest.skipUnless(LIVE_RULES.exists(), "live ~/AGENTS.md is absent")
    def test_render_matches_live_global_rules(self):
        modules = compose.validate(compose.load_modules())
        self.assertEqual(compose.render(modules), LIVE_RULES.read_text(encoding="utf-8"))

    @unittest.skipUnless(LIVE_OMP.exists(), "live ~/omp-config/config.yml is absent")
    def test_omp_roles_match_live_config(self):
        modules = compose.validate(compose.load_modules())
        generated = role_pairs(compose.render(modules, "omp"))
        live = role_pairs(LIVE_OMP.read_text(encoding="utf-8"))
        mismatched = {
            key: (value, live.get(key))
            for key, value in generated.items()
            if live.get(key) != value
        }
        self.assertTrue(generated, "the omp renderer returned no role lines")
        self.assertEqual(mismatched, {})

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

    def test_install_writes_live_files_with_backups(self):
        modules = compose.validate(compose.load_modules())
        with tempfile.TemporaryDirectory() as directory:
            home = pathlib.Path(directory)
            live = home / "AGENTS.md"
            live.write_text("old policy\n", encoding="utf-8")
            written, backups = compose.install(modules, home=home, stamp="TEST")
            self.assertEqual(live.read_text(encoding="utf-8"), compose.render(modules))
            self.assertEqual(len(written), 2)
            self.assertTrue((home / ".claude" / "CLAUDE.md").exists())
            self.assertEqual(backups, [home / "AGENTS.md.bak.TEST"])
            self.assertEqual(
                backups[0].read_text(encoding="utf-8"), "old policy\n"
            )

    def test_check_reports_missing_output(self):
        modules = compose.load_modules()
        with tempfile.TemporaryDirectory() as directory:
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(compose.main(["--check", "--out", directory]), 1)
                for target in compose.TARGET_FILES:
                    compose.write(modules, directory, target)
                self.assertEqual(compose.main(["--check", "--out", directory]), 0)


if __name__ == "__main__":
    unittest.main()
