#!/usr/bin/env python3
"""Enforce mechanically-checkable claims from repo-owned agent-facing text.

Each check names the prose it replaces. Prose that only restated one of
these checks was deleted; what remains is a pointer to the check.

Checks:

- dir-name-map: every skill directory's declared frontmatter ``name`` must
  equal the directory name, or appear in DIR_NAME_EXCEPTIONS. Replaces
  README's "install by the declared skill name" note.
- no-banned-dash: repo-owned always-on markdown must not contain U+2014 or
  U+2013 outside code spans and fenced blocks. Enforces the writing-rules
  ban (rules/AGENTS.md) on the repo's own docs.
- contract-fields: workflows/agentic-engineering.md must still declare every
  required template field for blockers, decisions, interfaces, and status.
  Guards the "each entry must contain" contracts against silent edits.

Usage: ``python3 -B scripts/lint-agent-text.py`` exits 0 when all checks
pass, 1 with one line per violation otherwise.
"""
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SKILLS_ROOTS = (
    os.path.join(REPO, "skills"),
    os.path.join(REPO, "my-skills"),
)

# Directory name -> declared frontmatter name. Install and lookup always use
# the declared name; these two directories cannot use it on disk.
DIR_NAME_EXCEPTIONS = {
    # The skills CLI skips nested dirs literally named `build`.
    "spec-build": "build",
    # Upstream skill declares `tempo`; the directory keeps the source name.
    "tempo-request": "tempo",
}

# Repo-owned always-on text covered by the writing-rules dash ban.
DASH_LINT_FILES = (
    "AGENTS.md",
    "README.md",
    "CONTRIBUTING.md",
    "rules/AGENTS.md",
    "rules/README.md",
    "workflows/agentic-engineering.md",
    "workflows/orchestration.md",
    "workflows/harness-experiment.md",
)

CONTRACT_FILE = os.path.join(REPO, "workflows", "agentic-engineering.md")

# Template fields the protocol requires. Each value must appear verbatim in
# CONTRACT_FILE; deleting one breaks the contract the prose promises.
CONTRACT_FIELDS = {
    "blocker": (
        "ID: BLK-YYYY-MM-DD-NN",
        "Severity: Low | Medium | High | Critical",
        "Proposed resolution:",
        "Evidence:",
    ),
    "decision": (
        "ID: DEC-YYYY-MM-DD-NN",
        "Options:",
        "Decision:",
        "Consequences:",
        "Evidence:",
    ),
    "interface": (
        "Interface ID:",
        "Compatibility rule:",
        "Verification:",
    ),
    "status": (
        "## Completed",
        "## In Progress",
        "## Blocked",
        "## Next priorities",
        "## Key metrics",
        "## Risks",
        "## Checklist",
    ),
}

DASH_RE = re.compile(r"[\u2014\u2013]")
FENCE_RE = re.compile(r"```.*?```", re.S)
SPAN_RE = re.compile(r"`[^`\n]*`")


def strip_code(text):
    """Remove fenced blocks and inline code spans before dash scanning."""
    return SPAN_RE.sub("", FENCE_RE.sub("", text))


def load_builder():
    """Import scripts/build-index.py, whose hyphenated name is not importable."""
    import importlib.util

    path = os.path.join(REPO, "scripts", "build-index.py")
    module_spec = importlib.util.spec_from_file_location("build_index", path)
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module


def check_dir_name_map():
    """Return violations where dir name matches neither declared name nor
    DIR_NAME_EXCEPTIONS."""
    build_index = load_builder()

    errors = []
    for root in SKILLS_ROOTS:
        for entry in sorted(os.listdir(root)):
            path = os.path.join(root, entry, "SKILL.md")
            if not os.path.isfile(path):
                continue
            try:
                name, _ = build_index.frontmatter(path)
            except ValueError as error:
                errors.append(f"dir-name-map: {error}")
                continue
            if name == entry:
                continue
            if DIR_NAME_EXCEPTIONS.get(entry) == name:
                continue
            errors.append(
                "dir-name-map: "
                f"{os.path.relpath(path, REPO)} declares name {name!r} "
                f"but lives in directory {entry!r}; add it to "
                "DIR_NAME_EXCEPTIONS in scripts/lint-agent-text.py or rename"
            )
    return errors


def lint_text_for_dashes(text):
    """Return True when text has a banned dash outside code."""
    return bool(DASH_RE.search(strip_code(text)))


def check_no_banned_dash():
    errors = []
    for rel in DASH_LINT_FILES:
        path = os.path.join(REPO, rel)
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        if lint_text_for_dashes(text):
            errors.append(
                f"no-banned-dash: {rel} contains U+2014/U+2013 outside code; "
                "the writing-rules ban applies to repo docs too"
            )
    return errors


def missing_contract_fields(text):
    """Return [(contract, field)] pairs absent from the given text."""
    missing = []
    for contract, fields in CONTRACT_FIELDS.items():
        for field in fields:
            if field not in text:
                missing.append((contract, field))
    return missing


def check_contract_fields():
    with open(CONTRACT_FILE, encoding="utf-8") as handle:
        text = handle.read()
    return [
        f"contract-fields: workflows/agentic-engineering.md lost {contract} "
        f"template field {field!r}; the protocol still promises it"
        for contract, field in missing_contract_fields(text)
    ]


def main():
    errors = (
        check_dir_name_map() + check_no_banned_dash() + check_contract_fields()
    )
    for error in errors:
        print(f"ERROR {error}", file=sys.stderr)
    if errors:
        return 1
    print("OK agent-text lint: dir-name-map, no-banned-dash, contract-fields")
    return 0


if __name__ == "__main__":
    sys.exit(main())
