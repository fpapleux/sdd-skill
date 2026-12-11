#!/usr/bin/env python3
"""Generate the admin indexes and check the kit against the approved inventory."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CHANGE = "0045-bundled-ui-blocks"
CONTRACT = ("regions", "cards", "fields", "actions", "variants", "slots",
            "states", "interactions", "keyboard", "responsive")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def entries(app, kind):
    records = {}
    filename = {"blocks": "block", "compositions": "composition"}[kind] + ".json"
    base = app / "components" / kind / "admin"
    for path in sorted(base.rglob(filename)):
        item = read(path)
        key = item["id"]
        if key in records:
            raise ValueError(f"{path}: duplicate {kind} ID {key}")
        if key != path.parent.relative_to(base).as_posix():
            raise ValueError(f"{path}: ID and folder differ: {key}")
        fields = (("name", "contains", "bestFor", "placement", "areas") if kind == "blocks"
                  else ("name", "area", "purpose", "bestFor", "template", "blockIds", "gallery"))
        for field in ("entry", *fields):
            if not item.get(field):
                raise ValueError(f"{key}: missing {field}")
        entry = path.parent / item["entry"]
        if entry.parent != path.parent or not entry.is_file():
            raise ValueError(f"{key}: unresolved entry {entry}")
        if kind == "compositions":
            for field in CONTRACT:
                if not item.get("contract", {}).get(field):
                    raise ValueError(f"{key}: missing contract.{field}")
            if item["gallery"] != "/gallery/admin/" + key:
                raise ValueError(f"{key}: inconsistent gallery route")
            route = app / ("app" + item["gallery"]) / "page.tsx"
            fixture = path.parent / "fixture.tsx"
            if (not route.is_file() or item["template"] not in route.read_text()
                    or f"@/components/compositions/admin/{key}/fixture" not in route.read_text()
                    or not fixture.is_file() or '"./index"' not in fixture.read_text()):
                raise ValueError(f"{key}: unresolved preview or template {route}")
        records[key] = item
    return records


def outputs(blocks, compositions):
    catalog = ["# Admin screen catalog", "",
               "Choose a screen purpose, review its options in the gallery, and record the selected composition and project slots.", ""]
    navigation = []
    last = None
    for key, c in sorted(compositions.items()):
        group = (c["area"], c["purpose"])
        if group != last:
            catalog += [f"## {group[0]} · {group[1]}", ""]
            last = group
        catalog += [f"### {c['name']}", "", c["bestFor"], "",
                    f"- Template: `{c['template']}`",
                    f"- Implementation: `components/compositions/admin/{key}/{c['entry']}`",
                    f"- Gallery: [{c['name']}]({c['gallery']})",
                    "- Blocks: " + ", ".join(c["blockIds"])]
        for field in CONTRACT:
            catalog.append(f"- {field.capitalize()}: " + ", ".join(c["contract"][field]))
        catalog.append("")
        navigation.append({k: c[k] for k in ("area", "purpose", "name", "bestFor", "gallery")})
    index = ["# Admin block index", ""]
    for key, b in sorted(blocks.items()):
        index += [f"## {b['name']}", "", b["contains"], "", f"- Best for: {b['bestFor']}",
                  f"- Placement: {b['placement']}", "- Areas: " + ", ".join(b["areas"]),
                  f"- Implementation: `components/blocks/admin/{key}/{b['entry']}`", ""]
    return {"ADMIN-CATALOG.md": "\n".join(catalog), "ADMIN-BLOCKS.md": "\n".join(index),
            "app/gallery/admin/navigation.json": json.dumps(navigation, indent=2, ensure_ascii=False) + "\n"}


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def check_baseline(change, baseline):
    """Catch coordinated omissions from the reviewed map and the shipped kit."""
    screens = (change / "admin-screen-catalog.md").read_text().splitlines()
    inventory = (change / "ecommerce-block-inventory.md").read_text().splitlines()
    expected = {}
    for line in screens:
        if line.startswith("## "):
            area = slug(line[3:].split(" · ")[0])
        if re.match(r"^\| [^|]+ · \d+ \|", line):
            purpose, content = (s.strip() for s in line.strip("|").split("|"))
            for name in re.findall(r"\*\*(.+?)\*\*", content):
                expected["/".join((area, slug(purpose.split(" · ")[0]), slug(name)))] = name
    for line in inventory:
        fields = [s.strip() for s in line.strip("|").split("|")]
        if line.startswith("| Product ") and len(fields) == 4:
            purpose, name = fields[:2]
            expected[f"ecommerce/{slug(purpose)}/{slug(name)}"] = name
    if expected != baseline["compositions"]:
        differences = sorted(k for k in expected.keys() | baseline["compositions"].keys()
                             if expected.get(k) != baseline["compositions"].get(k))
        raise ValueError(f"baseline composition mismatch: {differences}")
    sources = {}
    for filename in ("admin-block-index.md", "ecommerce-block-inventory.md"):
        active = False
        for line in (change / filename).read_text().splitlines():
            if line.startswith("| Block |"):
                active = True
            elif not line.startswith("|"):
                active = False
            elif active and not line.startswith("| ---"):
                name = line.split("|")[1].strip()
                source = filename + "#" + name
                sources[source] = name
    mapped = [source for record in baseline["blocks"].values() for source in record["sources"]]
    if set(mapped) != sources.keys() or len(mapped) != len(sources):
        raise ValueError("baseline block source mismatch: " + str(sorted(set(mapped) ^ sources.keys())))


def catalog(root, check, scope=None):
    ui = root / "skill/sdd/ui"
    app = ui / "app"
    baseline = read(root / "tools/admin_catalog_baseline.json")
    change = next((root / "specs" / loc / CHANGE for loc in ("changes", "archive")
                   if (root / "specs" / loc / CHANGE).is_dir()), None)
    if not change:
        raise ValueError("approved catalog snapshots missing")
    proposal = (change / "proposal.md").read_text()
    for name in ("admin-screen-catalog.md", "admin-block-index.md", "ecommerce-block-inventory.md"):
        pinned = re.search(r'^\| \[' + re.escape(name) + r'\].*?`([0-9a-f]{64})`', proposal, re.M)
        if not pinned or digest(change / name) != pinned[1] or baseline["sources"].get(name) != pinned[1]:
            raise ValueError(f"{name}: approved snapshot mismatch")
    check_baseline(change, baseline)
    blocks = entries(app, "blocks")
    compositions = entries(app, "compositions")
    for key, c in compositions.items():
        absent = set(c["blockIds"]) - blocks.keys()
        if absent:
            raise ValueError(f"{key}: unresolved blocks: {sorted(absent)}")
    if check:
        for kind, records in (("compositions", compositions), ("blocks", blocks)):
            required = baseline[kind].keys()
            if scope and scope != "products":
                required = {key for key in required if key.startswith(scope.rstrip("/") + "/")}
            elif scope == "products":
                required = {key for key in required if key.startswith(("ecommerce/product-", "ecommerce/products/"))}
            if scope and not any(k.startswith(scope.rstrip("/") + "/") for k in baseline["compositions"]) and scope != "products":
                raise ValueError(f"unknown catalog scope: {scope}")
            missing = sorted(required - records.keys())
            if missing:
                raise ValueError(f"missing {kind} ({len(missing)}): " + ", ".join(missing))
            for key, record in records.items():
                reference = baseline[kind].get(key)
                if reference and record["name"].casefold() != (reference if kind == "compositions" else reference["name"]).casefold():
                    raise ValueError(f"{key}: name differs from approved baseline")
            unknown = sorted(records.keys() - baseline[kind].keys())
            if unknown:
                raise ValueError(f"unmapped {kind}: " + ", ".join(unknown))
    for name, content in outputs(blocks, compositions).items():
        target = app / name
        if check:
            if not target.is_file() or target.read_text() != content:
                raise ValueError(f"stale generated index: {name}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)
    if check:
        from ui_release import check_manifest
        problems = check_manifest(ui)
        if problems:
            raise ValueError("\n".join(problems))
        for key, c in sorted(compositions.items()):
            print(f"{key} -> {c['gallery']} ({', '.join(c['blockIds'])})")
    print(f"{len(compositions)} compositions, {len(blocks)} blocks")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--scope", help="check one area/purpose prefix, or products for all Product contracts")
    args = parser.parse_args()
    try:
        catalog(ROOT, args.check, args.scope)
    except (ValueError, KeyError, OSError) as exc:
        sys.exit(f"error: {exc}")


if __name__ == "__main__":
    main()
