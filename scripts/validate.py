#!/usr/bin/env python3
"""Structural validator for the AECS ``ai-engineering`` Claude Code plugin repository.

Usage:
    python3 scripts/validate.py [repo-root]

``repo-root`` defaults to the parent directory of ``scripts/``. Only the Python
standard library is used.

Checks (each prints PASS, WARN or FAIL lines; any FAIL gives exit code 1):

    a. Plugin and marketplace manifests parse and are internally consistent.
    b. Every directory under ``skills/`` contains a ``SKILL.md`` (WARN if there
       are no skills yet, so the script can run before skills exist).
    c. Every ``SKILL.md`` has valid frontmatter: name equals folder name and
       matches the naming rule, description is present and within limits, and
       the body is within the length limits.
    d. Relative markdown links and bare backticked paths such as
       ``templates/x.md`` resolve to files that exist.
    e. No file contains text that looks like a secret.
    f. All required ``templates/*.md`` files exist.
    g. A summary table of skills is printed.

Exit code 0 means no FAIL result; WARN results never fail the run.
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

# --------------------------------------------------------------------------
# Rules
# --------------------------------------------------------------------------

KEBAB_CASE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
RESERVED_PLUGIN_PREFIXES = ("claude-", "anthropic-", "anthropics-", "cc-plugin-")
MAX_SKILL_NAME_CHARS = 64
MAX_DESCRIPTION_CHARS = 1024
BODY_LINES_WARN = 300
BODY_LINES_FAIL = 500

REQUIRED_TEMPLATES = (
    "AGENTS.md",
    "SKILL.md",
    "functional-requirements.md",
    "architecture-decision.md",
    "verification-plan.md",
    "engineering-assessment.md",
    "handover.md",
)

# Markdown files whose links and path references are checked.
LINK_SCAN_DIRS = ("skills", "templates", "docs", "spec")
LINK_SCAN_ROOT_FILES = ("README.md", "CONTRIBUTING.md")
# Templates describe the *target* project, so their backticked paths such as
# `docs/HANDOVER.md` are destinations, not files in this repository.
BARE_PATH_SKIP_DIRS = ("templates",)
# Output paths that skills create in the *target* project. They are named in
# backticks in this repo's docs but intentionally do not exist here.
TARGET_PROJECT_PATHS = frozenset({"docs/HANDOVER.md"})

MARKDOWN_LINK = re.compile(r"\[[^\]]*\]\(\s*([^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
INLINE_CODE = re.compile(r"`([^`\n]+)`")
BARE_REPO_PATH = re.compile(r"^(templates|references|spec|docs)/[A-Za-z0-9_.\-]+\.md$")
URL_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.\-]*:")
FENCED_BLOCK = re.compile(r"^(```|~~~).*?^\1[ \t]*$", re.MULTILINE | re.DOTALL)

SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("AWS access key id", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("private key block", re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY")),
    ("GitHub personal access token", re.compile(r"ghp_[A-Za-z0-9]{36}")),
    ("API secret key (sk-...)", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("Slack token", re.compile(r"xox[baprs]-")),
    (
        "hard-coded credential assignment",
        re.compile(
            r"(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]{8,}['\"]",
            re.IGNORECASE,
        ),
    ),
)
SECRET_ALLOWLIST_MARKERS = ("example", "placeholder", "<")
SECRET_SCAN_SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__"}
SECRET_SCAN_SKIP_SUFFIXES = {".pdf", ".png", ".jpg", ".jpeg", ".gif", ".zip", ".ico"}


# --------------------------------------------------------------------------
# Reporting
# --------------------------------------------------------------------------


@dataclass
class Report:
    """Collects PASS/WARN/FAIL results and prints them as they arrive."""

    passes: int = 0
    warnings: int = 0
    failures: int = 0

    def passed(self, message: str) -> None:
        self.passes += 1
        print(f"PASS  {message}")

    def warn(self, message: str) -> None:
        self.warnings += 1
        print(f"WARN  {message}")

    def fail(self, message: str) -> None:
        self.failures += 1
        print(f"FAIL  {message}")


@dataclass
class SkillSummary:
    """One row of the final summary table."""

    name: str
    body_lines: int
    description_chars: int
    references: int


@dataclass
class Frontmatter:
    """Parsed SKILL.md frontmatter plus where the body starts."""

    fields: dict[str, str] = field(default_factory=dict)
    body_start_line: int = 0  # 0-based index of the first body line


# --------------------------------------------------------------------------
# a. Manifests
# --------------------------------------------------------------------------


def load_json(path: Path, report: Report) -> dict | None:
    """Read a JSON object from ``path``; report FAIL and return None on error."""
    rel = path.name
    if not path.is_file():
        report.fail(f"{rel}: file not found")
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as err:
        report.fail(f"{rel}: invalid JSON ({err})")
        return None
    if not isinstance(data, dict):
        report.fail(f"{rel}: top level must be a JSON object")
        return None
    report.passed(f"{rel}: parses as JSON")
    return data


def check_plugin_manifest(plugin: dict, report: Report) -> str | None:
    """Validate plugin.json and return the plugin name when usable."""
    name = plugin.get("name")
    if not isinstance(name, str) or not name:
        report.fail("plugin.json: required field 'name' is missing")
        return None
    if not KEBAB_CASE.match(name):
        report.fail(f"plugin.json: name '{name}' is not kebab-case (lowercase, digits, hyphens)")
        return None
    reserved = next((p for p in RESERVED_PLUGIN_PREFIXES if name.startswith(p)), None)
    if reserved:
        report.fail(f"plugin.json: name '{name}' uses reserved prefix '{reserved}'")
        return None
    report.passed(f"plugin.json: name '{name}' is valid kebab-case with no reserved prefix")
    if not plugin.get("description"):
        report.warn("plugin.json: 'description' is missing (recommended)")
    if not plugin.get("version"):
        report.warn("plugin.json: 'version' is missing (recommended; users pin to it)")
    return name


def check_marketplace_manifest(market: dict, plugin_name: str | None, report: Report) -> None:
    """Validate marketplace.json and cross-check local plugins against plugin.json."""
    if not market.get("name"):
        report.fail("marketplace.json: required field 'name' is missing")
    owner = market.get("owner")
    if not isinstance(owner, dict) or not owner.get("name"):
        report.fail("marketplace.json: required field 'owner.name' is missing")
    plugins = market.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        report.fail("marketplace.json: 'plugins' must be a non-empty list")
        return
    for index, entry in enumerate(plugins):
        label = f"marketplace.json: plugins[{index}]"
        if not isinstance(entry, dict) or not entry.get("name") or not entry.get("source"):
            report.fail(f"{label} needs both 'name' and 'source'")
            continue
        report.passed(f"{label} '{entry['name']}' has name and source")
        is_local_root = entry["source"] in ("./", ".")
        if is_local_root and plugin_name and entry["name"] != plugin_name:
            report.fail(
                f"{label} name '{entry['name']}' does not match plugin.json name '{plugin_name}'"
            )
        elif is_local_root and plugin_name:
            report.passed(f"{label} matches plugin.json name '{plugin_name}'")


def check_manifests(root: Path, report: Report) -> None:
    """Check A: both manifests exist, parse, and agree with each other."""
    plugin = load_json(root / ".claude-plugin" / "plugin.json", report)
    market = load_json(root / ".claude-plugin" / "marketplace.json", report)
    plugin_name = check_plugin_manifest(plugin, report) if plugin else None
    if market:
        check_marketplace_manifest(market, plugin_name, report)


# --------------------------------------------------------------------------
# b + c. Skills
# --------------------------------------------------------------------------


def find_skill_dirs(root: Path, report: Report) -> list[Path]:
    """Check B: list skill folders; WARN (not FAIL) when none exist yet."""
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        report.warn("skills/: directory does not exist yet")
        return []
    skill_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skill_dirs:
        report.warn("skills/: directory is empty (no skills to validate yet)")
    return skill_dirs


def _strip_quotes(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        quote = value[0]
        inner = value[1:-1]
        return inner.replace('\\"', '"') if quote == '"' else inner.replace("''", "'")
    return value


def parse_frontmatter(text: str) -> Frontmatter | None:
    """Parse simple YAML frontmatter without pyyaml.

    Supports ``key: value`` lines (plain or quoted), folded (``>``) and literal
    (``|``) block scalars, and indented continuation lines. Nested mappings
    (such as ``metadata:``) are kept as their raw joined text. Returns None when
    the file does not start with a closed ``---`` block.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None

    result = Frontmatter(body_start_line=end + 1)
    key_line = re.compile(r"^([A-Za-z0-9_][A-Za-z0-9_\-]*):(?:\s+(.*)|\s*)$")
    current_key: str | None = None
    style = ""
    chunks: list[str] = []

    def flush() -> None:
        if current_key is None:
            return
        joiner = "\n" if style == "|" else " "
        result.fields[current_key] = joiner.join(c for c in chunks if c != "").strip()

    for raw in lines[1:end]:
        match = key_line.match(raw) if raw[:1] not in (" ", "\t") else None
        if match:
            flush()
            current_key = match.group(1)
            value = (match.group(2) or "").strip()
            if re.fullmatch(r"[>|][+-]?", value):
                style, chunks = value[0], []
            else:
                style, chunks = "", [_strip_quotes(value)] if value else []
        elif current_key is not None and raw.strip():
            chunks.append(raw.strip())
    flush()
    return result


def check_skill(skill_dir: Path, report: Report) -> SkillSummary | None:
    """Check C: validate one skill folder and return its summary row."""
    folder = skill_dir.name
    label = f"skills/{folder}/SKILL.md"
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        report.fail(f"{label}: SKILL.md is missing in skill folder '{folder}'")
        return None

    text = skill_file.read_text(encoding="utf-8")
    front = parse_frontmatter(text)
    if front is None:
        report.fail(f"{label}: missing or unclosed YAML frontmatter (expected '---' block at top)")
        return None

    failures_before = report.failures
    name = front.fields.get("name", "")
    if not name:
        report.fail(f"{label}: frontmatter 'name' is missing")
    else:
        if name != folder:
            report.fail(f"{label}: name '{name}' does not match folder '{folder}'")
        if not KEBAB_CASE.match(name):
            report.fail(
                f"{label}: name '{name}' must be lowercase letters, digits and single hyphens "
                "(no leading, trailing or double hyphen)"
            )
        if len(name) > MAX_SKILL_NAME_CHARS:
            report.fail(f"{label}: name is {len(name)} chars, max {MAX_SKILL_NAME_CHARS}")

    description = front.fields.get("description", "")
    if not description:
        report.fail(f"{label}: frontmatter 'description' is missing")
    else:
        if len(description) > MAX_DESCRIPTION_CHARS:
            report.fail(
                f"{label}: description is {len(description)} chars, max {MAX_DESCRIPTION_CHARS}"
            )
        if not re.search(r"\b(not|instead)\b|n't\b", description, re.IGNORECASE):
            report.warn(
                f"{label}: description does not say when NOT to use the skill "
                "(expected the word 'not' or 'instead')"
            )

    body_lines = len(text.splitlines()) - front.body_start_line
    if body_lines > BODY_LINES_FAIL:
        report.fail(f"{label}: body is {body_lines} lines, max {BODY_LINES_FAIL}")
    elif body_lines > BODY_LINES_WARN:
        report.warn(f"{label}: body is {body_lines} lines; over {BODY_LINES_WARN} is a smell, move detail to references/")

    if report.failures == failures_before:
        report.passed(f"{label}: frontmatter and length OK")

    references_dir = skill_dir / "references"
    reference_count = len(list(references_dir.glob("*.md"))) if references_dir.is_dir() else 0
    return SkillSummary(folder, body_lines, len(description), reference_count)


# --------------------------------------------------------------------------
# d. Links and path references
# --------------------------------------------------------------------------


def markdown_files_to_scan(root: Path) -> list[Path]:
    """Markdown files whose links should resolve."""
    files: list[Path] = []
    for dirname in LINK_SCAN_DIRS:
        base = root / dirname
        if base.is_dir():
            files.extend(sorted(base.rglob("*.md")))
    files.extend(root / name for name in LINK_SCAN_ROOT_FILES if (root / name).is_file())
    return files


def _is_checkable_target(target: str) -> bool:
    """False for URLs, anchors, placeholders and globs that cannot be resolved on disk."""
    if not target or target.startswith("#") or URL_SCHEME.match(target):
        return False
    return not any(ch in target for ch in "<>*{}$")


def _target_exists(target: str, source: Path, root: Path) -> bool:
    path_part = re.split(r"[#?]", target, maxsplit=1)[0]
    if not path_part:
        return True
    if path_part.startswith("/"):
        return (root / path_part.lstrip("/")).exists()
    return (source.parent / path_part).exists() or (root / path_part).exists()


def extract_references(text: str, check_bare_paths: bool) -> list[tuple[int, str]]:
    """Return (line number, target) for markdown links and bare backticked repo paths.

    Fenced code blocks are ignored. Inline code is ignored for markdown links but
    inspected for bare paths such as ``templates/handover.md``.
    """
    blanked = FENCED_BLOCK.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    found: list[tuple[int, str]] = []
    for lineno, line in enumerate(blanked.splitlines(), start=1):
        spans = INLINE_CODE.findall(line)
        without_code = INLINE_CODE.sub("", line)
        found.extend((lineno, m.group(1)) for m in MARKDOWN_LINK.finditer(without_code))
        if check_bare_paths:
            found.extend(
                (lineno, s)
                for s in spans
                if BARE_REPO_PATH.match(s) and s not in TARGET_PROJECT_PATHS
            )
    return found


def check_links(root: Path, report: Report) -> None:
    """Check D: every relative link / repo path reference resolves."""
    broken = 0
    checked = 0
    for source in markdown_files_to_scan(root):
        rel_source = source.relative_to(root)
        skip_bare = rel_source.parts[0] in BARE_PATH_SKIP_DIRS
        text = source.read_text(encoding="utf-8", errors="replace")
        for lineno, target in extract_references(text, check_bare_paths=not skip_bare):
            if not _is_checkable_target(target):
                continue
            checked += 1
            if not _target_exists(target, source, root):
                broken += 1
                report.fail(f"{rel_source}:{lineno}: broken link/path '{target}' (not found relative to file or repo root)")
    if broken == 0:
        report.passed(f"links: {checked} relative links/path references resolve")


# --------------------------------------------------------------------------
# e. Secrets
# --------------------------------------------------------------------------


def iter_text_files(root: Path, skip_self: Path):
    """Yield (path, text) for every readable text file under root."""
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.resolve() == skip_self:
            continue
        if SECRET_SCAN_SKIP_DIRS & set(path.relative_to(root).parts):
            continue
        if path.suffix.lower() in SECRET_SCAN_SKIP_SUFFIXES:
            continue
        try:
            yield path, path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue  # binary or unreadable: not a text file


def scan_for_secrets(root: Path, report: Report) -> None:
    """Check E: FAIL on lines that look like credentials, unless allow-listed."""
    hits = 0
    scanned = 0
    for path, text in iter_text_files(root, skip_self=Path(__file__).resolve()):
        scanned += 1
        for lineno, line in enumerate(text.splitlines(), start=1):
            lowered = line.lower()
            if any(marker in lowered for marker in SECRET_ALLOWLIST_MARKERS):
                continue
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    hits += 1
                    report.fail(f"{path.relative_to(root)}:{lineno}: possible secret ({label})")
    if hits == 0:
        report.passed(f"secrets: no secret patterns in {scanned} text files")


# --------------------------------------------------------------------------
# f. Templates
# --------------------------------------------------------------------------


def check_templates(root: Path, report: Report) -> None:
    """Check F: every required template file exists."""
    missing = [name for name in REQUIRED_TEMPLATES if not (root / "templates" / name).is_file()]
    for name in missing:
        report.fail(f"templates/{name}: required template is missing")
    if not missing:
        report.passed(f"templates: all {len(REQUIRED_TEMPLATES)} required templates exist")


# --------------------------------------------------------------------------
# g. Summary and entry point
# --------------------------------------------------------------------------


def print_summary(summaries: list[SkillSummary], report: Report) -> None:
    """Check G: print the skills table and the totals."""
    print("\nSkill summary")
    if summaries:
        width = max(len("skill"), *(len(s.name) for s in summaries))
        print(f"{'skill':<{width}} | {'body lines':>10} | {'description chars':>17} | {'references':>10}")
        print(f"{'-' * width}-+-{'-' * 10}-+-{'-' * 17}-+-{'-' * 10}")
        for s in summaries:
            print(f"{s.name:<{width}} | {s.body_lines:>10} | {s.description_chars:>17} | {s.references:>10}")
    else:
        print("(no skills found)")
    print(f"\nResult: {report.passes} passed, {report.warnings} warnings, {report.failures} failed")


def main(argv: list[str]) -> int:
    root = Path(argv[1]).resolve() if len(argv) > 1 else Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"FAIL  repo root '{root}' is not a directory")
        return 1
    print(f"Validating {root}\n")

    report = Report()
    check_manifests(root, report)
    summaries = [s for d in find_skill_dirs(root, report) if (s := check_skill(d, report))]
    check_links(root, report)
    scan_for_secrets(root, report)
    check_templates(root, report)
    print_summary(summaries, report)
    return 1 if report.failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
