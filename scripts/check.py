#!/usr/bin/env python3
"""Run the deterministic checks for the SkipHow package and repository.

A failure names something a user, a host, or a reader would notice breaking: a
package the hosts cannot load or install, a skill file too large to read whole, a
broken link, a release without a version bump, a provider model ID or personal
path in shipped text, a site that overclaims the evidence ledger, or a failing
test. Lint lines report a cost and never fail the run. The pinned Codex validator
and the host checks in scripts/check_hosts.py cover manifest and skill schemas.
"""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
from importlib.metadata import PackageNotFoundError, version
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/skiphow"
SKILLS = PLUGIN / "skills"
KERNEL = SKILLS / "skiphow/SKILL.md"
SITE = ROOT / "site"
REQUIREMENTS = ROOT / "requirements-dev.txt"
# Claude Code cuts a failing command's output to about 10,000 characters, and
# agents read skill files with shell commands chained into ones that fail, so a
# larger file loses its middle. The limit leaves room for a short error line.
VIEW_LIMIT = 9_900
# Room every skill file keeps below the limit, so an addition does not first
# have to shorten unrelated guidance; docs/decisions.md records why it is 300.
VIEW_RESERVE = 300
# GitHub Releases keep every entry; the file holds only the latest few.
CHANGELOG_RELEASES = 3
SEMVER = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SKILL_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
PORTABLE_PATH_PART = re.compile(r"[A-Za-z0-9._-]*[A-Za-z0-9_-]")
# Hosts run hooks, servers, agents, and commands found at the plugin root or named in a
# manifest. The package ships skills only, so anything else would run in users' sessions.
PACKAGE_FILES = {"LICENSE", "SOURCES.json", "THIRD_PARTY_NOTICES.md", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json"}
MANIFEST_FIELDS = {"name", "version", "description", "author", "homepage", "repository", "license",
                   "keywords", "skills", "$schema", "displayName", "metadata", "interface"}
CONCRETE_MODEL_ID = re.compile(
    r"\b(?:(?:claude|gpt|gemini|llama|mistral|grok|qwen|deepseek)(?:-[a-z]+)*-?\d[\w.-]*|"
    r"mistral-(?:small|medium|large)[\w.-]*|o[1-9](?:-[\w.-]+)?|"
    r"(?:opus|sonnet|haiku|fable)-\d[\w.-]*)\b",
    re.IGNORECASE,
)
PERSONAL_PATH = re.compile(
    r"(?:(?<![\w.])/(?:Users|home)/[^/\s]+/?|"
    r"(?<![\w.])/root(?:/|(?=$|[\s,;:!?)}\].'\"`]))"
    r"|[A-Za-z]:[\\/]+(?i:users)[\\/]+[^\\/\s]+[\\/]?"
    r"|~/\.(?:codex|claude)(?:/|\b)|\$(?:\{)?HOME(?:\})?[\\/]"
    r"|(?i:%userprofile%)[\\/])"
)


def git(*args: str) -> str:
    """Run one Git query in the repository and return its output, raising on failure."""
    result = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, timeout=120)
    if result.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {(result.stdout + result.stderr).strip()}")
    return result.stdout


def repository_files() -> list[Path]:
    """Return tracked and new non-ignored files."""
    listed = git("ls-files", "-z", "--cached", "--others", "--exclude-standard")
    return [ROOT / name for name in listed.split("\0") if name and (ROOT / name).is_file()]


def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def load_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"{relative(path)} must contain a JSON object")
    return value


def markdown_targets(path: Path) -> list[str]:
    """Return link and image destinations parsed as CommonMark."""
    from markdown_it import MarkdownIt

    parser = MarkdownIt("commonmark")
    parser.validateLink = lambda _url: True  # keep file: and other schemes visible
    targets: list[str] = []
    for token in parser.parse(path.read_text(encoding="utf-8")):
        for child in token.children or ():
            value = child.attrGet("href") if child.type == "link_open" else child.attrGet("src")
            if value:
                targets.append(value)
    return targets


def local_target(source: Path, target: str) -> Path | None:
    """Resolve a local destination, or return None for a web link or a bare fragment."""
    parsed = urlsplit(target)
    if parsed.scheme in {"http", "https", "mailto"}:
        return None
    if parsed.scheme or parsed.netloc:
        raise ValueError("only relative, http, https, and mailto destinations are allowed")
    if not parsed.path:
        return None
    return (source.parent / unquote(parsed.path)).resolve()


def check_markdown_links(files: list[Path]) -> list[str]:
    """Every local Markdown destination exists, and package links stay in the package."""
    errors: list[str] = []
    for path in files:
        if path.suffix.lower() not in {".md", ".markdown"}:
            continue
        inside = PLUGIN if path.is_relative_to(PLUGIN) else ROOT
        for target in markdown_targets(path):
            try:
                candidate = local_target(path, target)
            except ValueError as exc:
                errors.append(f"{relative(path)} -> {target}: {exc}")
                continue
            if candidate is None:
                continue
            if not candidate.is_relative_to(inside.resolve()):
                errors.append(f"link leaves {relative(inside) or 'the repository'}: {relative(path)} -> {target}")
            elif not candidate.exists():
                errors.append(f"broken link: {relative(path)} -> {target}")
    return errors


def check_data_files(files: list[Path]) -> list[str]:
    import yaml

    errors: list[str] = []
    for path in files:
        try:
            if path.suffix == ".json":
                json.loads(path.read_text(encoding="utf-8"))
            elif path.suffix in {".yml", ".yaml"}:
                yaml.safe_load(path.read_text(encoding="utf-8"))
        except (ValueError, yaml.YAMLError) as exc:
            errors.append(f"cannot parse {relative(path)}: {exc}")
    return errors


def skill_frontmatter(path: Path) -> dict:
    import yaml

    match = re.match(r"\A---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.DOTALL)
    value = yaml.safe_load(match.group(1)) if match else None
    if not isinstance(value, dict):
        raise ValueError("missing YAML frontmatter")
    return value


def reachable_markdown(skill_file: Path) -> set[Path]:
    """Return the Markdown files a reader can reach from one SKILL.md inside its skill."""
    root = skill_file.parent.resolve()
    pending, seen = [skill_file.resolve()], set()
    while pending:
        source = pending.pop()
        if source in seen:
            continue
        seen.add(source)
        for target in markdown_targets(source):
            try:
                candidate = local_target(source, target)
            except ValueError:
                continue  # check_markdown_links reports it
            if candidate and candidate.suffix == ".md" and candidate.is_relative_to(root) and candidate.is_file():
                pending.append(candidate)
    return seen


def check_skills(lint: list[str]) -> list[str]:
    """Each skill loads, fits one read, reaches its references, and links the kernel."""
    errors: list[str] = []
    for skill_dir in sorted(path for path in SKILLS.iterdir() if path.is_dir()):
        skill_file = skill_dir / "SKILL.md"
        label = relative(skill_file)
        try:
            metadata = skill_frontmatter(skill_file)
        except (OSError, ValueError) as exc:
            errors.append(f"{label}: {exc}")
            continue
        name, description = metadata.get("name"), metadata.get("description")
        if name != skill_dir.name or not SKILL_NAME.fullmatch(name) or len(name) > 64:
            errors.append(f"{label}: name must be the directory name in lowercase words joined by hyphens")
        if not isinstance(description, str) or not description.strip() or len(description) > 1024:
            errors.append(f"{label}: description must be nonempty and at most 1024 characters")
        if set(metadata) - SKILL_FIELDS:
            errors.append(f"{label}: unsupported frontmatter fields {sorted(set(metadata) - SKILL_FIELDS)}")
        reachable = reachable_markdown(skill_file)
        if skill_file != KERNEL and KERNEL.resolve() not in {
            local_target(skill_file, target) for target in markdown_targets(skill_file)
        }:
            errors.append(f"{label}: a workflow must link the kernel at skills/skiphow/SKILL.md")
        for path in sorted(skill_dir.rglob("*.md")):
            size = len(path.read_text(encoding="utf-8"))
            if path.resolve() not in reachable:
                errors.append(f"{relative(path)} is not reachable from {label}")
            if size > VIEW_LIMIT:
                errors.append(
                    f"{relative(path)} is {size} characters; keep it at most {VIEW_LIMIT} so a "
                    "failing shell read with a short error shows it whole"
                )
            elif size > VIEW_LIMIT - VIEW_RESERVE:
                lint.append(
                    f"{relative(path)} has {VIEW_LIMIT - size} characters of headroom below the "
                    f"{VIEW_LIMIT} limit; tighten it to keep {VIEW_RESERVE} before the next addition"
                )
    import yaml

    for openai in sorted(SKILLS.glob("*/agents/openai.yaml")):
        payload = yaml.safe_load(openai.read_text(encoding="utf-8")) or {}
        # Codex also reads tool dependencies, MCP servers included, from this file.
        if not set(payload) <= {"interface", "policy"}:
            errors.append(f"{relative(openai)} declares more than interface and policy: {sorted(payload)}")
        policy = payload.get("policy") or {}
        if openai.parent.parent == KERNEL.parent and policy.get("allow_implicit_invocation") is False:
            errors.append(f"{relative(openai)} must not disable implicit invocation of the kernel")
    return errors


def check_package(files: list[Path]) -> list[str]:
    """The hosts can install the package from both catalogs on every filesystem."""
    errors: list[str] = []
    release = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    for host in (".claude-plugin", ".codex-plugin"):
        manifest = load_json(PLUGIN / host / "plugin.json")
        if manifest.get("name") != "skiphow" or manifest.get("skills") != "./skills/":
            errors.append(f"{host}/plugin.json must name skiphow and load ./skills/")
        if manifest.get("version") != release:
            errors.append(f"{host}/plugin.json version {manifest.get('version')!r} differs from VERSION {release!r}")
        if set(manifest) - MANIFEST_FIELDS:
            errors.append(f"{host}/plugin.json declares components beyond skills: {sorted(set(manifest) - MANIFEST_FIELDS)}")
    claude = load_json(ROOT / ".claude-plugin/marketplace.json").get("plugins")
    codex = load_json(ROOT / ".agents/plugins/marketplace.json").get("plugins")
    if claude != [{"name": "skiphow", "source": "./plugins/skiphow"}]:
        errors.append("the Claude marketplace must list skiphow from ./plugins/skiphow")
    if not (isinstance(codex, list) and len(codex) == 1 and codex[0].get("name") == "skiphow"
            and codex[0].get("source") == {"source": "local", "path": "./plugins/skiphow"}):
        errors.append("the Codex marketplace must list skiphow from ./plugins/skiphow")
    if (PLUGIN / "LICENSE").read_bytes() != (ROOT / "LICENSE").read_bytes():
        errors.append("plugins/skiphow/LICENSE must equal the repository LICENSE")

    listed = git("ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "plugins/skiphow")
    seen: dict[str, Path] = {}
    for path in (ROOT / name for name in listed.split("\0") if name):
        name = path.relative_to(PLUGIN).as_posix() if path != PLUGIN else "."
        if path.is_symlink():
            errors.append(f"plugins/skiphow ships a link: {name}")
            continue
        if not path.exists():
            continue
        if name not in PACKAGE_FILES and not name.startswith("skills/"):
            errors.append(f"plugins/skiphow ships a file outside skills/, the manifests, and the notices: {name}")
        if not all(PORTABLE_PATH_PART.fullmatch(part) for part in name.split("/")):
            errors.append(f"plugins/skiphow path is not portable to every host filesystem: {name}")
        if name.casefold() in seen:
            errors.append(f"plugins/skiphow paths collide on case-insensitive filesystems: {name}")
        seen[name.casefold()] = path
        text = path.read_text(encoding="utf-8", errors="replace")
        for match in CONCRETE_MODEL_ID.finditer(text):
            errors.append(f"provider model ID {match.group(0)!r} in {relative(path)}")
    return errors + check_notices()


def check_notices() -> list[str]:
    """Adapted upstream work ships with its MIT notice, pinned source, and named files."""
    sources = load_json(PLUGIN / "SOURCES.json")["sources"]
    notices = " ".join((PLUGIN / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8").split())
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    mit_terms = " ".join(license_text[license_text.index("Permission is hereby granted"):].split())
    errors: list[str] = []
    if mit_terms not in notices:
        errors.append("THIRD_PARTY_NOTICES.md must carry the full MIT license terms")
    for source in sources:
        repository, commit = source.get("repository", ""), source.get("commit", "")
        if not repository.startswith("https://") or not re.fullmatch(r"[0-9a-f]{40}", commit):
            errors.append("SOURCES.json needs an https repository and a pinned 40-character commit")
        if source.get("license") != "MIT" or not source.get("copyright"):
            errors.append(f"SOURCES.json source {repository} needs license MIT and its copyright line")
        for value in (repository, commit, source.get("copyright", "")):
            if value and value not in notices:
                errors.append(f"THIRD_PARTY_NOTICES.md must name {value!r}")
        for adaptation in source.get("adaptations", []):
            for name in adaptation.get("files", []):
                if not (SKILLS / adaptation.get("skill", "") / name).is_file():
                    errors.append(f"SOURCES.json names a missing file: {adaptation.get('skill')}/{name}")
    return errors


def check_personal_paths(files: list[Path]) -> list[str]:
    """The repository is public, so no file names a person's home directory."""
    errors: list[str] = []
    for path in files:
        for match in PERSONAL_PATH.finditer(path.read_text(encoding="utf-8", errors="replace")):
            errors.append(f"personal path {match.group(0)!r} in {relative(path)}")
    return errors


def check_release_metadata(lint: list[str]) -> list[str]:
    release = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not SEMVER.fullmatch(release):
        return [f"VERSION must be a stable semantic version: {release!r}"]
    errors: list[str] = []
    released = re.findall(r"^## (\S+) \(\d{4}-\d{2}-\d{2}\)$", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
    if not released or released[0] != release:
        errors.append(f"CHANGELOG.md must lead with a dated {release} section")
    if len(released) > CHANGELOG_RELEASES:
        lint.append(f"CHANGELOG.md holds {len(released)} releases; keep the latest {CHANGELOG_RELEASES}")
    series = release.rsplit(".", 1)[0]
    if f"| {series}.x | Yes |" not in (ROOT / "SECURITY.md").read_text(encoding="utf-8"):
        errors.append(f"SECURITY.md must list {series}.x as supported")
    return errors


def check_version_bump(base: str | None) -> list[str]:
    """A package that differs from the base must carry a later VERSION than the base.

    Without --base, the base is the nearest stable release tag before HEAD, so a
    tagged release must be later than the one before it. When the package has
    uncommitted changes, HEAD's own tag counts too, so they need a later VERSION
    than the release they sit on.
    """
    added = git("ls-files", "--others", "--exclude-standard", "--", "plugins/skiphow").strip()
    if base is None:
        dirty = bool(added or git("diff", "--name-only", "HEAD", "--", "plugins/skiphow").strip())
        tags = git("tag", "--merged", "HEAD", "--list", "v*").split()
        distances = {tag: int(git("rev-list", "--count", f"{tag}..HEAD")) for tag in tags if SEMVER.fullmatch(tag[1:])}
        candidates = [tag for tag, distance in distances.items() if dirty or distance]
        if not candidates:
            return ["cannot find a stable vMAJOR.MINOR.PATCH tag before HEAD; pass --base"]
        base = min(candidates, key=lambda tag: (distances[tag], [-int(part) for part in tag[1:].split(".")]))
    merge_base = git("merge-base", base, "HEAD").strip()
    changed = git("diff", "--name-only", "--no-renames", merge_base, "--", "plugins/skiphow").strip()
    if not changed and not added:
        return []
    previous = git("show", f"{base}:VERSION").strip()
    current = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if SEMVER.fullmatch(previous) and SEMVER.fullmatch(current) and (
        tuple(map(int, current.split("."))) > tuple(map(int, previous.split(".")))
    ):
        return []
    return [f"plugins/skiphow changed since {base}, so VERSION must be later than {previous}; it is {current}"]


class SiteLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.targets: list[str] = []
        self.text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        self.targets += [values[key] for key in ("href", "src") if values.get(key)]

    def handle_data(self, data: str) -> None:
        self.text.append(data)


def check_site() -> list[str]:
    """Site links resolve, and the evidence page states the ledger's current scope."""
    errors: list[str] = []
    for page in sorted(SITE.rglob("*.html")):
        document = SiteLinks()
        document.feed(page.read_text(encoding="utf-8"))
        for target in document.targets:
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            candidate = (page.parent / unquote(parsed.path)).resolve()
            if candidate.is_dir():
                candidate /= "index.html"
            if not candidate.is_relative_to(SITE.resolve()) or not candidate.is_file():
                errors.append(f"broken site link: {relative(page)} -> {target}")
        if page == SITE / "evidence/index.html":
            summary = load_json(ROOT / "evals/cto-cases.json")["summary"]
            disclosure = (
                "Retained current-package CTO scenarios with Observed receipts: "
                f"{summary['observed_scenarios']} of {summary['total_scenarios']}."
            )
            if disclosure not in " ".join(" ".join(document.text).split()):
                errors.append(f"site/evidence/index.html must state: {disclosure}")
    return errors


def run_tests() -> list[str]:
    environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"]
    result = subprocess.run(command, cwd=ROOT, env=environment, capture_output=True, text=True, timeout=300)
    return [f"tests failed:\n{result.stdout}{result.stderr}"] if result.returncode else []


def check_whitespace(base: str | None) -> list[str]:
    errors: list[str] = []
    for extra in [[], ["--cached"]] + ([[f"{base}...HEAD"]] if base else []):
        try:
            git("diff", "--check", *extra)
        except RuntimeError as exc:
            errors.append(str(exc))
    return errors


def unmet_pins() -> list[str]:
    unmet: list[str] = []
    for line in REQUIREMENTS.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        name, _, expected = line.partition("==")
        try:
            installed = version(name)
        except PackageNotFoundError:
            installed = "not installed"
        if installed != expected:
            unmet.append(f"{name}=={expected} ({installed})")
    return unmet


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", help="base revision of the candidate, as CI passes it")
    parser.add_argument("--pytest", nargs=argparse.REMAINDER, help="run only pytest with these arguments")
    args = parser.parse_args(argv)
    unmet = unmet_pins()
    if unmet:
        print("checks did not run; this interpreter misses pins:", *unmet, sep="\n- ", file=sys.stderr)
        print(f"Install them with: python -m pip install -r {REQUIREMENTS.name}", file=sys.stderr)
        return 2
    if args.pytest is not None:
        environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        command = [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", *args.pytest]
        return subprocess.run(command, cwd=ROOT, env=environment, timeout=300).returncode

    lint: list[str] = []
    files = repository_files()
    errors = (
        check_data_files(files)
        + check_markdown_links(files)
        + check_skills(lint)
        + check_package(files)
        + check_personal_paths(files)
        + check_release_metadata(lint)
        + check_version_bump(args.base)
        + check_site()
        + run_tests()
        + check_whitespace(args.base)
    )
    for line in lint:
        print(f"lint: {line}", file=sys.stderr)
    if errors:
        print("checks failed:", *errors, sep="\n- ", file=sys.stderr)
        return 1
    print("deterministic checks passed; host checks are in scripts/check_hosts.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
