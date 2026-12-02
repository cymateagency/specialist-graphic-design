#!/usr/bin/env python3
"""Build a Claude app upload bundle for one graphic design skill.

The skills in .claude/skills/ read their client rules from clients/<slug>/ at the
repo root. The Claude app uploads a skill folder on its own, so a plain upload of
.claude/skills/<skill>/ would ship without those rules. This script copies the
skill folder plus its client folder into one bundle:

    <out>/<skill>/                  the skill folder (SKILL.md, references/, ...)
    <out>/<skill>/clients/<slug>/   a copy of the repo's clients/<slug>/
    <out>/<skill>/BUNDLE.md         where the bundle came from (commit, date)
    <out>/<skill>.zip               the same folder zipped, ready to upload

SKILL.md works in both places: it looks for clients/<slug>/ inside the skill
folder first (bundle) and falls back to ../../../clients/<slug>/ (repo checkout).

Usage:
    python3 scripts/package-skill.py <skill> [--out DIR] [--client SLUG]
    python3 scripts/package-skill.py --all [--out DIR]

Default --out is dist/skills/ in the repo (git-ignored). The script only builds
files; it never uploads anything.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / ".claude" / "skills"
CLIENTS = REPO / "clients"

# Which client folder each skill needs. Add a line when a new client skill is added.
SKILL_CLIENT = {
    "awa-graphic-design": "agency-workplaces",
    "cymate-graphic-design": "cymate",
}

# Never put these in a bundle.
SKIP_NAMES = {".DS_Store", "Thumbs.db", "__pycache__", ".git"}
SKIP_SUFFIXES = (".pyc",)
# The Claude app has an upload size limit; stay well under it and fail loudly if not.
MAX_BUNDLE_BYTES = 25 * 1024 * 1024
TEXT_SUFFIXES = {".md", ".html", ".css", ".py", ".txt", ".json", ".svg"}
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def fail(msg: str) -> None:
    print(f"package-skill: ERROR: {msg}", file=sys.stderr)
    sys.exit(1)


def git(*args: str) -> str:
    try:
        return subprocess.run(["git", "-C", str(REPO), *args], check=True,
                              capture_output=True, text=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def copy_tree(src: Path, dst: Path) -> int:
    """Copy regular files only. Symlinks are refused so a bundle never picks up
    another client's folder or a file from outside the repo."""
    if src.is_symlink():
        fail(f"{src} is a symlink; bundles copy real folders only")
    n = 0
    for root, dirs, files in os.walk(src):
        root_p = Path(root)
        dirs[:] = sorted(d for d in dirs if d not in SKIP_NAMES)
        for d in dirs:
            if (root_p / d).is_symlink():
                fail(f"{root_p / d} is a symlink; bundles copy real folders only")
        for name in sorted(files):
            if name in SKIP_NAMES or name.endswith(SKIP_SUFFIXES):
                continue
            f = root_p / name
            if f.is_symlink():
                fail(f"{f} is a symlink; bundles copy real files only")
            target = dst / f.relative_to(src)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, target)
            n += 1
    return n


def check_bundle(bundle: Path, slug: str) -> list[str]:
    """Every clients/<slug>/... path named in the bundle's text files must exist
    inside the bundle. Paths to other clients are pointers only and are listed."""
    problems: list[str] = []
    notes: set[str] = set()
    path_re = re.compile(r"clients/([a-z0-9-]+)/([A-Za-z0-9_./-]*)")
    for f in sorted(bundle.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in TEXT_SUFFIXES:
            continue
        rel_file = f.relative_to(bundle)
        if rel_file.parts[0] == "clients":
            continue  # the client folder's own notes may name repo paths
        text = f.read_text(encoding="utf-8", errors="replace")
        for m in path_re.finditer(text):
            other, rest = m.group(1), m.group(2).rstrip(".")
            if other != slug:
                notes.add(f"clients/{other}/ (named in {rel_file}, not bundled: pointer only)")
                continue
            # Trim to the longest existing prefix-free path: drop a trailing
            # fragment like "02" in "inspiration/02" (a file-name prefix).
            target = bundle / "clients" / slug / rest
            if rest == "" or target.exists():
                continue
            parent = target.parent
            if parent.is_dir() and any(p.name.startswith(target.name) for p in parent.iterdir()):
                continue
            problems.append(f"{rel_file}: names clients/{slug}/{rest}, missing in the bundle")
    for n in sorted(notes):
        print(f"package-skill: note: {n}")
    for need in ("INDEX.md", "brand.md", "standing-requests.md"):
        if not (bundle / "clients" / slug / need).is_file():
            problems.append(f"clients/{slug}/{need} is missing")
    others = [p.name for p in (bundle / "clients").iterdir() if p.name != slug]
    if others:
        problems.append(f"bundle holds other client folders: {', '.join(sorted(others))}")
    return problems


def build(skill: str, slug: str, out: Path) -> Path:
    if not SLUG_RE.match(skill) or not SLUG_RE.match(slug):
        fail(f"bad skill or client name: {skill!r} {slug!r}")
    src_skill = SKILLS / skill
    src_client = CLIENTS / slug
    if not (src_skill / "SKILL.md").is_file():
        fail(f"no skill at {src_skill.relative_to(REPO)}")
    if src_client.is_symlink() or not (src_client / "INDEX.md").is_file():
        fail(f"no real client folder with INDEX.md at clients/{slug}/")
    if src_client.resolve().name != slug:
        fail(f"clients/{slug}/ resolves to another folder")
    if (src_skill / "clients").exists():
        fail(f"{src_skill.relative_to(REPO)} already has a clients/ folder; remove it from the skill")

    out.mkdir(parents=True, exist_ok=True)
    bundle = out / skill
    if bundle.exists():
        shutil.rmtree(bundle)
    n_skill = copy_tree(src_skill, bundle)
    n_client = copy_tree(src_client, bundle / "clients" / slug)

    commit = git("rev-parse", "--short", "HEAD") or "unknown"
    branch = git("rev-parse", "--abbrev-ref", "HEAD") or "unknown"
    dirty = git("status", "--porcelain", "--", f".claude/skills/{skill}", f"clients/{slug}")
    stamp = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    (bundle / "BUNDLE.md").write_text(
        f"# Upload bundle: {skill}\n\n"
        f"Built {stamp} by `scripts/package-skill.py` from specialist-graphic-design "
        f"{branch} at {commit}{' with uncommitted changes' if dirty else ''}.\n\n"
        f"- `clients/{slug}/` is a read-only copy of the repo's `clients/{slug}/`. "
        f"The repo is the source of truth: new rules and log lines go there "
        f"(see the logging rule in the repo's CLAUDE.md), then the bundle is rebuilt.\n"
        f"- Do not edit this bundle by hand. Rebuild it: "
        f"`python3 scripts/package-skill.py {skill}`.\n",
        encoding="utf-8")

    problems = check_bundle(bundle, slug)
    if problems:
        for p in problems:
            print(f"package-skill: ERROR: {p}", file=sys.stderr)
        fail(f"bundle check failed for {skill}")

    zip_path = out / f"{skill}.zip"
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(bundle.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(out).as_posix())
    size = zip_path.stat().st_size
    if size > MAX_BUNDLE_BYTES:
        fail(f"{zip_path} is {size / 1e6:.1f} MB, over the {MAX_BUNDLE_BYTES / 1e6:.0f} MB limit")
    print(f"package-skill: {skill}: {n_skill} skill files + {n_client} files from clients/{slug}/ "
          f"-> {bundle} and {zip_path} ({size / 1e6:.1f} MB)")
    if dirty:
        print(f"package-skill: WARNING: uncommitted changes in the skill or clients/{slug}/; "
              f"commit them before uploading this bundle")
    return zip_path


def main() -> None:
    ap = argparse.ArgumentParser(description="Build a Claude app upload bundle for a skill "
                                             "with its client folder inside it.")
    ap.add_argument("skill", nargs="?", help="skill folder name in .claude/skills/")
    ap.add_argument("--all", action="store_true", help="build every skill listed in SKILL_CLIENT")
    ap.add_argument("--client", help="client slug (default: the skill's entry in SKILL_CLIENT)")
    ap.add_argument("--out", default=str(REPO / "dist" / "skills"),
                    help="output folder (default: dist/skills in the repo, git-ignored)")
    a = ap.parse_args()
    out = Path(a.out).resolve()
    if a.all:
        if a.skill or a.client:
            fail("--all takes no skill or --client")
        for skill, slug in SKILL_CLIENT.items():
            build(skill, slug, out)
        return
    if not a.skill:
        ap.error("name a skill or pass --all")
    slug = a.client or SKILL_CLIENT.get(a.skill)
    if not slug:
        fail(f"no client known for {a.skill}; pass --client <slug> and add it to SKILL_CLIENT")
    build(a.skill, slug, out)


if __name__ == "__main__":
    main()
