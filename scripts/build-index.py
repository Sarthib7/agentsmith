#!/usr/bin/env python3
"""Validate skill ownership and regenerate repository indexes."""
import json, os, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(REPO, "skills")
MY_SKILLS_DIR = os.path.join(REPO, "my-skills")

MY_SKILLS = {
    "adhd",
    "bench-it",
    "deterministic-code-review",
    "followup-review",
    "fresh-eyes",
    "git-worktree-runner",
    "prove-it",
    "research-url",
}

SECTIONS = {
    "rules": "Agent setup",
    "coding": "Coding",
    "crypto": "Crypto",
    "writing": "Writing",
    "product": "Product",
}

SECTION_BLURB = {
    "rules": "Response preferences, session control, and skill setup. Check each skill for its trigger.",
    "coding": "Writing, reviewing, and shipping code. Chain-agnostic.",
    "crypto": "Blockchain work: Solana, EVM, and agent payment rails.",
    "writing": "Prose that ships, and stripping the AI tells out of it.",
    "product": "Deciding what to build, then getting people to use it.",
}

GROUPS = [
    # ---- rules ----
    ("rules", "Output rules",
     "How the agent talks. Compression and ordering, applied to every response.",
     ["caveman", "caveman-commit", "caveman-review", "caveman-compress", "caveman-help",
      "caveman-stats", "cavecrew", "i-have-adhd", "adhd", "wait-what"]),

    ("rules", "Code minimalism",
     "YAGNI enforced on every coding task. What gets built, not how the agent talks.",
     ["ponytail", "ponytail-review", "ponytail-audit", "ponytail-debt",
      "ponytail-gain", "ponytail-help"]),

    ("rules", "Session control",
     "Finding the right skill, widening the frame, carrying state between sessions.",
     ["skill-menu", "navigate-skills", "using-superpowers", "zoom-out", "handoff", "learn",
      "research-url", "ask-matt", "claude-handoff", "retro", "teach"]),

    ("rules", "Skill authoring",
     "Writing and maintaining skills themselves.",
     ["skill-creator", "write-a-skill", "setup-matt-pocock-skills", "writing-for-agents"]),

    # ---- coding ----
    # `spec-build` is the `build` skill. The skills CLI skips nested dirs literally
    # named `build` (treats them as build output), so the dir is renamed and the
    # frontmatter still declares `name: build`.
    ("coding", "Spec-driven development",
     "SPEC.md as source of truth: distill it, build against it, check drift, feed every bug back in.",
     ["spec", "spec-build", "check", "backprop", "wayfinder", "implement", "implement-spec",
      "to-spec"]),

    ("coding", "Review and verification",
     "Catching what you got wrong before someone else does, and proving fixes actually hold.",
     ["review", "deterministic-code-review", "followup-review", "review-and-iterate",
      "prove-it", "bench-it", "fresh-eyes", "cso", "diagnose", "improve",
      "improve-codebase-architecture", "tdd", "code-review", "diagnosing-bugs", "harness-experiment"]),

    ("coding", "Architecture and domain modeling",
     "Design module interfaces and define the language used in a codebase.",
     ["codebase-design", "domain-modeling", "setup-ts-deep-modules"]),

    ("coding", "Planning and issue tracking",
     "Stress-testing a plan before writing code, then turning it into trackable work.",
     ["grill-me", "grill-with-docs", "to-prd", "to-issues", "triage", "prototype", "wizard",
      "grilling", "loop-me", "to-questionnaire", "to-tickets"]),

    ("coding", "Frontend",
     "React and Next.js architecture, plus interface craft.",
     ["frontend-architect", "frontend-design-guidelines", "impeccable"]),

    ("coding", "Backend and databases",
     "APIs, Postgres, and Supabase.",
     ["backend-specialist", "supabase", "supabase-postgres-best-practices"]),

    ("coding", "Deployment",
     "Render and Railway. Blueprints, services, domains, and what to do when a deploy fails.",
     ["use-railway", "render-deploy", "render-blueprints", "render-web-services",
      "render-background-workers", "render-cron-jobs", "render-workflows", "render-postgres",
      "render-keyvalue", "render-disks", "render-docker", "render-domains", "render-env-vars",
      "render-networking", "render-private-services", "render-scaling", "render-static-sites",
      "render-monitor", "render-debug", "render-cli", "render-mcp",
      "render-migrate-from-heroku"]),

    ("coding", "Documentation lookup",
     "Fetching current API docs instead of guessing from training data.",
     ["find-docs", "openai-docs", "research"]),

    ("coding", "Tooling",
     "Hooks, pre-commit, migrations, and the tools the agent drives outside a codebase.",
     ["git-guardrails-claude-code", "git-worktree-runner", "setup-pre-commit",
      "migrate-to-shoehorn", "scaffold-exercises", "agent-browser", "obsidian-vault",
      "collab-canvas", "janitor", "resolving-merge-conflicts"]),

    # ---- crypto ----
    ("crypto", "Solana engineering",
     "Program development, debugging, and the road to mainnet.",
     ["solana-dev", "solana-dev-expert", "solana-beginner", "virtual-solana-incubator",
      "debug-program", "deploy-to-mainnet"]),

    ("crypto", "Solana build guides",
     "Walkthrough playbooks that decide what to build and in what order.",
     ["build-defi-protocol", "build-data-pipeline", "build-mobile", "build-with-claude",
      "scaffold-project", "launch-token"]),

    ("crypto", "EVM",
     "Solidity, Foundry, and EVM protocol work.",
     ["ethskills", "evm-fullstack-dev"]),

    ("crypto", "Agent payment rails",
     "Agents that pay: Masumi on Cardano, MPP and x402, paid APIs, confidential inference.",
     ["masumi", "masumi-ecosystem-developer", "pay", "mppx", "temprouter", "tempo-request"]),

    ("crypto", "Ecosystem research",
     "Reading the market before committing to a build.",
     ["defillama-research", "colosseum-copilot", "find-next-crypto-idea",
      "submit-to-hackathon", "apply-grant"]),

    # ---- writing ----
    ("writing", "Drafting",
     "Turning fragments and notes into something publishable.",
     ["writing-fragments", "writing-beats", "writing-shape", "edit-article"]),

    ("writing", "De-slopping",
     "The detector and the rewriter. Run on anything that ships.",
     ["avoid-ai-writing", "humanizer"]),

    # ---- product ----
    ("product", "Validation",
     "Pressure-testing an idea before you commit to it.",
     ["validate-idea", "competitive-landscape", "roast-my-product", "product-review"]),

    ("product", "Go to market",
     "Pitching, funding, branding, and telling people it exists.",
     ["create-pitch-deck", "brand-design", "devrel-strategist",
      "marketing-video"]),
]


def frontmatter(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        text = f.read()
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return None, None, False
    fm = m.group(1)

    def field(key):
        first_key_line = True
        for line in fm.splitlines():
            if not line.strip() or line.strip().startswith("#"):
                continue
            indent = len(line) - len(line.lstrip(" "))
            if first_key_line:
                if indent:
                    raise ValueError(f"invalid frontmatter root indentation: {path}")
                first_key_line = False
            if indent == 0 and not re.match(r"^[A-Za-z0-9_-]+:(?: |$)", line):
                raise ValueError(f"invalid noncanonical frontmatter key: {path}")
        mm = re.search(rf"^{key}:[ \t]*(.*)$", fm, re.M)
        if not mm:
            return None
        head = mm.group(1).strip()
        rest = fm[mm.end():].lstrip("\n").splitlines()
        if re.fullmatch(r"[|>][-+]?\d*", head):
            body = []
            for line in rest:
                if line.strip() and not line[:1].isspace():
                    break
                body.append(line.strip())
            return " ".join(b for b in body if b).strip().strip("'\"")
        cont = []
        for line in rest:
            if not line.strip() or not line[:1].isspace():
                break
            cont.append(line.strip())
        value = " ".join([head] + cont).strip()
        if not head.startswith(("'", '"')) and re.search(r":(?:[ \t]|$)", value):
            raise ValueError(f"invalid plain {key}: {path}; quote colon separators or use a block scalar")
        return value.strip("'\"")

    def scalar_field(key):
        occurrences = []
        for line in fm.splitlines():
            if not line.strip():
                continue
            key_text = line.partition(":")[0].strip()
            if re.search(rf"(?<![\w-]){re.escape(key)}(?![\w-])", key_text):
                occurrences.append((line, key_text))
        if len(occurrences) > 1:
            raise ValueError(f"duplicate {key}: {path}")
        if not occurrences:
            return None
        line, key_text = occurrences[0]
        mm = re.match(rf"^{re.escape(key)}:((?: .*)?)$", line)
        if not mm:
            kind = "quoted" if key_text.startswith(("'", '\"')) else "noncanonical"
            raise ValueError(f"invalid {kind} {key} key: {path}; use an exact unquoted key")
        lines = fm.splitlines()
        idx = lines.index(line)
        for follow in lines[idx + 1:]:
            if not follow.strip() or follow.strip().startswith("#"):
                continue
            if follow[:1].isspace():
                raise ValueError(f"invalid multiline {key}: {path}; use boolean true or false")
            break
        return mm.group(1).strip()

    disabled = scalar_field("disable-model-invocation")
    if disabled is not None and disabled not in {"true", "false"}:
        raise ValueError(f"invalid disable-model-invocation {disabled!r}: {path}; use boolean true or false")

    return field("name"), field("description"), disabled == "true"


def openai_invocation_policy(path):
    """Return the direct boolean OpenAI implicit invocation policy, or None."""
    in_policy = False
    child_indent = None
    seen = False
    result = None
    policy_seen = False
    scalar_open = False
    root_seen = False
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            indent = len(line) - len(line.lstrip(" "))
            if not root_seen:
                if indent:
                    key = stripped.partition(":")[0].strip()
                    if key.strip("'\"") == "policy":
                        raise ValueError(f"invalid noncanonical policy indentation: {path}; use exact root `policy:`")
                    raise ValueError(f"invalid OpenAI metadata root indentation: {path}")
                root_seen = True
            if indent == 0 and not re.match(r"^[A-Za-z0-9_-]+:(?: |$)", line):
                raise ValueError(f"invalid noncanonical OpenAI metadata key: {path}")
            if indent == 0:
                key = stripped.partition(":")[0].strip()
                if key.strip("'\"") == "policy":
                    if policy_seen:
                        raise ValueError(f"duplicate policy: {path}")
                    policy_seen = True
                    if stripped != "policy:":
                        kind = "quoted" if key != "policy" else "noncanonical"
                        raise ValueError(f"invalid {kind} policy key or value: {path}; use exact `policy:`")
                    in_policy = True
                    child_indent = None
                    scalar_open = False
                else:
                    in_policy = False
                    scalar_open = False
                continue
            if not in_policy:
                key = stripped.partition(":")[0].strip()
                if key.strip("'\"") == "policy":
                    raise ValueError(f"invalid noncanonical policy indentation: {path}; use exact root `policy:`")
                continue
            if child_indent is None:
                child_indent = indent
            if indent > child_indent:
                if scalar_open:
                    raise ValueError(f"invalid multiline allow_implicit_invocation: {path}; use boolean true or false")
                continue
            if indent < child_indent:
                raise ValueError(f"invalid policy indentation: {path}")
            scalar_open = False
            if not re.match(r"^[A-Za-z0-9_-]+:(?: |$)", stripped):
                raise ValueError(f"invalid noncanonical policy child key: {path}")
            key = stripped.partition(":")[0].strip()
            if key != "allow_implicit_invocation":
                if key.strip("'\"") == "allow_implicit_invocation":
                    raise ValueError(f"invalid quoted allow_implicit_invocation key: {path}; use an unquoted key")
                raise ValueError(f"unknown policy key {key!r}: {path}; the strict subset allows only allow_implicit_invocation")
            if seen:
                raise ValueError(f"duplicate allow_implicit_invocation: {path}")
            seen = True
            value = stripped.partition(":")[2].strip()
            if value == "true":
                result = True
            elif value == "false":
                result = False
            else:
                raise ValueError(f"invalid allow_implicit_invocation {value!r}: {path}; use boolean true or false")
            scalar_open = True
    return result if seen else None


def openai_yaml_state(skill_dir):
    """Return (misplaced paths, canonical path) for openai.yaml below one skill."""
    canonical = os.path.join(skill_dir, "agents", "openai.yaml")
    found = []
    for root, _, files in os.walk(skill_dir):
        if "openai.yaml" in files:
            found.append(os.path.join(root, "openai.yaml"))
    misplaced = [path for path in found if path != canonical]
    return sorted(misplaced), canonical


def first_sentence(desc, limit=180):
    if not desc:
        return ""
    desc = " ".join(desc.split())
    cut = desc
    for end in (". ", "? "):
        i = desc.find(end)
        if i != -1 and i < limit:
            cut = desc[: i + 1]
            break
    if len(cut) > limit:
        cut = cut[: limit - 1].rsplit(" ", 1)[0] + "…"
    return cut.strip()


def current_dirs():
    """Return every skill directory from the two ownership roots."""
    found = {}
    for root in (SKILLS_DIR, MY_SKILLS_DIR):
        for entry in sorted(os.listdir(root)):
            path = os.path.join(root, entry)
            if not os.path.isdir(path):
                continue
            if not os.path.isfile(os.path.join(path, "SKILL.md")):
                raise ValueError(f"skill directory missing SKILL.md: {path}")
            if entry in found:
                raise ValueError(f"duplicate skill directory: {entry}")
            found[entry] = path
    return found


FEATURED = (
    "My skills",
    "Skills with verified sarthib7 authorship.",
    sorted(MY_SKILLS),
)

BADGE = "https://img.shields.io/badge"


def readme_counts(counts, total):
    """Rewrite the generated badge row in README.md.

    Counts written by hand go stale the first time a skill is added. These are
    the only generated numbers in the README.
    """
    path = os.path.join(REPO, "README.md")
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as f:
        text = f.read()

    badges = [
        f"![skills]({BADGE}/skills-{total}-1a1a1a"
        "?style=flat-square&labelColor=1a1a1a&color=FF51FF)"
    ]
    badges += [
        f"![{'setup skills' if sec == 'rules' else sec}]"
        f"({BADGE}/{'setup%20skills' if sec == 'rules' else sec}-{counts.get(sec, 0)}-1a1a1a?style=flat-square)"
        for sec in SECTIONS
    ]
    text, n_badge = re.subn(
        r"(<!-- counts:start -->\n).*?(\n<!-- counts:end -->)",
        lambda m: m.group(1) + "\n".join(badges) + m.group(2),
        text,
        flags=re.S,
        count=1,
    )

    if not n_badge:
        print("WARN README count markers missing", file=sys.stderr)

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def load_catalog():
    """Return validated catalog entries without writing any files.

    Raise ValueError for invalid metadata, grouping, or ownership.
    """
    on_disk = current_dirs()
    listed = [s for _, _, _, skills in GROUPS for s in skills]

    dupes = {s for s in listed if listed.count(s) > 1}
    missing = set(on_disk) - set(listed)
    ghosts = set(listed) - set(on_disk)
    sections = {section for section, _, _, _ in GROUPS} - set(SECTIONS)
    errors = [
        f"{label}: {sorted(bad)}"
        for label, bad in (("listed twice", dupes), ("ungrouped", missing),
                           ("not on disk", ghosts), ("unknown sections", sections))
        if bad
    ]

    wrong_root = []
    for skill, path in on_disk.items():
        expected = MY_SKILLS_DIR if skill in MY_SKILLS else SKILLS_DIR
        if os.path.dirname(path) != expected:
            wrong_root.append(skill)
    if wrong_root:
        errors.append(f"skills in wrong ownership root: {sorted(wrong_root)}")

    meta = {d: frontmatter(os.path.join(p, "SKILL.md")) for d, p in on_disk.items()}
    for directory, skill_dir in on_disk.items():
        relative_dir = os.path.relpath(skill_dir, REPO).replace(os.sep, "/")
        misplaced, canonical = openai_yaml_state(skill_dir)
        if misplaced:
            rel = [os.path.relpath(path, REPO).replace(os.sep, "/") for path in misplaced]
            errors.append(f"misplaced openai.yaml for {relative_dir}: {rel}")
        policy_path = canonical if os.path.isfile(canonical) else None
        policy = openai_invocation_policy(policy_path) if policy_path else None
        user_invoked = meta[directory][2]
        if user_invoked and policy_path is None:
            errors.append(f"user-invoked skill missing OpenAI invocation policy: {relative_dir}")
        elif user_invoked and policy is not False:
            errors.append(f"user-invoked skill requires allow_implicit_invocation: false: {relative_dir}")
        elif not user_invoked and policy is False:
            errors.append(f"model-invoked skill has allow_implicit_invocation: false: {relative_dir}")

    names = {}
    for directory, (name, description, _) in meta.items():
        path = os.path.relpath(os.path.join(on_disk[directory], "SKILL.md"), REPO)
        if not name or not name.strip():
            errors.append(f"missing name: {path}")
        elif not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            errors.append(f"invalid name {name!r}: {path}; use lowercase letters, digits, and hyphens")
        elif name in names:
            errors.append(f"duplicate declared name {name!r}: {names[name]} and {path}")
        else:
            names[name] = path
        if not description or not description.strip():
            errors.append(f"missing description: {path}")

    stray = [s for s in FEATURED[2] if s not in meta]
    if stray:
        errors.append(f"FEATURED not on disk: {sorted(stray)}")
    if errors:
        raise ValueError("\n".join(errors))

    return [
        {
            "name": meta[directory][0],
            "description": meta[directory][1],
            "path": os.path.relpath(os.path.join(on_disk[directory], "SKILL.md"), REPO).replace(os.sep, "/"),
            "section": section,
            "group": group,
            "authored": directory in MY_SKILLS,
            "invocation": "user" if meta[directory][2] else "model",
        }
        for section, group, _, directories in GROUPS
        for directory in sorted(directories)
    ]


def main():
    try:
        catalog = load_catalog()
    except ValueError as error:
        print(f"ERROR {error}", file=sys.stderr)
        return 1
    meta = {
        os.path.basename(os.path.dirname(skill["path"])): (
            skill["name"], skill["description"], skill["invocation"]
        )
        for skill in catalog
    }

    # skills.sh.json keys on the declared frontmatter name.
    feat_title, feat_desc, feat_skills = FEATURED

    groupings = []
    if feat_skills:
        groupings.append({
            "title": feat_title,
            "description": feat_desc,
            "skills": sorted(meta[s][0] for s in feat_skills),
        })
    groupings += [
        {
            "title": f"{SECTIONS[section]} · {title}",
            "description": desc,
            "skills": sorted(meta[s][0] for s in skills),
        }
        for section, title, desc, skills in GROUPS
    ]

    manifest = {
        "$schema": "https://skills.sh/schemas/skills.sh.schema.json",
        "notGrouped": "bottom",
        "groupings": groupings,
    }
    with open(os.path.join(REPO, "skills.sh.json"), "w") as f:
        json.dump(manifest, f, indent=2)
        f.write("\n")

    # SKILLS.md
    lines = [
        "# Skill index",
        "",
        f"{len(catalog)} skills across {len(SECTIONS)} catalog sections.",
        "Generated from `skills/*/SKILL.md` and `my-skills/*/SKILL.md`. Do not edit by hand.",
        "",
        "Install one by its declared name:",
        "",
        "```bash",
        "npx skills add Sarthib7/agentsmith --full-depth --skill <name>",
        "```",
        "",
        "Read one without installing it:",
        "",
        "```bash",
        "npx skills use Sarthib7/agentsmith@<name> --full-depth",
        "```",
        "",
    ]
    for section, heading in SECTIONS.items():
        total = sum(len(sk) for s, _, _, sk in GROUPS if s == section)
        lines += [f'<a id="{section}"></a>', "", f"## {heading} <sub>({total})</sub>",
                  "", SECTION_BLURB[section], ""]
        for gsection, title, desc, skills in GROUPS:
            if gsection != section:
                continue
            count = len(skills)
            lines += [f"### {title} <sub>({count})</sub>", "", desc, "",
                      "| Skill | What it does | Invocation |", "|---|---|---|"]
            for s in sorted(skills):
                name, d, invocation = meta[s]
                blurb = first_sentence(d).replace("|", "\\|")
                label = f"`{name}`" if name == s else f"`{name}` <sub>(dir `{s}`)</sub>"
                root = "my-skills" if s in MY_SKILLS else "skills"
                lines.append(f"| [{label}]({root}/{s}/SKILL.md) | {blurb} | {invocation} |")
            lines.append("")

    with open(os.path.join(REPO, "SKILLS.md"), "w") as f:
        f.write("\n".join(lines))

    counts = {sec: sum(len(sk) for s, _, _, sk in GROUPS if s == sec) for sec in SECTIONS}
    readme_counts(counts, len(catalog))
    print(f"OK {len(catalog)} skills total; {len(MY_SKILLS)} verified as mine")
    print("   " + ", ".join(f"{k}={v}" for k, v in counts.items()))


if __name__ == "__main__":
    sys.exit(main())
