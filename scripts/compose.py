#!/usr/bin/env python3
"""Compose harness rule files from module fragments.

    python3 scripts/compose.py            write build/AGENTS.md and build/CLAUDE.md
    python3 scripts/compose.py --check    exit 1 if the committed output is stale
    python3 scripts/compose.py --out DIR  write somewhere other than build/

Each module under plugin/modules/<id>/ owns one module.json manifest and one
fragment.md. Composition joins fragments in manifest order with no added
separators, so the output equals the source file byte for byte. The first
target is Claude Code, which reads one flat file. Later targets add renderers,
not new sources.
"""

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MODULES_DIR = ROOT / "plugin" / "modules"
DEFAULT_OUT = ROOT / "build"

REQUIRED_KEYS = (
    "id",
    "version",
    "kind",
    "order",
    "requires",
    "provides",
    "targets",
    "enabled",
)

# A target owns one or more output files. Every file gets the same rendered text.
TARGET_FILES = {"claude": ("AGENTS.md", "CLAUDE.md")}


class ManifestError(ValueError):
    """A module manifest is malformed or the set of modules is inconsistent."""


def load_modules(modules_dir=MODULES_DIR):
    """Return modules sorted by manifest order. Each entry is a dict."""
    if not modules_dir.is_dir():
        raise ManifestError(f"modules directory not found: {modules_dir}")

    modules = []
    for directory in sorted(modules_dir.iterdir()):
        if not directory.is_dir():
            continue
        manifest_path = directory / "module.json"
        fragment_path = directory / "fragment.md"
        if not manifest_path.exists():
            raise ManifestError(f"{directory.name}: module.json is missing")
        if not fragment_path.exists():
            raise ManifestError(f"{directory.name}: fragment.md is missing")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("id") != directory.name:
            raise ManifestError(
                f"{directory.name}: manifest id {manifest.get('id')!r} does not match the directory name"
            )
        manifest["fragment"] = fragment_path.read_text(encoding="utf-8")
        modules.append(manifest)

    return sorted(modules, key=lambda module: module["order"])


def validate(modules):
    """Raise ManifestError unless the modules form a valid, acyclic set."""
    seen_ids = set()
    seen_orders = set()
    seen_provides = set()

    for module in modules:
        missing = [key for key in REQUIRED_KEYS if key not in module]
        if missing:
            raise ManifestError(f"{module.get('id', '?')}: missing keys {missing}")

        module_id = module["id"]
        if module_id in seen_ids:
            raise ManifestError(f"duplicate id: {module_id}")
        seen_ids.add(module_id)

        if not isinstance(module["order"], int) or isinstance(module["order"], bool):
            raise ManifestError(f"{module_id}: order must be an integer")
        if module["order"] in seen_orders:
            raise ManifestError(f"{module_id}: duplicate order {module['order']}")
        seen_orders.add(module["order"])

        if not isinstance(module["enabled"], bool):
            raise ManifestError(f"{module_id}: enabled must be a boolean")

        for key in ("requires", "provides", "targets"):
            if not isinstance(module[key], list) or not all(
                isinstance(item, str) for item in module[key]
            ):
                raise ManifestError(f"{module_id}: {key} must be a list of strings")

        for provide in module["provides"]:
            if provide in seen_provides:
                raise ManifestError(f"{module_id}: duplicate provide {provide}")
            seen_provides.add(provide)

        for target in module["targets"]:
            if target not in TARGET_FILES:
                raise ManifestError(
                    f"{module_id}: target {target!r} has no renderer. "
                    f"Known targets: {sorted(TARGET_FILES)}"
                )

        if not module["fragment"].endswith("\n"):
            raise ManifestError(f"{module_id}: fragment.md must end with a newline")

    known_ids = {module["id"] for module in modules}
    for module in modules:
        for requirement in module["requires"]:
            if requirement not in known_ids:
                raise ManifestError(
                    f"{module['id']}: requires unknown module {requirement!r}"
                )

    state = {}

    def visit(module_id, trail):
        state[module_id] = "visiting"
        for requirement in next(m for m in modules if m["id"] == module_id)["requires"]:
            if state.get(requirement) == "visiting":
                raise ManifestError("requires cycle: " + " -> ".join(trail + [requirement]))
            if state.get(requirement) is None:
                visit(requirement, trail + [requirement])
        state[module_id] = "done"

    for module in modules:
        if state.get(module["id"]) is None:
            visit(module["id"], [module["id"]])

    return modules


def render(modules, target="claude"):
    """Return the concatenated fragments that target receives."""
    if target not in TARGET_FILES:
        raise ManifestError(
            f"target {target!r} has no renderer. Known targets: {sorted(TARGET_FILES)}"
        )
    enabled = [
        module
        for module in modules
        if module["enabled"] and target in module["targets"]
    ]
    return "".join(module["fragment"] for module in enabled)


def output_paths(out_dir, target="claude"):
    return [pathlib.Path(out_dir) / name for name in TARGET_FILES[target]]


def write(modules, out_dir=DEFAULT_OUT, target="claude"):
    """Write the rendered text to every file the target owns. Return the paths."""
    text = render(modules, target)
    paths = output_paths(out_dir, target)
    for path in paths:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return paths


def stale_paths(modules, out_dir=DEFAULT_OUT, target="claude"):
    """Return output files whose content differs from the current rendering."""
    text = render(modules, target)
    return [
        path
        for path in output_paths(out_dir, target)
        if not path.exists() or path.read_text(encoding="utf-8") != text
    ]


def main(argv):
    args = list(argv)
    check_only = "--check" in args
    if check_only:
        args.remove("--check")

    out_dir = DEFAULT_OUT
    if "--out" in args:
        index = args.index("--out")
        if index + 1 >= len(args):
            print("compose.py: --out needs a directory", file=sys.stderr)
            return 2
        out_dir = pathlib.Path(args[index + 1])
        del args[index : index + 2]

    if args:
        print(f"compose.py: unknown arguments {args}", file=sys.stderr)
        return 2

    modules = validate(load_modules())

    if check_only:
        stale = stale_paths(modules, out_dir)
        if stale:
            print("stale: " + ", ".join(str(path) for path in stale))
            print("run: python3 scripts/compose.py")
            return 1
        print(f"up to date: {', '.join(str(path) for path in output_paths(out_dir))}")
        return 0

    paths = write(modules, out_dir)
    lines = len(render(modules).splitlines())
    print(f"wrote {', '.join(str(path) for path in paths)} ({lines} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
