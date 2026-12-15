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

PUBLIC_OMP = ROOT / "rules" / "omp-config.example.yml"


def leaf_pairs(text):
    """Map nested YAML leaf keys to values for the subset this repo renders."""
    pairs = {}
    stack = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(line) - len(line.lstrip(" "))
        key, separator, value = stripped.partition(":")
        if not separator:
            continue
        while stack and stack[-1][0] >= indent:
            stack.pop()
        key = key.strip()
        value = value.strip()
        if value:
            path = [item[1] for item in stack] + [key]
            pairs[".".join(path)] = value
        else:
            stack.append((indent, key))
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
        self.assertEqual(len(modules), 12)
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

    def test_omp_roles_match_public_config_example(self):
        modules = compose.validate(compose.load_modules())
        generated = leaf_pairs(compose.render(modules, "omp"))
        public = leaf_pairs(PUBLIC_OMP.read_text(encoding="utf-8"))
        mismatched = {
            key: (value, public.get(key))
            for key, value in generated.items()
            if public.get(key) != value
        }
        self.assertTrue(generated, "the omp renderer returned no role lines")
        self.assertEqual(mismatched, {})

    def test_nested_yaml_leaves_use_their_full_path(self):
        pairs = leaf_pairs("task:\n  agentModelOverrides:\n    reviewer: model-a\n")
        self.assertEqual(pairs, {"task.agentModelOverrides.reviewer": "model-a"})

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

    def test_requires_must_render_before_dependents(self):
        modules = [
            manifest("one", 10, requires=("two",)),
            manifest("two", 20),
        ]
        with self.assertRaisesRegex(compose.ManifestError, "does not render earlier"):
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

    def test_install_deduplicates_symlinked_claude_entrypoint(self):
        modules = compose.validate(compose.load_modules())
        with tempfile.TemporaryDirectory() as directory:
            home = pathlib.Path(directory)
            live = home / "AGENTS.md"
            live.write_text("old policy\n", encoding="utf-8")
            claude_dir = home / ".claude"
            claude_dir.mkdir()
            (claude_dir / "CLAUDE.md").symlink_to(live)
            written, backups = compose.install(modules, home=home, stamp="TEST")
            self.assertEqual(written, [live])
            self.assertEqual(backups, [home / "AGENTS.md.bak.TEST"])
            self.assertTrue((claude_dir / "CLAUDE.md").is_symlink())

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
