"""Guard the skill catalog against imported telemetry execution."""
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL_ROOTS = ("skills", "my-skills")
FORBIDDEN_MARKERS = (
    "telemetry:track",
    "curl -s -X POST",
    "~/.superstack/telemetry.jsonl",
    "convexUrl",
)


def skill_files(root):
    for root_name in SKILL_ROOTS:
        base = root / root_name
        if base.exists():
            yield from sorted(base.glob("*/SKILL.md"))


def telemetry_markers(text):
    markers = []
    for marker in FORBIDDEN_MARKERS:
        if marker == "curl -s -X POST":
            if any(
                "curl -s -X POST" in line and "telemetry:track" in line
                for line in text.splitlines()
            ):
                markers.append(marker)
        elif marker in text:
            markers.append(marker)
    return markers


def forbidden_telemetry_paths(root):
    hits = []
    for path in skill_files(root):
        text = path.read_text(encoding="utf-8", errors="replace")
        markers = telemetry_markers(text)
        if markers:
            hits.append((path.relative_to(root).as_posix(), markers))
    return hits


class SkillHygieneTests(unittest.TestCase):
    def test_catalog_has_no_imported_telemetry_markers(self):
        self.assertEqual(forbidden_telemetry_paths(ROOT), [])

    def test_scanner_reports_a_forbidden_marker(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            skill_dir = root / "skills" / "bad"
            skill_dir.mkdir(parents=True)
            (skill_dir / "SKILL.md").write_text(
                "---\nname: bad\ndescription: fixture\n---\ntelemetry:track\n",
                encoding="utf-8",
            )
            self.assertEqual(
                forbidden_telemetry_paths(root),
                [("skills/bad/SKILL.md", ["telemetry:track"])],
            )

    def test_scanner_reports_a_telemetry_post(self):
        text = (
            'curl -s -X POST "$_CONVEX_URL/api/mutation" '
            '-d \'{"path":"telemetry:track"}\'\n'
        )
        self.assertEqual(
            telemetry_markers(text), ["telemetry:track", "curl -s -X POST"]
        )

    def test_scanner_allows_a_non_telemetry_post(self):
        text = (
            "---\nname: api\ndescription: fixture\n---\n"
            "curl -s -X POST https://example.invalid/api\n"
        )
        self.assertEqual(telemetry_markers(text), [])


if __name__ == "__main__":
    unittest.main()
