#!/usr/bin/env python3
"""Release step for the shipped UI standard (skill/sdd/ui/).

Usage:
  python3 tools/ui_release.py <shadcn checkout> <scratch app>
  python3 tools/ui_release.py --manifest-only
  python3 tools/ui_release.py --check-clone

Reapply SDD's theme role and scale wiring when refreshing upstream primitives.
The installed lint policy checks the adapted source before release.

Full run:
  1. copies the regenerated base-nova components from the shadcn checkout
     (apps/v4/styles/base-nova/ui, made by
     `pnpm --filter=v4 registry:build --style base-nova` in the checkout)
     into ui/app/components/ui, with the imports an installed app uses;
  2. builds the scratch app (a copy of ui/app plus ui/profile/theme.css at
     design/theme.css), runs npm install and the formatter, packages the
     standalone theme editor, and copies the files back;
  3. rewrites ui/manifest.json with the SKILL.md version and the upstream
     commit;
  4. runs lint, the formatter check, the type check and the build in the
     scratch app;
  5. checks the manifest on a fresh git clone of this repository (commit the
     ui/ changes first, or run --check-clone after committing).

--manifest-only rewrites only the manifest hashes (version from SKILL.md,
upstream kept). --check-clone runs only step 5. Standard library only.
"""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UI = ROOT / "skill" / "sdd" / "ui"
APP = UI / "app"
PROFILE = UI / "profile" / "theme.css"
MANIFEST = UI / "manifest.json"
SKILL_MD = ROOT / "skill" / "sdd" / "SKILL.md"
UPSTREAM_REPO = "https://github.com/shadcn-ui/ui"
STYLE_DIR = Path("apps/v4/styles/base-nova/ui")
HOOKS_DIR = Path("apps/v4/registry/bases/base/hooks")
SKIP = {"node_modules", ".next", "out"}

# Rewrites from the registry build's paths to an installed app's paths.
REWRITES = [
    ('"@/styles/base-nova/ui/', '"@/components/ui/'),
    ('"@/registry/bases/base/hooks/', '"@/hooks/'),
    ('from "cn"', 'from "@/lib/utils"'),
]
FONT_MARKER = re.compile(r"\bcn-font-heading\b")
CN_MARKER = re.compile(r"\bcn-[a-z-]+\b")
STRING = re.compile(r'"([^"\\\n]*)"')


def strip_markers(text):
    """Drop the build's cn-* marker classes, as the shadcn CLI does on add."""
    def clean(match):
        value = match.group(1)
        if not CN_MARKER.search(value):
            return match.group(0)
        return '"%s"' % " ".join(t for t in value.split() if not CN_MARKER.fullmatch(t))
    return re.sub(r' className=""', "", STRING.sub(clean, text))


def fail(message):
    sys.exit("error: " + message)


def skill_version():
    match = re.search(r'^\s+version:\s*"?([0-9.]+)"?\s*$',
                      SKILL_MD.read_text(encoding="utf-8"), re.M)
    if not match:
        fail("no metadata.version in " + str(SKILL_MD.relative_to(ROOT)))
    return match.group(1)


def app_files(base):
    for path in sorted(base.rglob("*")):
        rel = path.relative_to(base)
        if path.is_file() and not SKIP.intersection(rel.parts):
            yield rel.as_posix(), path


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_manifest(commit=None):
    old = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
    upstream = old.get("upstream", {"repository": UPSTREAM_REPO, "commit": ""})
    if commit:
        upstream = {"repository": UPSTREAM_REPO, "commit": commit}
    data = {
        "version": skill_version(),
        "upstream": upstream,
        "files": {rel: sha256(path) for rel, path in app_files(APP)},
    }
    MANIFEST.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n",
                        encoding="utf-8")
    print("manifest: %d files, version %s" % (len(data["files"]), data["version"]))


def check_manifest(ui_dir):
    data = json.loads((ui_dir / "manifest.json").read_text(encoding="utf-8"))
    app = ui_dir / "app"
    listed = data["files"]
    present = dict(app_files(app))
    problems = ["missing: " + p for p in listed if p not in present]
    problems += ["not listed: " + p for p in present if p not in listed]
    problems += ["hash differs: " + p for p in listed
                 if p in present and sha256(present[p]) != listed[p]]
    return problems


def run(cmd, cwd):
    print("$ " + " ".join(cmd))
    if subprocess.run(cmd, cwd=str(cwd)).returncode != 0:
        fail("command failed: " + " ".join(cmd))


def copy_components(checkout):
    source = checkout / STYLE_DIR
    if not source.is_dir():
        fail("%s not found: run `pnpm --filter=v4 registry:build --style "
             "base-nova` in the checkout first" % STYLE_DIR)
    commit = subprocess.run(["git", "-C", str(checkout), "rev-parse", "HEAD"],
                            capture_output=True, text=True, check=True).stdout.strip()
    target = APP / "components" / "ui"
    target.mkdir(parents=True, exist_ok=True)
    for old in target.glob("*.tsx"):
        old.unlink()
    for path in sorted(source.glob("*.tsx")):
        text = path.read_text(encoding="utf-8")
        for old, new in REWRITES:
            text = text.replace(old, new)
        text = strip_markers(FONT_MARKER.sub("font-heading", text))
        if "@/styles/" in text or "@/registry/" in text:
            fail("unresolved registry import in " + path.name)
        (target / path.name).write_bytes(text.encode("utf-8"))
    hooks = APP / "hooks"
    hooks.mkdir(exist_ok=True)
    shutil.copyfile(checkout / HOOKS_DIR / "use-mobile.ts", hooks / "use-mobile.ts")
    license_text = (checkout / "LICENSE.md").read_text(encoding="utf-8")
    (target / "LICENSE-shadcn.md").write_bytes((
        "The components in this folder come from shadcn/ui (" + UPSTREAM_REPO
        + "), style base-nova, under the MIT license below.\n\n"
        + license_text).encode("utf-8"))
    print("components: %d from %s" % (len(list(source.glob("*.tsx"))), commit))
    return commit


def build_scratch(scratch):
    if scratch.exists() and any(scratch.iterdir()):
        fail("%s is not empty" % scratch)
    shutil.copytree(APP, scratch, dirs_exist_ok=True)
    (scratch / "design").mkdir(exist_ok=True)
    shutil.copyfile(PROFILE, scratch / "design" / "theme.css")
    run(["npm", "install", "--no-audit", "--no-fund"], scratch)
    run(["npx", "prettier", "--write", "."], scratch)
    run(["node", str(ROOT / "tools/package_theme_editor.cjs"), str(scratch)], scratch)
    for rel, _ in app_files(APP):
        shutil.copyfile(scratch / rel, APP / rel)
    shutil.copyfile(scratch / "design" / "theme.css", PROFILE)


def check_scratch(scratch):
    run(["npm", "run", "lint"], scratch)
    run(["npx", "prettier", "--check", "."], scratch)
    run(["npx", "tsc", "--noEmit"], scratch)
    run(["npm", "run", "build"], scratch)


def check_clone():
    with tempfile.TemporaryDirectory() as tmp:
        clone = Path(tmp) / "repo"
        run(["git", "clone", "--quiet", str(ROOT), str(clone)], tmp)
        problems = check_manifest(clone / "skill" / "sdd" / "ui")
    if problems:
        print("\n".join(problems))
        fail("the manifest does not match a fresh clone; commit the ui/ "
             "changes and run --check-clone")
    print("fresh clone: manifest matches")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("checkout", nargs="?", type=Path)
    parser.add_argument("scratch", nargs="?", type=Path)
    parser.add_argument("--manifest-only", action="store_true")
    parser.add_argument("--check-clone", action="store_true")
    args = parser.parse_args()
    if args.manifest_only:
        write_manifest()
        return
    if args.check_clone:
        check_clone()
        return
    if not (args.checkout and args.scratch):
        parser.error("a shadcn checkout and a scratch folder are required")
    commit = copy_components(args.checkout.resolve())
    build_scratch(args.scratch.resolve())
    write_manifest(commit)
    problems = check_manifest(UI)
    if problems:
        fail("; ".join(problems))
    run([sys.executable, "tools/admin_catalog.py", "--check"], ROOT)
    check_scratch(args.scratch.resolve())
    check_clone()


if __name__ == "__main__":
    main()
