"""Run with python3 tests/check_release.py from the repository root."""

from pathlib import Path
import re
import subprocess


def parse_frontmatter(text):
    """Parse the repository's YAML subset: a plain slug and a folded text block."""
    if not text.startswith("---\n"):
        raise ValueError("missing opening delimiter")
    header, end, _ = text[4:].partition("\n---\n")
    if not end:
        raise ValueError("missing closing delimiter")
    lines = header.split("\n")
    name = re.fullmatch(r"name: ([a-z0-9]+(?:-[a-z0-9]+)*)", lines[0])
    if not name or len(lines) < 3 or lines[1] != "description: >":
        raise ValueError("expected name and folded description")
    # Only equally indented, nonblank lines are used here. YAML folds their
    # breaks to spaces and keeps one final newline with the default clip mode.
    if any(not re.fullmatch(r"  \S[^\x00-\x1f\x7f-\x9f]*", line) for line in lines[2:]):
        raise ValueError("expected description lines with two spaces of indentation")
    return name[1], " ".join(line[2:] for line in lines[2:]) + "\n"


def check_skill(path, text):
    try:
        name, description = parse_frontmatter(text)
    except ValueError as error:
        yield False, str(error)
        return
    yield True, "frontmatter"
    yield name == path.parent.name, "name differs from folder"
    yield len(description) < 1024, f"description has {len(description)} characters"
    yield "Not for" in description, 'description lacks "Not for"'


def check_inventory(path, text):
    ledger = r"\bclaim[-_\s]+ledger(?:\.py\b|[-_\s]+scripts?\b)"
    five = r"\b(?:5|five)\s+skill[-\s]+specific\s+references?\b"
    yield not re.search(ledger, text, re.I), "claim ledger script"
    yield not re.search(five, text, re.I), "five skill specific references"
    if path.name == "CLAUDE.md":
        universal = r"every skill folder .*plus one skill[- ]specific reference"
        yield not re.search(universal, text, re.I), "extra reference claimed for every skill"


def check_punctuation(path, text):
    # Preserve em dashes in the skills' fenced output templates and the
    # onboarding placeholder. Keep checking all other text on those lines.
    if path.name == "SKILL.md":
        protected = r"^```\n.*?^```$"
        if path.parent.name == "onboarding-plan":
            protected += r"|`\[Handoff gap: X \u2014 verify with Sales before kickoff\]`"
        text = re.sub(protected, lambda m: m[0].replace("\u2014", ""), text, flags=re.M | re.S)

    forbidden = re.compile(r"[\u2014\u2013!]")
    hits = 0
    lines = []
    for number, line in enumerate(text.splitlines(), 1):
        count = len(forbidden.findall(line))
        if count:
            hits += count
            lines.append(str(number))
    return not hits, f"{hits} punctuation hits on lines {', '.join(lines)}"


def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], text=True).split("\0")
    paths = [Path(p) for p in tracked if p.lower().endswith((".md", ".json"))]
    if not any(p.name == "SKILL.md" for p in paths):
        raise SystemExit("No tracked skills found")
    passed = failed = 0
    for path in paths:
        text = path.read_text(encoding="utf-8")
        checks = [check_punctuation(path, text)]
        if path.name == "SKILL.md":
            checks.extend(check_skill(path, text))
        if path in (Path("README.md"), Path("CLAUDE.md")):
            checks.extend(check_inventory(path, text))
        for ok, message in checks:
            if ok:
                passed += 1
            else:
                print(f"FAIL {path}: {message}")
                failed += 1
    print(f"{passed} passed, {failed} failed, {passed + failed} total")
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
