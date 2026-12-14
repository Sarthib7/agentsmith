#!/usr/bin/env python3
"""Compose harness files from module fragments.

    python3 scripts/compose.py            write every target into build/
    python3 scripts/compose.py --check    exit 1 if a committed output is stale
    python3 scripts/compose.py --install  write the live ~/AGENTS.md and ~/.claude/CLAUDE.md
    python3 scripts/compose.py --out DIR  write somewhere other than build/

Each module under plugin/modules/<id>/ owns one module.json manifest and one
fragment.md. Composition joins fragments in manifest order with no added
separators, so the output equals the source file byte for byte.

Two targets exist. claude reads one flat policy file, so it receives every
fragment whose targets include claude. omp reads model roles from one section
of its config, so it receives only the fragments whose targets include omp.
"""

import datetime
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

# A target owns its output files. Each renderer keeps the same byte-exact rule.
TARGET_FILES = {"claude": ("AGENTS.md", "CLAUDE.md"), "omp": ("omp-model-roles.yml",)}

# The live paths that --install writes, relative to the home directory. The
# harness entrypoints symlink to AGENTS.md, so writing the file keeps them valid.
APPLY_FILES = {"claude": ("AGENTS.md", ".claude/CLAUDE.md")}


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

    orders = {module["id"]: module["order"] for module in modules}
    for module in modules:
        for requirement in module["requires"]:
            if orders[requirement] >= module["order"]:
                raise ManifestError(
                    f"{module['id']}: requires {requirement!r}, but {requirement!r} does not render earlier"
                )

    return modules


def _policy_text(modules):
    """Flat-file policy text: every enabled fragment whose target is claude."""
    return "".join(
        module["fragment"]
        for module in modules
        if module["enabled"] and "claude" in module["targets"]
    )


def _model_text(modules):
    """OMP model roles: every enabled fragment whose target is omp."""
    return "".join(
        module["fragment"]
        for module in modules
        if module["enabled"] and "omp" in module["targets"]
    )


RENDERERS = {"claude": _policy_text, "omp": _model_text}


def render(modules, target="claude"):
    """Return the text that target receives."""
    if target not in RENDERERS:
        raise ManifestError(
            f"target {target!r} has no renderer. Known targets: {sorted(RENDERERS)}"
        )
    return RENDERERS[target](modules)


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


def install_paths(home=None):
    """Return the live files that --install writes, with symlink aliases removed."""
    home = pathlib.Path(home) if home is not None else pathlib.Path.home()
    paths = [home / name for name in APPLY_FILES["claude"]]
    unique = []
    resolved = set()
    for path in paths:
        key = path.resolve(strict=False)
        if key in resolved:
            continue
        resolved.add(key)
        unique.append(path)
    return unique


def install(modules, home=None, stamp=None):
    """Write the claude rendering to the live files. Return (written, backups)."""
    stamp = stamp or datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    text = render(modules, "claude")
    written = []
    backups = []
    for path in install_paths(home):
        if path.exists():
            backup = path.with_name(f"{path.name}.bak.{stamp}")
            backup.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
            backups.append(backup)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        written.append(path)
    return written, backups


def main(argv):
    args = list(argv)
    check_only = "--check" in args
    if check_only:
        args.remove("--check")

    install_mode = "--install" in args
    if install_mode:
        args.remove("--install")
        if check_only:
            print("compose.py: --install and --check cannot be combined", file=sys.stderr)
            return 2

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
    targets = sorted(TARGET_FILES)

    if install_mode:
        if out_dir != DEFAULT_OUT:
            print("compose.py: --install and --out cannot be combined", file=sys.stderr)
            return 2
        written, backups = install(modules)
        print("installed " + ", ".join(str(path) for path in written))
        for backup in backups:
            print(f"  backup: {backup}")
        return 0

    if check_only:
        stale = [
            path for target in targets for path in stale_paths(modules, out_dir, target)
        ]
        if stale:
            print("stale: " + ", ".join(str(path) for path in stale))
            print("run: python3 scripts/compose.py")
            return 1
        fresh = [
            str(path) for target in targets for path in output_paths(out_dir, target)
        ]
        print(f"up to date: {', '.join(fresh)}")
        return 0

    paths = [str(path) for target in targets for path in write(modules, out_dir, target)]
    print(f"wrote {', '.join(paths)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
