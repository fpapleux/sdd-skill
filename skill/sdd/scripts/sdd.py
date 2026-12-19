#!/usr/bin/env python3
"""sdd.py — deterministic helper for the SDD skill (Python 3 standard library only).

Agents call this script for everything that must not depend on judgment:
IDs, status transitions, approvals, coverage checks and archiving. It runs the
same way from Claude Code, Codex, a git hook or a terminal.

    python3 sdd.py init --assurance internal
    python3 sdd.py new parse-duration --title "Parse durations" --capability duration=DUR
    python3 sdd.py status [--json]
    python3 sdd.py check [--stage spec|plan|implement|verify]
    python3 sdd.py analyze [--change ID] [--json]
    python3 sdd.py next [--change ID]
    python3 sdd.py approve plan --evidence "Operator in chat: 'approve'"
    python3 sdd.py advance implementing
    python3 sdd.py archive
    python3 sdd.py next-req DUR
    python3 sdd.py use 0002-other-change
    python3 sdd.py test T3
    python3 sdd.py sort-failures failed.txt
    python3 sdd.py stakeholders interview
    python3 sdd.py stakeholders return finance.md
    python3 sdd.py stakeholders close --evidence "All returns are in (product owner, chat)"
    python3 sdd.py defect add --test test_REQ_DUR_001_S1_parses --severity major
    python3 sdd.py defect decide D1 fix-now --evidence "Operator in chat: 'fix it now'"
    python3 sdd.py defect close D1 --evidence "T4 green: 1 passed"
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import hashlib
import io
import json
import os
import posixpath
import re
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path
from xml.etree import ElementTree as ET

if __package__:
    from . import ui_theme, ui_theme_editor
else:
    import ui_theme
    import ui_theme_editor

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL_DIR / "templates"
UI_DIR = SKILL_DIR / "ui"  # the shipped UI standard: manifest.json, app/, profile/

LEVELS = ["prototype", "internal", "production", "critical"]
LEVEL_MEANING = {
    "prototype": "Demo, experiment or learning; may be thrown away. Happy-path tests come "
                 "first, and each change keeps a Known gaps list instead of failure cases.",
    "internal": "Used by you or your team, with real data and a small blast radius. Every "
                "scenario is test-first; bad input, wrong state and dependency failures are covered.",
    "production": "External users or business data that must persist. The six core failure "
                  "categories are covered, and review and verification are independent.",
    "critical": "Money, security, safety, regulation or irreversible effects. Production rigor "
                "plus concurrency, rule combinations and invariants.",
}

CATEGORIES = {
    "happy": "Happy path",
    "validation": "Input validation",
    "boundary": "Boundaries",
    "state": "State & sequence",
    "access": "Access",
    "dependency": "Dependency failure",
    "concurrency": "Concurrency",
    "combination": "Rule combinations",
    "invariant": "Invariants",
}
REQUIRED = {
    "prototype": ["happy"],
    "internal": ["happy", "validation", "state", "dependency"],
    "production": ["happy", "validation", "boundary", "state", "access", "dependency"],
    "critical": list(CATEGORIES),
}

SIZE_CAPS = {"mini": 200, "standard": 400, "full": 800}
SIZES_AVAILABLE = ["mini", "standard"]
# REQ-CHG-001: the files of every change, at every size, in this order (execution-log.md follows them).
CHANGE_FILES = ["proposal.md", "spec.md", "clarifications.md", "design.md", "tasks.md", "verification.md"]
EARLIER_SPEC = "spec-delta.md"  # REQ-CHG-004: Requirements and Known gaps of the earlier standard layout
MINI_DESIGN_LABEL = "> Mini change: short design notes, with no failure modes or contracts."  # REQ-CHG-002
MINI_PROPOSAL_LABEL = "> Mini change: one gate, where the plan approval covers the spec and the plan."
BOTH_SPECS_ERROR = "the change has both spec.md and spec-delta.md: keep one"  # REQ-CHG-004.N1
# REQ-CHG-005: where migrate puts each section of an earlier mini spec.md; any other section goes to proposal.md.
MIGRATE_ROUTES = {"Requirements": "spec.md", "Known gaps": "spec.md", "Clarifications": "clarifications.md",
                  "Design notes": "design.md", "Tasks": "tasks.md", "Mutations": "tasks.md",
                  "Verification": "verification.md"}
EXECUTION_LOG = "execution-log.md"  # REQ-ORC-013: written by `new`, never read by a check
FINDINGS = "findings.md"  # REQ-BSL-004: a baseline's findings report, written by `baseline`
FINDINGS_ERROR = "a baseline needs its findings report: write findings.md for the developers"
LINKS = "test-links.md"  # REQ-BSL-010: a baseline's links from its scenarios to existing tests
HOLDS = "specs/holds.md"  # REQ-BSL-013: the hold record, written only by sdd.py
HOLD_HEADER = ("Baseline", "Status", "Since", "Evidence", "Lifted", "Lift evidence")
EXECUTION_LOG_TEXT = ("| Timestamp | Agent model | Effort level | Action | Result |\n"
                      "| --- | --- | --- | --- | --- |\n")
TYPES = ["feature", "defect", "hardening"]
STATUS_ORDER = ["draft", "clarifying", "spec-approved", "designed", "planned",
                "implementing", "verifying", "verified", "archived"]
STATUSES = STATUS_ORDER + ["blocked", "abandoned"]
UNLOCKED_STATUSES = {"draft", "clarifying"}
TERMINAL = {"archived", "abandoned"}
# Moves `advance` may make; gates (approve spec/plan/results) are the only other way forward.
TRANSITIONS = {
    "mini": {
        "planned": {"implementing"},
        "implementing": {"verifying"},
        "verifying": {"implementing", "verified"},
    },
    "standard": {
        "draft": {"clarifying"},
        "clarifying": {"draft"},
        "spec-approved": {"designed"},
        "planned": {"implementing"},
        "implementing": {"verifying"},
        "verifying": {"implementing"},
    },
}
# Every status at or past the first one requires that gate's approval record.
REQUIRED_APPROVALS = {
    "mini": [("planned", "plan")],
    "standard": [("spec-approved", "spec"), ("planned", "plan"), ("verified", "results")],
}
# An approval marked ultra (REQ-APR-005): the exact Gate cell and the gate it counts as.
ULTRA_GATES = {"spec (ultra)": "spec", "plan (ultra)": "plan"}
# The gates only the operator approves: `--ultra` is refused on each (REQ-APR-006).
OPERATOR_GATES = ("intent", "results", "amend", "constitution", "design", "resilience-exception")
AMENDABLE = {"spec-approved", "designed", "planned", "implementing", "verifying"}
STAGES = ["spec", "plan", "implement", "verify"]
TIERS = ["light", "mid", "strong"]
INDEPENDENT_RUNNERS = ("fresh session", "subagent (strong)")  # at production and above

REQ_HEAD = re.compile(
    r"^### (REQ-([A-Z][A-Z0-9]{1,5})-(\d{3,}))(?:\s+\[(MODIFIED|REMOVED)\])?\s*(.*)$")
REQ_TOKEN = re.compile(r"REQ-([A-Z][A-Z0-9]{1,5})-(\d{3,})")
FENCE = re.compile(r"^\s*(```|~~~)")
BULLET = re.compile(r"^\s*[-*] ")
FM_ENTRY = re.compile(r"^(FM(\d+)|None)(?=[ :—]|$)")
INTERFACE_LINE = re.compile(r"^\s*[-*]\s+interface\s*:(.*)$", re.I)
CONTRACT_ENTRY = re.compile(r"^###(?!#)(.*)$")
CLAUSE_WORD = re.compile(r"[A-Za-z]{5,}")
LETTERS = re.compile(r"[A-Za-z]+")
NA_OUTCOME = re.compile(r"^N/A\s*[:—]\s*(.*)$", re.I)
SCENARIO_REF = re.compile(r"REQ-[A-Z][A-Z0-9]{1,5}-\d{3,}\.[A-Z]\d+")
TASK_LINE = re.compile(r"^\s*[-*]\s*\[( |x|X)\]\s*(.*)$")
TASK_ID = re.compile(r"^(T\d+)\b(.*)$")
EVIDENCE_LINE = re.compile(r"^\s+[-*]\s*(test|red|green)\s*:\s*(.*)$", re.I)
TIER_LINE = re.compile(r"^\s+[-*]\s*tier\s*:\s*(.*)$", re.I)
NA_LINE = re.compile(r"^\s*[-*]\s*N/A\s+([A-Za-z-]+)\s*(?::|—|–|\s-\s)\s*(.*)$", re.I)
REASON_LINE = re.compile(r"^\s*Reason\s*:\s*(.+)$", re.I)
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CAP_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PREFIX = re.compile(r"^[A-Z][A-Z0-9]{1,5}$")
FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
PLACEHOLDERS = {"", "-", "…", "...", "todo", "tbd", "n/a"}
FAILURE_WORDS = re.compile(r"fail|error|assert|expected|exception|traceback|raise|panic|"
                           r"not equal|!=|mismatch|undefined|cannot|missing|not found", re.I)
SETUP_ERRORS = re.compile(r"ImportError|ModuleNotFoundError|SyntaxError|IndentationError|"
                          r"Cannot find module|command not found", re.I)
UNCOUNTED_SECTIONS = ("Clarifications", "Tasks", "Mutations", "Verification", "Amendments", "Approvals")
FINDING_TYPES = ["ambiguity", "contradiction", "untestable", "coverage", "weak-negative",
                 "conflict", "scope"]
MUTATION_LINE = re.compile(r"^\s*[-*]\s*(M\d+)\b\s*(.*)$")
MUTATION_TEXT = re.compile(r"^\s+[-*]\s*(find|replace)\s*:(.*)$", re.I)
ROUND_HEAD = re.compile(r"^### Round (\d+)\b(.*)$")
FINDING_LINE = re.compile(r"^\s*[-*]\s*(F\d+)\s*\[([A-Za-z-]+)\]\s*(.*)$")
QUESTION_LINE = re.compile(r"^\s*[-*]\s*(Q\d+)\b\s*(.*)$")
ANSWER_LINE = re.compile(r"^\s+[-*]\s*Answer\s*:\s*(.*)$", re.I)
UNANSWERED = {"", "pending", "?", "tbd", "todo"}
LOCKED_SECTIONS = ("Intent", "Defect", "Scope", "Requirements", "Known gaps")
OPTIONAL_LOCKED = ("Topics", "Terms", "Stakeholder input")  # REQ-PRP-002: locked from the main file when they hold text
DEFECT_FIELDS = ("Symptom", "Reproduce", "Current behavior", "Expected behavior", "Violates")
DEFECT_FIELD = re.compile(r"^\s*[-*]\s*([A-Za-z][A-Za-z ]*?)\s*:\s*(.*)$")
AMENDMENT_ENTRY = re.compile(r"^\s*[-*]\s*A\d+\b")
LOCK_ERROR = "the spec changed since it was approved"
INTENT_LOCK_ERROR = (f"{LOCK_ERROR} (the approved intent: Intent, Defect, Scope, Topics, Terms or Stakeholder input): "
                     "log it under ## Amendments and get the operator's approval (sdd amend)")  # REQ-APR-009
INTENT_SECTIONS = ("Intent", "Defect", "Scope")  # REQ-APR-009: locked by the intent gate, with OPTIONAL_LOCKED
CORE_TOPICS = ("why", "outcome", "users", "today", "scope", "priority", "must-never", "unknowns", "stakeholders")
CONDITIONAL_TOPICS = ("terms", "data", "systems", "constraints", "quality", "ui", "risk", "impact")
TOPIC_HEADER = ("Topic", "Answer", "Source")
TABLE_PLACEHOLDERS = {"", "-", "…", "tbd", "todo", "n/a"}  # compared with the case ignored
TERM_HEADER = ("Term", "Meaning", "Source")
STAKEHOLDERS = "stakeholders"  # the round's folder in a change (REQ-STK-001)
ROUND_STATUS_ERROR = "change is '{}': a stakeholder round applies to an open change (draft or clarifying)"
NO_ROUND_ERROR = "no stakeholder round: write the interview file first (sdd stakeholders interview)"
RETURNS_KEY = "stakeholder_returns"  # front matter: label=fingerprint of each stored return (REQ-STK-003)
POINT_LINE = re.compile(r"^- (P\d+) ")  # a point line of a return file
LABEL = re.compile(r"^[a-z0-9-]{1,40}$")  # a stakeholder label: it names the stored file (REQ-STK-003)
NEAR_POINT = re.compile(r"^[-*] [Pp]\d")  # a line that looks like a point (leading spaces removed)
INPUT_HEADER = ("Point", "Input", "Disposition")  # the ## Stakeholder input table (REQ-STK-004)
LEXICON_SKELETON = "# Lexicon\n\n## Terms\n| Term | Meaning | Source |\n| --- | --- | --- |\n"  # REQ-LEX-001
LEXICON = "specs/lexicon.md"
CONSTITUTION_ERROR = "the constitution changed since approval"
DESIGN_DRIFT = "the design has unapproved changes"
CONSTITUTION_BOOKKEEPING = ("approved", "fingerprint", "approved_level")
ROW_FINGERPRINT = re.compile(
    r"· fingerprint ([0-9a-f]{12}) · level ([a-z]+)(?: · assurance lowered [a-z]+ → [a-z]+)?\s*$")
DESIGN_ROW = re.compile(r"· fingerprint ([0-9a-f]{12})\s*$")
DESIGN_APPROVALS_HEADER = "# Design approvals\n\n## Approvals\n| Gate | Date | Evidence |\n| --- | --- | --- |\n"
VERDICT_LINE = re.compile(r"^\s*(?:(?:[-*+]|\d+[.)])\s+)?[*_]*verdict[*_]*\s*:[*_\s]*([A-Za-z]*)(.*)$", re.I)
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build",
             ".tox", ".mypy_cache", ".pytest_cache", "target", ".next"}
CHANGE_KEYS = ["id", "title", "type", "size", "assurance", "status", "capabilities", "created"]


class SddError(Exception):
    """A user-facing failure: printed as 'error: ...' with exit code 1."""


# ---------------------------------------------------------------- text helpers

def today() -> str:
    return dt.date.today().isoformat()


def strip_comments(text: str) -> str:
    """Remove HTML comments: template guidance never counts as content."""
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def counted_lines(text: str) -> int:
    """Cap spec/design length; exclude comments, task bookkeeping and review records."""
    clean = strip_comments(text)
    for name in UNCOUNTED_SECTIONS:
        clean = re.sub(rf"^## {name}\n.*?(?=^## |\Z)", "", clean, flags=re.S | re.M)
    return len(clean.splitlines())


def spec_hash(text: str, main: str = None) -> str:
    """Fingerprint of the approved contract: the locked sections of the whole change, then Topics, Terms and
    Stakeholder input of the main file (`main`, its text) each only when it holds text, whitespace-normalized."""
    secs = sections(strip_comments(text))
    main_secs = sections(blank_fences(strip_comments(main))) if main is not None else {}
    named = [(name, secs) for name in LOCKED_SECTIONS] + [(name, main_secs) for name in OPTIONAL_LOCKED]
    named.append(("Resilience departures", main_secs))
    parts = []
    for name, source in named:
        lines = [" ".join(line.split()) for line in source.get(name, "").splitlines() if line.strip()]
        if lines or name in LOCKED_SECTIONS:  # an absent or comment-only optional section adds nothing
            parts.append(name + "\n" + "\n".join(lines))
    return hashlib.sha256("\n\n".join(parts).encode()).hexdigest()[:12]


def intent_hash(main: str) -> str:
    """Fingerprint of the approved intent, read from the main file: Intent, Defect without its Root cause
    line, Scope, then Topics, Terms and Stakeholder input each only when it holds text, normalized as spec_hash does."""
    secs = sections(strip_comments(main))
    main_secs = sections(blank_fences(strip_comments(main)))
    named = [(name, secs) for name in INTENT_SECTIONS] + [(name, main_secs) for name in OPTIONAL_LOCKED]
    parts = []
    for name, source in named:
        lines = [" ".join(line.split()) for line in source.get(name, "").splitlines() if line.strip()]
        if name == "Defect":  # filling in the Root cause is the Implementer's work, not an intent edit
            lines = [line for line in lines
                     if (DEFECT_FIELD.match(line) or [None, ""])[1].strip().lower() != "root cause"]
        if lines or name in INTENT_SECTIONS:
            parts.append(name + "\n" + "\n".join(lines))
    return hashlib.sha256("\n\n".join(parts).encode()).hexdigest()[:12]


def is_test_path(rel: str) -> bool:
    """True for files that, by common convention, hold tests."""
    parts = rel.replace("\\", "/").split("/")
    name, folders = parts[-1], [p.lower() for p in parts[:-1]]
    stem = name.split(".")[0]
    return (any(f in ("test", "tests", "__tests__", "spec", "testing") for f in folders)
            or name.lower().startswith(("test_", "test."))
            or bool(re.search(r"_(test|spec)$", stem.lower()))
            or bool(re.search(r"\.(test|spec)\.[^.]+$", name.lower()))
            or bool(re.search(r"(Test|Tests|Spec)$", stem)))


def read_front_matter(text: str) -> dict:
    match = FRONT_MATTER.match(text)
    if not match:
        return {}
    data = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()
    return data


def set_front_matter(text: str, key: str, value: str) -> str:
    match = FRONT_MATTER.match(text)
    if not match:
        raise SddError("file has no front matter")
    block = match.group(1)
    line = f"{key}: {value}"
    if re.search(rf"^{re.escape(key)}:.*$", block, re.M):
        block = re.sub(rf"^{re.escape(key)}:.*$", lambda _: line, block, count=1, flags=re.M)
    else:
        block += "\n" + line
    return f"---\n{block}\n---\n" + text[match.end():]


def change_text(path: Path, main: str = None) -> str:
    """The whole change as one document (REQ-CHG-003): proposal.md plus its sibling files (content from
    their first '## ' heading on) in CHANGE_FILES order, spec.md or else the earlier spec-delta.md second
    (REQ-CHG-004), a missing file read as empty. An earlier mini change is its spec.md alone. `main`, when
    given, stands for the main file's text (a text built in memory before it is written)."""
    text = path.read_text() if main is None else main
    if path.name != "proposal.md":
        return text
    parts = [text.rstrip("\n")]
    spec = CHANGE_FILES[1] if (path.parent / CHANGE_FILES[1]).exists() else EARLIER_SPEC
    for name in [spec] + CHANGE_FILES[2:]:
        extra = path.parent / name
        if extra.exists():
            body = extra.read_text()
            start = re.search(r"^## ", body, re.M)
            parts.append(body[start.start():].rstrip("\n") if start else "")
    return "\n\n".join(parts) + "\n"


def test_command(clean_text: str) -> str:
    match = re.search(r"Test command\s*:[ \t]*(.*)", clean_text)
    return match.group(1).strip().strip("`").strip() if match else ""


def design_text(path: Path) -> str:
    """The design a rule reads: design.md of a standard change, the Design notes of a mini one, read from
    the whole change so both mini layouts work (REQ-CHG-003.S5)."""
    if read_front_matter(path.read_text()).get("size") == "standard":
        design = path.parent / "design.md"
        return strip_comments(design.read_text()) if design.exists() else ""
    return sections(strip_comments(change_text(path))).get("Design notes", "")


def design_line(design: str, key: str) -> str:
    """The text of the design's first list line `- <key>: ...`, without backticks ("" when absent)."""
    match = re.search(rf"^\s*[-*]\s*{re.escape(key)}\s*:[ \t]*(.*)$", design, re.M)
    return match.group(1).strip().strip("`").strip() if match else ""


def test_component(design: str) -> str:
    """The design's component test command template ("" when absent), for the method and later tools."""
    return design_line(design, "Test component")


def drop_front_matter(text: str, key: str) -> str:
    match = FRONT_MATTER.match(text)
    if not match:
        return text
    block = re.sub(rf"^{re.escape(key)}:.*\n?", "", match.group(1) + "\n", flags=re.M).rstrip("\n")
    return f"---\n{block}\n---\n" + text[match.end():]


def approvals(text: str) -> list:
    """Gate names recorded in the '## Approvals' table."""
    rows = []
    for line in sections(strip_comments(text)).get("Approvals", "").splitlines():
        cells = table_cells(line) if line.strip().startswith("|") else []
        if cells and not is_separator(cells) and cells[0].lower() != "gate":
            rows.append(cells[0])
    return rows


def sections(text: str) -> dict:
    """Map each top-level '## Name' heading to its body (front matter excluded)."""
    body = text[FRONT_MATTER.match(text).end():] if FRONT_MATTER.match(text) else text
    result, name, lines = {}, None, []
    for line in body.splitlines():
        if line.startswith("## "):
            if name is not None:
                result[name] = "\n".join(lines)
            name, lines = line[3:].strip(), []
        elif name is not None:
            lines.append(line)
    if name is not None:
        result[name] = "\n".join(lines)
    return result


def run_in_ultra(text: str) -> bool:
    """True when the Approvals table holds a marked cell, exactly (REQ-APR-005)."""
    return any(gate.strip() in ULTRA_GATES for gate in approvals(text))


def table_cells(line: str) -> list:
    """Split a markdown table row on unescaped pipes."""
    parts = re.split(r"(?<!\\)\|", line.strip())
    if parts and parts[0].strip() == "":
        parts = parts[1:]
    if parts and parts[-1].strip() == "":
        parts = parts[:-1]
    return [p.strip().replace("\\|", "|") for p in parts]


def is_separator(cells: list) -> bool:
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c) for c in cells)


def blank_fences(text: str) -> str:
    """The text with each line of fenced code blanked (the fence lines too), line numbers kept."""
    out, fence = [], None
    for line in text.splitlines():
        if FENCE.match(line):
            marker = FENCE.match(line).group(1)[0]
            if fence is None:
                fence = marker
            elif marker == fence:
                fence = None
            out.append("")
        else:
            out.append("" if fence else line)
    return "\n".join(out)


def read_table(body: str, header) -> list | None:
    """The rows of the section's first table, each padded to the header's width; None when its first
    table line is not the header (cells trimmed, case ignored). A blank or other line ends the table."""
    lines = body.splitlines()
    start = next((i for i, line in enumerate(lines) if line.strip().startswith("|")), None)
    if start is None or [c.lower() for c in table_cells(lines[start])] != [h.lower() for h in header]:
        return None
    rows = []
    for line in lines[start + 1:]:
        if not line.strip().startswith("|"):
            break
        cells = table_cells(line)
        if not is_separator(cells):
            rows.append((cells + [""] * len(header))[:len(header)])
    return rows


def heading_count(text: str, name: str) -> int:
    """How many lines are `## <name>` once comments are removed and fenced code is blanked."""
    return sum(1 for line in blank_fences(strip_comments(text)).splitlines() if line.rstrip() == f"## {name}")


def check_topics(main_secs: dict, whole: str, report, err, warn):
    """REQ-PRP-001: the Topics table of the main change file covers every core topic."""
    def topic_error(message):
        report.topic_errors.append(message)
        err(message)

    if heading_count(whole, "Topics") > 1:  # sections() keeps only the last of two
        err("the change has two '## Topics' sections")
    if "Topics" not in main_secs:
        report.uncovered_topics.extend(CORE_TOPICS)
        return topic_error("missing '## Topics' section: record the proposal interview")
    rows = read_table(main_secs["Topics"], TOPIC_HEADER)
    if rows is None:
        report.uncovered_topics.extend(CORE_TOPICS)
        return topic_error("the Topics table needs the header | " + " | ".join(TOPIC_HEADER) + " |")
    seen, twice = set(), set()
    for name, answer, source in rows:
        if name.lower() in seen:  # a topic is covered by its first row
            if name.lower() not in twice:
                twice.add(name.lower())
                err(f"topic {name} is recorded twice")
            continue
        seen.add(name.lower())
        core = name.lower() in CORE_TOPICS
        if not core and name.lower() not in CONDITIONAL_TOPICS:
            warn(f"unknown topic {name}")
        problems = []
        reason = NA_OUTCOME.match(answer)
        if answer.lower() in TABLE_PLACEHOLDERS:
            problems.append(f"topic {name} has no answer")
        elif reason and len(reason.group(1).split()) < 3:
            problems.append(f"topic {name}: N/A needs a reason of at least 3 words")
        if source.lower() in TABLE_PLACEHOLDERS:
            problems.append(f"topic {name} has no source")
        if problems and core and name.lower() not in report.uncovered_topics:
            report.uncovered_topics.append(name.lower())
        for problem in problems:
            (topic_error if core else err)(problem)
    for name in CORE_TOPICS:
        if name not in seen:
            report.uncovered_topics.append(name)
            topic_error(f"topic {name} is not covered: answer it or write N/A: <reason>")
    report.uncovered_topics.sort(key=CORE_TOPICS.index)


def term_problems(rows: list, prefix: str = "") -> tuple:
    """REQ-LEX-002: the terms of a Terms table, each (term, meaning, source) as first written, and the
    errors of its rows, each starting with `prefix`."""
    terms, problems, first, twice = [], [], {}, set()
    for term, meaning, source in rows:
        if term.lower() in TABLE_PLACEHOLDERS:
            problems.append(f"{prefix}a Terms row has no term")
            continue
        if term.lower() in first:  # a term is defined by its first row
            if term.lower() not in twice:
                twice.add(term.lower())
                problems.append(f"{prefix}term {first[term.lower()]} is listed twice")
            continue
        first[term.lower()] = term
        if meaning.lower() in TABLE_PLACEHOLDERS:
            problems.append(f"{prefix}term {term} has no meaning")
        if source.lower() in TABLE_PLACEHOLDERS:
            problems.append(f"{prefix}term {term} has no source")
        terms.append((term, meaning, source))
    return terms, problems


def same_entry(one: tuple, other: tuple) -> bool:
    """Whether two (meaning, source) pairs are equal once runs of spaces are collapsed (REQ-LEX-002.B3)."""
    return [" ".join(cell.split()) for cell in one] == [" ".join(cell.split()) for cell in other]


def read_lexicon(project) -> tuple:
    """REQ-LEX-002: whether specs/lexicon.md exists, its terms and its problems."""
    path = project.root / LEXICON
    if not path.exists():
        return False, [], []
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return True, [], [f"{LEXICON} can't be read: {exc}"]
    body = sections(blank_fences(strip_comments(text))).get("Terms")
    rows = read_table(body, TERM_HEADER) if body is not None else None
    if rows is None:
        return True, [], [f"{LEXICON} is not a valid lexicon: no Terms table"]
    terms, problems = term_problems(rows, f"{LEXICON}: ")
    return True, terms, problems


def check_terms(project, main_secs: dict, whole: str, open_: bool, err, warn):
    """REQ-LEX-002: the Terms table of the main change file, and the lexicon when the change has a term."""
    if heading_count(whole, "Terms") > 1:  # sections() keeps only the last of two
        err("the change has two '## Terms' sections")
    if "Terms" not in main_secs:
        return
    rows = read_table(main_secs["Terms"], TERM_HEADER)
    if rows is None:  # a section with no table (a comment only, once removed) holds no term
        if any(line.strip().startswith("|") for line in main_secs["Terms"].splitlines()):
            err("the Terms table needs the header | " + " | ".join(TERM_HEADER) + " |")
        return
    terms, problems = term_problems(rows)
    for problem in problems:
        err(problem)
    if terms:
        _, lexicon, lexicon_problems = read_lexicon(project)
        for problem in lexicon_problems:
            err(problem)
        entries = {term.lower(): (meaning, source) for term, meaning, source in lexicon}
        for term, meaning, source in terms if open_ else ():  # the warning is for a draft only
            if term.lower() in entries and not same_entry(entries[term.lower()], (meaning, source)):
                warn(f"term {term} changes the lexicon's entry")


def check_stakeholders(project, path: Path, fm: dict, main_secs: dict, err):
    """REQ-STK-004: while returns are recorded, every stored point has one row in ## Stakeholder input."""
    returns = read_returns(fm)
    if not returns:
        return
    points, broken = {}, set()  # point, case ignored -> its stored form (label.P<n>); labels not read
    for label, recorded in returns.items():
        stored = path.parent / STAKEHOLDERS / "returns" / f"{label}.md"
        if not stored.is_file():
            broken.add(label)
            err(f"the return of {label} is missing: a stored return is preserved with the change")
            continue
        data = stored.read_bytes()
        try:
            same = fingerprint(data) == recorded
            found = read_return(data, path.parent.name)[1] if same else []
        except (UnicodeDecodeError, SddError):
            same = False
        if not same:
            broken.add(label)
            err(f"the return of {label} changed since it was stored: a stored return is kept as given")
            continue
        for point in found:
            points[f"{label}.{point}".lower()] = f"{label}.{point}"
    if "Stakeholder input" not in main_secs:
        return err("missing '## Stakeholder input' section: reconcile the stakeholder returns")
    rows = read_table(main_secs["Stakeholder input"], INPUT_HEADER)
    if rows is None:
        return err("the Stakeholder input table needs the header | " + " | ".join(INPUT_HEADER) + " |")
    seen = set()
    for point, text, disposition in rows:
        if point.partition(".")[0].lower() in broken:  # its return has its own error
            continue
        if point.lower() not in points:
            err(f"row {point} names no point of a stored return")
            continue
        name = points[point.lower()]
        if point.lower() in seen:
            err(f"stakeholder point {name} has two rows")
            continue
        seen.add(point.lower())
        if not text.strip():
            err(f"stakeholder point {name} has no input text")
        keyword, colon, rest = (part.strip() for part in disposition.partition(":"))
        keyword = keyword.lower() + colon
        if keyword == "conflict":
            err(f"stakeholder point {name} is an open conflict: the product owner decides it "
                "(decided: <decision>)")
        elif keyword == "decided:" and not rest:
            err(f"stakeholder point {name}: 'decided:' needs the product owner's decision")
        elif keyword == "drift:" and rest == path.parent.name:
            err(f"stakeholder point {name}: drift must name another change")
        elif keyword == "drift:" and rest:
            folders = (project.changes / rest, project.archive / rest)
            if not (re.match(r"^\d{4}-", rest) and SLUG.match(rest[5:]) and any(f.is_dir() for f in folders)):
                err(f"stakeholder point {name}: drift change {rest} does not exist")
        elif keyword not in ("merged", "decided:"):
            err(f"stakeholder point {name}: unknown disposition '{disposition}' "
                "(merged, conflict, decided: …, drift: …)")
    for key, point in points.items():
        if key not in seen:
            err(f"stakeholder point {point} has no row in ## Stakeholder input: no point may be dropped")


def change_terms(path: Path) -> list:
    """The terms of a change's Terms table, read from its main file, each (term, meaning, source)."""
    body = sections(blank_fences(strip_comments(path.read_text()))).get("Terms")
    rows = read_table(body, TERM_HEADER) if body is not None else None
    return term_problems(rows or [])[0]


def term_row(term: tuple) -> str:
    return "| " + " | ".join(cell.replace("|", "\\|") for cell in term) + " |"


def merge_lexicon(text: str, terms: list) -> tuple:
    """REQ-LEX-003: the lexicon text with the change's terms merged in, the terms added and those changed.
    New rows go after the last line of the Terms table; every other line keeps its bytes."""
    lines = text.splitlines(keepends=True)
    view = blank_fences(re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), text)).splitlines()
    head = max(i for i, line in enumerate(view) if line.startswith("## ") and line[3:].strip() == "Terms")
    start = next(i for i in range(head + 1, len(view)) if view[i].strip().startswith("|"))
    end = start
    while end + 1 < len(view) and view[end + 1].strip().startswith("|"):
        end += 1
    eol = "\r\n" if "\r\n" in text else "\n"
    if not lines[end].endswith(("\n", "\r")):
        lines[end] += eol
    ending = lines[end][len(lines[end].rstrip("\r\n")):]
    index = {}  # term (case ignored) -> (line number, meaning, source) of its row
    for i in range(start + 1, end + 1):
        cells = (table_cells(view[i]) + ["", "", ""])[:3]
        if not is_separator(table_cells(view[i])):
            index.setdefault(cells[0].lower(), (i, cells[1], cells[2]))
    added, changed, new_rows = [], [], []
    for term in terms:
        if term[0].lower() in index:
            i, meaning, source = index[term[0].lower()]
            if not same_entry((meaning, source), term[1:]):
                lines[i] = term_row(term) + lines[i][len(lines[i].rstrip("\r\n")):]
                changed.append(term[0])
            continue
        new_rows.append(term_row(term) + ending)
        added.append(term[0])
    lines[end + 1:end + 1] = new_rows
    return "".join(lines), added, changed


def has_bullet(text: str) -> bool:
    return any(re.match(r"^\s*[-*]\s+\S", line) for line in text.splitlines())


def evidence_present(value: str) -> bool:
    value = value.strip()
    return value.lower() not in PLACEHOLDERS and not value.startswith("<")


def scenario_pattern(ref: str) -> re.Pattern:
    """REQ-DUR-001.S1 matches test_REQ_DUR_001_S1, req_dur_001_s1, 'REQ-DUR-001.S1 ...'."""
    req, scen = ref.split(".")
    _, prefix, number = req.split("-")
    return re.compile(rf"REQ[-_]{prefix}[-_]{number}[-_.]{scen}(?![0-9])", re.I)


# ---------------------------------------------------------------- requirement parsing

class Requirement:
    def __init__(self, rid, prefix, number, tag, title, lines):
        self.id, self.prefix, self.number = rid, prefix, int(number)
        self.tag, self.title = tag, title  # tag: None (added), MODIFIED or REMOVED
        self.statement, self.scenarios, self.na, self.reason = [], [], {}, None
        self.problems = []  # structural errors found while parsing
        self.raw_lines = lines
        self._parse(lines[1:])

    def _parse(self, lines):
        header_seen = False
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("|"):
                cells = table_cells(stripped)
                if not header_seen:
                    if [c.lower() for c in cells] == ["id", "category", "given", "when", "then"]:
                        header_seen = True
                    else:
                        self.problems.append(
                            "scenario table header must be | ID | Category | Given | When | Then |")
                        header_seen = True  # report once
                    continue
                if is_separator(cells):
                    continue
                if len(cells) != 5:
                    self.problems.append(f"scenario row needs 5 cells: {stripped}")
                    continue
                sid, cat, given, when, then = cells
                self.scenarios.append({"id": sid, "category": cat.lower(),
                                       "given": given, "when": when, "then": then})
                continue
            na = NA_LINE.match(line)
            if na:
                self.na[na.group(1).lower()] = na.group(2).strip()
                continue
            reason = REASON_LINE.match(line)
            if reason:
                self.reason = reason.group(1).strip()
                continue
            if stripped:
                self.statement.append(stripped)

    @property
    def text(self) -> str:
        return " ".join(self.statement)

    @property
    def unwanted(self) -> bool:
        """An EARS 'If <condition>, then … shall …' requirement: all failure behavior."""
        return self.text.lower().startswith("if ")

    def block(self, drop_tag=False) -> str:
        lines = list(self.raw_lines)
        if drop_tag:
            lines[0] = f"### {self.id} {self.title}".rstrip()
        while lines and not lines[-1].strip():
            lines.pop()
        return "\n".join(lines)


def parse_requirements(section_text: str) -> tuple:
    """Return (requirements, problems) for a '## Requirements' section."""
    reqs, problems, current = [], [], None
    for line in section_text.splitlines():
        if line.startswith("### "):
            head = REQ_HEAD.match(line)
            if not head:
                problems.append(f"heading is not a requirement (### REQ-ABC-001 Title): {line}")
                current = None
                continue
            current = [line]
            reqs.append(current)
        elif line.startswith("## "):
            current = None
        elif current is not None:
            current.append(line)
    parsed = []
    for lines in reqs:
        head = REQ_HEAD.match(lines[0])
        parsed.append(Requirement(head.group(1), head.group(2), head.group(3),
                                  head.group(4), head.group(5).strip(), lines))
    return parsed, problems


def parse_tasks(section_text: str) -> tuple:
    tasks, problems = [], []
    for line in section_text.splitlines():
        task = TASK_LINE.match(line)
        if task:
            ident = TASK_ID.match(task.group(2).strip())
            if not ident:
                problems.append(f"task has no ID (- [ ] T1 ...): {line.strip()}")
                continue
            tasks.append({"id": ident.group(1), "done": task.group(1).lower() == "x",
                          "refs": SCENARIO_REF.findall(ident.group(2)),
                          "test": "", "red": "", "green": "", "tiers": []})
            continue
        tier = TIER_LINE.match(line)
        if tier and tasks:
            tasks[-1]["tiers"].append(tier.group(1).strip())
            continue
        evidence = EVIDENCE_LINE.match(line)
        if evidence and tasks:
            tasks[-1][evidence.group(1).lower()] = evidence.group(2).strip()
    return tasks, problems


def parse_mutations(section_text: str) -> list:
    """Planned mutations: '- M1 <scenario> <file>' with find: and replace: lines."""
    mutations = []
    for line in section_text.splitlines():
        entry = MUTATION_LINE.match(line)
        if entry:
            words = entry.group(2).split()
            mutations.append({"id": entry.group(1), "scenario": words[0] if words else "",
                              "file": words[1] if len(words) > 1 else ""})
            continue
        text = MUTATION_TEXT.match(line)
        if text and mutations:
            raw = text.group(2)
            first, last = raw.find("`"), raw.rfind("`")
            mutations[-1][text.group(1).lower()] = raw[first + 1:last] if last > first else None
    return mutations


def unsafe_path(rel: str) -> bool:
    """True when a mutation's file would lie outside the project."""
    path = rel.replace("\\", "/")
    if path.startswith("/") or re.match(r"^[A-Za-z]:", path):
        return True
    return posixpath.normpath(path).split("/")[0] == ".."


def check_mutations(mutations, scenario_refs, err):
    seen = set()
    for m in mutations:
        if m["id"] in seen:
            err(f"{m['id']}: duplicate mutation ID")
        seen.add(m["id"])
        if m["scenario"] not in scenario_refs:
            err(f"{m['id']}: {m['scenario'] or 'no scenario'} is not a scenario of this change")
        if not m["file"]:
            err(f"{m['id']}: missing file (write '- {m['id']} REQ-….S1 path/to/file')")
        elif unsafe_path(m["file"]):
            err(f"{m['id']}: file {m['file']} is outside the project (use a path relative to its root)")
        for field in ("find", "replace"):
            if field not in m:
                err(f"{m['id']}: missing {field} (write '  - {field}: `text`')")
            elif m[field] is None:
                err(f"{m['id']}: the {field} text must be written between backticks")
        if m.get("find") is not None and m.get("find") == m.get("replace"):
            err(f"{m['id']} changes nothing: its replace text equals its find text")


def parse_rounds(section_text: str) -> list:
    """Spec Critic rounds: audit verdicts, findings with outcomes, and answered questions."""
    rounds, current, in_table = [], None, False
    for line in section_text.splitlines():
        head = ROUND_HEAD.match(line)
        if head:
            mode = re.search(r"Critic:\s*(same session|fresh session|subagent(?:\s*\([^)]*\))?)",
                             head.group(2), re.I)
            current = {"number": int(head.group(1)),
                       "mode": " ".join(mode.group(1).lower().split()) if mode else "",
                       "audit": {}, "findings": [], "questions": []}
            rounds.append(current)
            in_table = False
            continue
        if current is None:
            continue
        stripped = line.strip()
        if stripped.startswith("|"):
            cells = table_cells(stripped)
            if [c.lower() for c in cells[:2]] == ["req", "verdict"]:
                in_table = True
            elif in_table and cells and not is_separator(cells) and len(cells) >= 2:
                current["audit"][cells[0]] = cells[1].lower()
            continue
        in_table = False
        answer = ANSWER_LINE.match(line)
        if answer and current["questions"]:
            current["questions"][-1]["answer"] = answer.group(1).strip()
            continue
        finding = FINDING_LINE.match(line)
        if finding:
            body = finding.group(3)
            text, _, outcome = body.rpartition("→") if "→" in body else (body, "", "")
            current["findings"].append({"id": finding.group(1), "type": finding.group(2).lower(),
                                        "text": text.strip(), "outcome": outcome.strip()})
            continue
        question = QUESTION_LINE.match(line)
        if question:
            current["questions"].append({"id": question.group(1), "text": question.group(2), "answer": ""})
    return rounds


def answered(question: dict) -> bool:
    return question["answer"].strip().lower() not in UNANSWERED


def critic_required(size: str, level: str) -> bool:
    """Size decides whether the Critic runs; assurance can demand it at any size."""
    if level not in LEVELS:
        return False
    return (size == "standard" and level != "prototype") or \
        LEVELS.index(level) >= LEVELS.index("production")


def critic_gate_errors(reqs: list, rounds: list, size: str, level: str) -> list:
    if not critic_required(size, level):
        return []
    if not rounds:
        return ["a Critic round is required before this gate at this size and assurance level: "
                "run sdd clarify"]
    last = rounds[-1]
    return [f"{r.id}: not audited in the latest Critic round (round {last['number']}); "
            "run another round: sdd clarify"
            for r in reqs if r.tag != "REMOVED" and last["audit"].get(r.id) not in ("ok", "issues")]


def check_rounds(rounds: list, level: str, req_ids: set, err, warn) -> int:
    """Validate every round; return the number of unanswered questions."""
    unanswered = 0
    for rnd in rounds:
        name = f"Round {rnd['number']}"
        for rid, verdict in rnd["audit"].items():
            if verdict not in ("ok", "issues"):
                err(f"{name}: {rid} has no verdict (write ok or issues)")
            elif rid not in req_ids:
                warn(f"{name}: audits {rid}, which isn't a requirement of this change")
        answers = {q["id"]: answered(q) for q in rnd["questions"]}
        unanswered += sum(1 for ok in answers.values() if not ok)
        for f in rnd["findings"]:
            if f["type"] not in FINDING_TYPES:
                err(f"{name}: {f['id']} has unknown type '{f['type']}' (use: {', '.join(FINDING_TYPES)})")
            outcome = f["outcome"]
            link = re.match(r"^(Q\d+)\b", outcome)
            resolved = re.match(r"^(fixed|accepted|rejected)\s*:\s*(\S.*)$", outcome, re.I)
            if link:
                if not answers.get(link.group(1), False):
                    err(f"{name}: {f['id']} is open: it waits on {link.group(1)}, which has no answer yet")
            elif not resolved:
                err(f"{name}: {f['id']} is open: end it with → fixed: … / accepted: … / "
                    "rejected: <reason>, or → Q<n> for a question")
    if rounds and LEVELS.index(level) >= LEVELS.index("production") \
            and rounds[-1]["mode"] not in INDEPENDENT_RUNNERS:
        last = rounds[-1]
        if last["mode"].startswith("subagent"):
            warn(f"Round {last['number']}'s runner ({last['mode']}) is not independent: at production "
                 "and above the Critic runs as a strong subagent or in a fresh session")
        else:
            warn(f"Round {last['number']} ran in the same session; at production and above the "
                 "Critic should run in a fresh session or a strong subagent (enforced in a later version)")
    return unanswered


def latest_verdict(section_text: str):
    """(word, rest) of the last verdict line, ignoring fenced code, comments and tables."""
    found, in_fence = None, False
    for line in strip_comments(section_text).splitlines():
        stripped = line.strip()
        if stripped.startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence or stripped.startswith("|"):
            continue
        match = VERDICT_LINE.match(line)
        if match:
            found = (match.group(1), match.group(2).rstrip())
    return found


def latest_verifier(section_text: str):
    """The text after 'Verifier:' on the last line that has it, ignoring comments and fenced code."""
    found, in_fence = None, False
    for line in strip_comments(section_text).splitlines():
        if line.strip().startswith(("```", "~~~")):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.search(r"verifier\s*:\s*(.*)$", line, re.I)
        if match:
            found = match.group(1).strip()
    return found


def verdict_problem(change: str):
    """None when the Verifier's latest verdict is PASS; otherwise why it can't be verified."""
    found = latest_verdict(sections(strip_comments(change)).get("Verification", ""))
    if found is None:
        return "no verdict in the Verification section (the Verifier ends it with 'Verdict: PASS' or 'Verdict: GAPS')"
    word, rest = found
    if word.upper() == "PASS":
        return None
    if word.upper() == "GAPS":
        return f"the latest verdict is '{word}{rest}'"
    return f"verdict '{word or '(empty)'}' is neither PASS nor GAPS"


def constitution_fingerprint(text: str) -> str:
    """12 hex digits over the rules; bookkeeping keys, Approvals, comments and spacing excluded."""
    match = FRONT_MATTER.match(text)
    head, body = ([], text) if not match else (
        [l for l in match.group(1).splitlines()
         if l.split(":", 1)[0].strip() not in CONSTITUTION_BOOKKEEPING], text[match.end():])
    body = re.sub(r"^## Approvals\n.*?(?=^## |\Z)", "", strip_comments(body), flags=re.S | re.M)
    lines = [" ".join(line.split()) for line in head + body.splitlines() if line.strip()]
    return hashlib.sha256("\n".join(lines).encode()).hexdigest()[:12]


def constitution_parts(text: str) -> dict:
    """The constitution's sections with comments removed and fenced code blanked."""
    return sections(blank_fences(strip_comments(text)))


def is_declined(body: str) -> bool:
    text = " ".join(body.split()).lower()
    return (text[:-1] if text.endswith(".") else text) == "declined"


UI_SECTION_ERROR = "the constitution's UI section must be empty or 'declined'"
UI_DECLINED_LINE = "ui: declined in the constitution (screens are not built from the UI standard)"


def constitution_section_error(text: str):
    """Why approve constitution refuses its Vision, Domain or UI, or None (REQ-APR-004, REQ-UIK-007)."""
    parts = constitution_parts(text)
    if "Vision" in parts and not parts["Vision"].strip():
        return "the constitution's Vision is empty"
    domain = parts.get("Domain")
    if domain is not None and not is_declined(domain) and \
            not re.search(r"^[ \t]*[-*][ \t]+source:[ \t]*\S", domain, re.I | re.M):
        return "the constitution's Domain names no source"
    ui = parts.get("UI")
    if ui is not None and ui.strip() and not is_declined(ui):
        return UI_SECTION_ERROR
    return None


def ui_declined(text: str) -> bool:
    """True when the constitution's UI section reads "declined" (REQ-UIK-008); a missing or empty one is False."""
    return is_declined(constitution_parts(text).get("UI", ""))


CONSTITUTION_NOTES = (
    ("Vision", "the constitution has no vision: ask the operator for the vision, or record 'declined'"),
    ("Domain", "the constitution has no domain: ask the operator for the domain and its sources, "
               "or record 'declined'"))


def constitution_notes(text: str) -> list:
    """A note for each of Vision and Domain that is missing or empty (REQ-APR-004); never in analyze()."""
    parts = constitution_parts(text)
    return [note for name, note in CONSTITUTION_NOTES if not parts.get(name, "").strip()]


def approval_rows(text: str) -> list:
    rows = []
    for line in sections(strip_comments(text)).get("Approvals", "").splitlines():
        cells = table_cells(line) if line.strip().startswith("|") else []
        if cells and not is_separator(cells) and cells[0].lower() != "gate":
            rows.append(cells)
    return rows


# ---------------------------------------------------------------- project

class Project:
    def __init__(self, root: Path):
        self.root = root
        self.specs = root / "specs"
        self.constitution = self.specs / "constitution.md"
        self.changes = self.specs / "changes"
        self.archive = self.specs / "archive"
        self.capabilities = self.specs / "capabilities"
        self.active_file = self.specs / ".sdd" / "active"

    @classmethod
    def locate(cls, root_arg):
        if root_arg:
            return cls(Path(root_arg).resolve())
        here = Path.cwd().resolve()
        for candidate in [here, *here.parents]:
            if (candidate / "specs" / "constitution.md").exists():
                return cls(candidate)
        return cls(here)

    # -- state

    def require_init(self):
        if not self.constitution.exists():
            raise SddError("this repository is not initialized: run `sdd init` first")

    def constitution_state(self) -> dict:
        """Compare the constitution with its newest fingerprinted approval."""
        text = self.constitution.read_text()
        fm = read_front_matter(text)
        current = constitution_fingerprint(text)
        reference = None
        for cells in approval_rows(text):
            match = ROW_FINGERPRINT.search(cells[-1])
            if match:
                reference = (match.group(1), match.group(2))
        if reference is None and re.fullmatch(r"[0-9a-f]{12}", fm.get("fingerprint", "")):
            reference = (fm["fingerprint"], fm.get("approved_level", ""))
        changed = bool(reference) and (current != reference[0] or fm.get("fingerprint") != reference[0])
        approved_level = reference[1] if reference and reference[1] in LEVELS else None
        return {"text": text, "fm": fm, "current": current, "reference": reference,
                "changed": changed, "approved_level": approved_level}

    def ui_state(self, *, read_active_theme=False) -> dict:
        """The design against its newest design approval row (REQ-UIK-002, REQ-UIK-003)."""
        record_path, approvals = ui_record_path(self), design_approvals_path(self)
        state = {"has_ui": record_path.exists(), "rows": [], "problem": None, "record": None,
                 "fingerprint": None, "reference": None, "drift": False, "items": [], "review": {}}
        try:
            if approvals.exists():
                state["rows"] = approval_rows(approvals.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, ValueError) as exc:
            state["problem"] = f"the design approvals file can't be read (specs/design-approvals.md): {exc}"
            state["drift"] = True
            return state
        for cells in state["rows"]:
            match = DESIGN_ROW.search(cells[-1])
            if match:
                state["reference"] = match.group(1)
        if not state["has_ui"]:
            if state["rows"]:
                state["problem"] = "the UI record is missing (specs/ui.json)"
                state["drift"] = True
            return state
        try:
            record = json.loads(record_path.read_text(encoding="utf-8"))
            if not ui_record_shaped(record) or not ui_folder_inside(self, record["folder"]):
                raise ValueError("not a UI record")
        except (OSError, UnicodeDecodeError, ValueError) as exc:
            state["problem"] = f"the UI record can't be read (specs/ui.json): {exc}"
            state["drift"] = True
            return state
        state["record"], state["review"] = record, record.get("review", {})
        theme = f"{record['folder']}/design/theme.css"
        if not (self.root / theme).is_file():
            state["problem"] = f"the design profile is missing ({theme})"
        if read_active_theme and not state["problem"]:
            state["theme_bytes"] = read_theme_file(self.root / theme, theme)
        state["fingerprint"] = design_fingerprint(design_entries(self, record, state.get("theme_bytes")))
        state["drift"] = state["fingerprint"] != state["reference"]
        if state["drift"]:
            state["items"] = drift_items(self, record, state["reference"])
        state["drift"] = state["drift"] or bool(state["problem"])
        return state

    def level(self) -> str:
        """The project level: the approved one while the constitution has unapproved edits."""
        state = self.constitution_state()
        if state["changed"] and state["approved_level"]:
            return state["approved_level"]
        level = state["fm"].get("assurance", "")
        if level in LEVELS:
            return level
        if state["approved_level"]:
            return state["approved_level"]
        raise SddError(f"the constitution's assurance level '{level or '(missing)'}' is not one of: "
                       f"{', '.join(LEVELS)}")

    def active(self):
        if not self.active_file.exists():
            return None
        value = self.active_file.read_text().strip()
        return value or None

    def set_active(self, change_id):
        self.active_file.parent.mkdir(parents=True, exist_ok=True)
        self.active_file.write_text((change_id or "") + "\n")

    def main_file(self, change_id):
        """proposal.md, else spec.md (a mini change in the earlier layout), else None (REQ-CHG-003, 004)."""
        for name in ("proposal.md", "spec.md"):
            path = self.changes / change_id / name
            if path.exists():
                return path
        return None

    def change_path(self, change_id) -> Path:
        path = self.main_file(change_id)
        if path is None:
            raise SddError(f"no change '{change_id}' in specs/changes/")
        return path

    def current(self, change_arg=None) -> Path:
        change_id = change_arg or self.active()
        if not change_id:
            raise SddError("no active change: start one with `sdd quick \"<idea>\"`")
        return self.change_path(change_id)

    def in_flight(self) -> list:
        if not self.changes.exists():
            return []
        result = []
        for folder in sorted(p for p in self.changes.iterdir() if p.is_dir()):
            path = self.main_file(folder.name)
            if path is None:
                continue
            fm = read_front_matter(path.read_text())
            result.append({"id": folder.name, "status": fm.get("status", "?"),
                           "title": fm.get("title", ""), "size": fm.get("size", "mini")})
        return result

    def next_number(self) -> int:
        numbers = [0]
        for base in (self.changes, self.archive):
            if base.exists():
                for child in base.iterdir():
                    match = re.match(r"^(\d{4})-", child.name)
                    if match and child.is_dir():
                        numbers.append(int(match.group(1)))
        return max(numbers) + 1

    # -- capabilities (the living spec)

    def registry(self) -> dict:
        """prefix -> {'name', 'path', 'reqs': set of REQ ids}"""
        result = {}
        if not self.capabilities.exists():
            return result
        for path in sorted(self.capabilities.glob("*/spec.md")):
            text = path.read_text()
            fm = read_front_matter(text)
            prefix = fm.get("prefix", "")
            reqs = {m.group(1) for m in map(REQ_HEAD.match, strip_comments(text).splitlines()) if m}
            result[prefix] = {"name": fm.get("capability", path.parent.name),
                              "path": path, "reqs": reqs}
        return result


def parse_capabilities(value: str) -> dict:
    """'duration=DUR, auth=AUTH' -> {'DUR': 'duration', 'AUTH': 'auth'}"""
    result = {}
    for item in [v.strip() for v in value.split(",") if v.strip()]:
        if "=" not in item:
            raise SddError(f"capability '{item}' must be written name=PREFIX (e.g. checkout=CHK)")
        name, prefix = [p.strip() for p in item.split("=", 1)]
        if not CAP_NAME.match(name):
            raise SddError(f"capability name '{name}' must use lowercase letters, digits and hyphens")
        if not PREFIX.match(prefix):
            raise SddError(f"capability prefix '{prefix}' must be 2–6 uppercase letters/digits")
        result[prefix] = name
    return result


# ---------------------------------------------------------------- analysis

class Report:
    def __init__(self, change_id, stage, level):
        self.change_id, self.stage, self.level = change_id, stage, level
        self.errors, self.warnings, self.coverage = [], [], []
        self.open_questions = 0
        self.critic = []  # what a gate still needs from the Spec Critic
        self.counts = {}
        self.baseline = False  # REQ-BSL-003: the change's front matter holds baseline_from
        self.test_files = None  # REQ-BSL-010: the project's test files, when an open baseline's links read them
        self.reqs = []  # the change's parsed requirements
        self.design_errors = []  # errors from the design rules (REQ-ANL-002 to REQ-ANL-005)
        self.round_errors = []  # errors about the Critic rounds (the Clarifications section)
        self.uncovered_topics = []  # REQ-PRP-001: the core topics the Topics table leaves uncovered
        self.topic_errors = []  # REQ-PRP-001: the errors the propose step fixes
        self.defects = {"open": 0, "critical": 0, "undecided": 0}  # specs/defects.md (REQ-DEF-004); None: invalid

    @property
    def ok(self):
        return not self.errors

    def round_error(self, message):
        """An error about a Critic round: also kept in round_errors."""
        self.errors.append(message)
        self.round_errors.append(message)

    def design_error(self, message):
        """An error from the design rules (REQ-ANL-002 to REQ-ANL-005): also kept in design_errors."""
        self.errors.append(message)
        self.design_errors.append(message)

    def render(self, head=None, scenarios=False) -> str:
        out = [head or f"check {self.change_id} (stage: {self.stage}, assurance: {self.level})"]
        if self.errors:
            out.append(f"errors ({len(self.errors)}):")
            out += [f"  - {e}" for e in self.errors]
        if self.warnings:
            out.append(f"warnings ({len(self.warnings)}):")
            out += [f"  - {w}" for w in self.warnings]
        if self.coverage:
            out.append("coverage:")
            out += [f"  {line}" for line in self.coverage]
        if self.open_questions:
            plural = "s" if self.open_questions != 1 else ""
            out.append(f"{self.open_questions} open question{plural} ([NEEDS CLARIFICATION])")
        if scenarios:
            sc = self.counts["scenarios"]
            out.append(f"scenarios: {sc['happy']} happy, {sc['negative']} negative, {sc['boundary']} boundary")
        if defect_line(self.defects):
            out.append(defect_line(self.defects))
        out.append("result: " + ("OK" if self.ok else "FAIL"))
        return "\n".join(out)


def auto_stage(status: str, has_tasks: bool) -> str:
    if status in ("draft", "clarifying", "spec-approved", "designed"):
        return "plan" if has_tasks else "spec"  # the plan gate always asks for "plan" itself
    if status in ("implementing",):
        return "implement"
    if status in ("verifying", "verified"):
        return "verify"
    return "plan"


def spec_edited_since_approval(fm: dict, text: str, main: str) -> bool:
    """Whether the locked sections no longer match the fingerprint recorded when the spec was approved
    (a blocked change counts at the status it was blocked from; an abandoned one is never locked)."""
    status = fm.get("status", "draft")
    effective = fm.get("blocked_from", "draft") if status == "blocked" else status
    locked = fm.get("spec_hash")
    return bool(locked and effective not in UNLOCKED_STATUSES | {"abandoned"} and spec_hash(text, main) != locked)


def analyze(project: Project, path: Path, stage: str = "auto") -> Report:
    text = change_text(path)
    fm = read_front_matter(text)
    clean = strip_comments(text)
    secs = sections(clean)
    change_id = path.parent.name
    level = fm.get("assurance", project.level())
    tasks, task_problems = parse_tasks(secs.get("Tasks", ""))
    stage = auto_stage(fm.get("status", "draft"), bool(tasks)) if stage == "auto" else stage
    report = Report(change_id, stage, level)
    err, warn = report.errors.append, report.warnings.append

    if (path.parent / CHANGE_FILES[1]).exists() and (path.parent / EARLIER_SPEC).exists():
        err(BOTH_SPECS_ERROR)  # REQ-CHG-004.N1: this change only; change_text reads spec.md and never raises

    # Front matter: the fields every phase and the status machine rely on.
    for key in CHANGE_KEYS:
        if key not in fm:
            err(f"front matter is missing '{key}'")
    checks = {"type": TYPES, "size": list(SIZE_CAPS), "assurance": LEVELS, "status": STATUSES}
    for key, allowed in checks.items():
        if key in fm and fm[key] not in allowed:
            err(f"front matter {key} '{fm[key]}' is not one of: {', '.join(allowed)}")
    if level in LEVELS and LEVELS.index(level) < LEVELS.index(project.level()):
        err(f"assurance '{level}' is lower than the project level '{project.level()}' "
            "(lowering needs a recorded operator waiver)")
    if level not in LEVELS:
        level = project.level()
    status = fm.get("status", "draft")
    size = fm.get("size", "mini") if fm.get("size") in REQUIRED_APPROVALS else "mini"
    effective = fm.get("blocked_from", "draft") if status == "blocked" else status
    recorded = [ULTRA_GATES.get(gate.strip(), gate) for gate in approvals(text)]  # a marked row counts as its gate
    required = REQUIRED_APPROVALS[size]
    if size == "mini" and run_in_ultra(text):  # REQ-APR-007: the operator approves its results too
        required = required + [("verified", "results")]
    if effective in STATUS_ORDER:
        for first, gate in required:
            if STATUS_ORDER.index(effective) >= STATUS_ORDER.index(first) and gate not in recorded:
                err(f"status is '{status}' but no {gate} approval is recorded in ## Approvals "
                    f"(only `sdd.py approve {gate}` may pass that gate)")
    if project.constitution_state()["changed"]:
        err(f"{CONSTITUTION_ERROR}: review the edits, then sdd approve (constitution); "
            "the gates refuse until then")
    design = project.ui_state()
    if design["drift"]:  # REQ-UIK-004: every gate refuses through analyze()
        err(f"{design_drift_line(design)}; the gates refuse until then")
    if spec_edited_since_approval(fm, text, path.read_text()):
        err(f"{LOCK_ERROR} (Intent, Defect, Scope, Requirements, Known gaps, Topics, Terms or Stakeholder input): "
            "log it under ## Amendments and get the operator's approval (sdd amend)")
    if (effective in UNLOCKED_STATUSES and "intent" in recorded and fm.get("intent_hash")
            and intent_hash(path.read_text()) != fm["intent_hash"]):  # REQ-APR-009: until the spec gate locks
        err(INTENT_LOCK_ERROR)
    if effective in UNLOCKED_STATUSES:
        try:
            validate_resilience_departures(project, path, resilience_departures(path))
        except SddError as exc:
            err(str(exc))

    try:
        declared = parse_capabilities(fm.get("capabilities", ""))
    except SddError as exc:
        err(str(exc))
        declared = {}
    registry = project.registry()

    # Requirements: structure, IDs and the living-spec delta.
    if "Requirements" not in secs:
        err("missing '## Requirements' section")
    reqs, req_problems = parse_requirements(secs.get("Requirements", ""))
    report.reqs = reqs
    for problem in req_problems:
        err(problem)
    if not reqs:
        err("no requirements yet: add at least one '### REQ-<PREFIX>-<NNN> Title' block")

    others = {}
    for other in project.in_flight():
        if other["id"] == change_id or other["status"] in TERMINAL:
            continue
        other_text = strip_comments(change_text(project.change_path(other["id"])))
        other_reqs, _ = parse_requirements(sections(other_text).get("Requirements", ""))
        for r in other_reqs:
            if r.tag is None:
                others[r.id] = other["id"]

    seen = set()
    for req in reqs:
        if req.id in seen:
            err(f"{req.id}: duplicate requirement ID in this change")
        seen.add(req.id)
        if req.prefix not in declared and req.prefix not in registry:
            err(f"{req.id}: prefix {req.prefix} is not declared in front matter "
                f"'capabilities' (e.g. name={req.prefix})")
        existing = registry.get(req.prefix, {}).get("reqs", set())
        if req.tag is None and req.id in existing:
            cap = registry[req.prefix]["path"].relative_to(project.root)
            err(f"{req.id}: already exists in {cap}; mark it [MODIFIED] or take a new ID "
                f"(sdd.py next-req {req.prefix})")
        if req.tag is None and req.id in others:
            err(f"{req.id}: also added by in-flight change {others[req.id]}")
        if req.tag in ("MODIFIED", "REMOVED") and req.id not in existing:
            err(f"{req.id} [{req.tag}]: does not exist in the living spec (specs/capabilities/)")
        for problem in req.problems:
            err(f"{req.id}: {problem}")
        if req.tag == "REMOVED":
            if not req.reason:
                err(f"{req.id} [REMOVED]: needs a 'Reason: ...' line")
            continue
        check_requirement(req, level, err, warn, report)
        known_ids = {r.id for r in reqs if r.tag != "REMOVED"} | \
            {rid for info in registry.values() for rid in info["reqs"]}
        for cat, reason in req.na.items():
            for match in REQ_TOKEN.finditer(reason):
                ref = match.group(0)
                if ref not in known_ids:
                    err(f"{req.id}: N/A {cat} refers to {ref}, which doesn't exist")

    if fm.get("type") == "defect":
        check_defect(secs, reqs, registry, stage, err)
    main_secs = sections(blank_fences(strip_comments(path.read_text())))
    if fm.get("type") in ("feature", "hardening") and effective in UNLOCKED_STATUSES:
        check_topics(main_secs, text, report, err, warn)
    check_terms(project, main_secs, text, effective in UNLOCKED_STATUSES, err, warn)
    check_stakeholders(project, path, fm, main_secs, err)

    if is_baseline(fm) and effective in UNLOCKED_STATUSES:  # REQ-BSL-004, REQ-BSL-010: while it is open
        report.test_files = check_baseline(project, path, reqs, secs, err)

    # Known gaps: the prototype's honest substitute for failure cases.
    if level == "prototype" and not has_bullet(secs.get("Known gaps", "")):
        err("Known gaps list is required at prototype: one line per behavior not handled "
            "(write '- None' if there are none)")

    # Tasks: every scenario is planned test-first, and done means proven.
    for problem in task_problems:
        err(problem)
    for task in tasks:
        if len(task["tiers"]) > 1:
            err(f"{task['id']} has more than one tier line (write one line; escalate with →)")
        for value in task["tiers"]:
            problem = tier_problem(task["id"], value)
            if problem:
                err(problem)
    scenario_refs = refs_of(reqs)
    if STAGES.index(stage) >= STAGES.index("plan"):
        check_plan(clean, tasks, scenario_refs, err, warn)
        check_component_command(design_text(path), err, warn)
        view = design_view(path)
        if view is not None:  # a standard change
            check_contracts(view, report.design_error, warn)
    for task in tasks:
        if task["done"]:
            check_evidence(task, err, warn)
    if stage == "verify":
        for task in tasks:
            if not task["done"]:
                err(f"{task['id']}: not done")
        runner = latest_verifier(secs.get("Verification", ""))
        if LEVELS.index(level) >= LEVELS.index("production") and not " ".join((runner or "").lower().split()).startswith(INDEPENDENT_RUNNERS):
            warn(f"the Verifier should run in a fresh session or a strong subagent "
                 f"(latest Verifier line: {runner or 'none'})")
        found = tested(scenario_refs, test_files(project))
        for ref in scenario_refs:
            if ref not in found:
                err(f"{ref}: no test names this scenario (e.g. test_{ref.replace('-', '_').replace('.', '_')})")

    # Size and open questions.
    lines = counted_lines(text)
    cap = SIZE_CAPS.get(fm.get("size", "mini"), 200)
    if lines > cap and not is_baseline(fm):  # REQ-BSL-003: a baseline has no size cap
        warn(f"size cap: {lines} lines > {cap} for {fm.get('size', 'mini')}; "
             "trim, or split into smaller changes")
    check_mutations(parse_mutations(secs.get("Mutations", "")), set(scenario_refs), err)
    rounds = parse_rounds(secs.get("Clarifications", ""))
    unanswered = check_rounds(rounds, level, {r.id for r in reqs}, report.round_error, warn)
    report.open_questions = clean.count("[NEEDS CLARIFICATION") + unanswered
    report.critic = critic_gate_errors(reqs, rounds, fm.get("size", "mini"), level)

    happy = sum(1 for r in reqs for s in r.scenarios if s["category"] == "happy")
    boundary = sum(1 for r in reqs for s in r.scenarios if s["category"] == "boundary")
    total = sum(len(r.scenarios) for r in reqs)
    report.counts = {
        "requirements": len(reqs),
        "scenarios": {"happy": happy, "negative": total - happy - boundary, "boundary": boundary},
        "tasks": {"done": sum(1 for t in tasks if t["done"]), "total": len(tasks)},
        "known_gaps": sum(1 for l in secs.get("Known gaps", "").splitlines()
                          if re.match(r"^\s*[-*]\s+\S", l) and l.strip() not in ("- None", "* None")),
        "lines": lines,
        "cap": cap,
    }
    report.baseline = is_baseline(fm)
    if tasks:
        report.counts["tiers"] = tier_counts(tasks)
    return report


def refs_of(reqs: list) -> list:
    """The scenario references of the requirements, [REMOVED] blocks having none."""
    return [f"{r.id}.{s['id']}" for r in reqs if r.tag != "REMOVED" for s in r.scenarios]


def test_files(project: Project) -> dict:
    """The project's test files outside specs/, keyed by relative path: where the verify stage looks."""
    return {rel: c for rel, c in project_text_files(project).items() if is_test_path(rel)}


def tested(refs, files: dict) -> set:
    """The scenarios a test file names, as the verify stage finds a scenario's test (REQ-BSL-011)."""
    return {ref for ref in refs if any(scenario_pattern(ref).search(content) for content in files.values())}


def read_links(folder: Path, refs, files) -> tuple:
    """({scenario: (path, name)} of the valid rows, [problems]) of folder/test-links.md (REQ-BSL-010).
    The Test cell is <path>::<name>, split at the first '::'; a name holding '::' (a pytest ID such as
    Class::method) is found when each of its parts is in the file. No file: no link, no problem."""
    path = folder / LINKS
    if not path.exists():
        return {}, []
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return {}, [f"cannot read {LINKS}"]
    rows = [table_cells(line) for line in strip_comments(text).splitlines() if line.strip().startswith("|")]
    if not rows or rows[0] != ["Scenario", "Test"]:
        return {}, [f"{LINKS}: the table needs the header | Scenario | Test |"]
    refs, links, problems, seen, number = set(refs), {}, [], set(), 0
    for cells in rows[1:]:
        if is_separator(cells):
            continue
        number += 1
        problem = None
        if len(cells) != 2:
            problem = "the row needs two cells, | Scenario | Test |"
        else:
            ref, test = cells
            rel, sep, name = test.partition("::")
            if not sep or not name.strip():
                problem = "the Test cell needs <path>::<name>"
            elif ref not in refs:
                problem = f"{ref} is not a scenario of this baseline"
            elif ref in seen:
                problem = f"{ref} is linked twice"
            elif rel not in files:
                problem = f"{rel} is not a test file of the project"
            elif not all(part in files[rel] for part in name.split("::")):
                problem = f"{name} is not in {rel}"
            if sep and name.strip() and ref in refs:
                seen.add(ref)
        if problem:
            problems.append(f"{LINKS} row {number}: {problem}")
        else:
            links[ref] = (rel, name)
    return links, problems


def baseline_count(refs, tested_set: set, links: dict) -> tuple:
    """(n, m, k) of REQ-BSL-011: the scenarios with a test or a valid link, all of them, linked and untested."""
    linked = set(links) & set(refs)
    return len((tested_set & set(refs)) | linked), len(refs), len(linked - tested_set)


def check_baseline(project: Project, path: Path, reqs: list, secs: dict, err):
    """An open baseline's own checks (REQ-BSL-004, REQ-BSL-010): its findings report, its Known gaps bullet
    and its test-links.md. Returns the project's test files when the links needed them, else None."""
    findings = path.parent / FINDINGS
    lines = None
    if not findings.exists():
        err(FINDINGS_ERROR)
    else:
        try:
            lines = strip_comments(findings.read_text(encoding="utf-8")).splitlines()
        except (OSError, UnicodeDecodeError):
            err(f"cannot read {FINDINGS}")
    if lines is not None:
        heading = next((i for i, line in enumerate(lines) if line.strip() == "# Findings"), None)
        if heading is not None:
            del lines[heading]
        if not any(line.strip() for line in lines):
            err(FINDINGS_ERROR)
    if not has_bullet(secs.get("Known gaps", "")):
        err('a baseline lists its gaps: add them under ## Known gaps, or "- None"')
    files = test_files(project) if (path.parent / LINKS).exists() else None
    for problem in read_links(path.parent, refs_of(reqs), files)[1]:
        err(problem)
    return files


def check_defect(secs, reqs, registry, stage, err):
    """A defect names what it breaks and carries a regression scenario into the living spec."""
    if "Defect" not in secs:
        err("a defect change needs a '## Defect' section (sdd.py new --type defect creates it)")
        return
    fields = {}
    for line in secs["Defect"].splitlines():
        match = DEFECT_FIELD.match(line)
        if match:
            fields[match.group(1).strip().lower()] = match.group(2).strip()
    for name in DEFECT_FIELDS:
        if not fields.get(name.lower()):
            err(f"Defect: '{name}' is empty")
    if stage == "verify" and not fields.get("root cause"):
        err("Defect: 'Root cause' must be filled before verification passes")
    regressions = [(r, s) for r in reqs if r.tag != "REMOVED" for s in r.scenarios
                   if s["id"].startswith("R")]
    if not regressions:
        err("a defect needs a regression scenario (ID R1, R2…) that reproduces the bug")
    violates = fields.get("violates", "")
    if not violates:
        return
    if violates.lower().startswith("spec gap"):
        return
    match = re.match(r"(REQ-[A-Z][A-Z0-9]{1,5}-\d{3,})\b", violates)
    if not match:
        err("Defect: 'Violates' must be a requirement ID (REQ-ABC-001) or 'spec gap'")
        return
    rid = match.group(1)
    living = {i for info in registry.values() for i in info["reqs"]}
    if rid not in living:
        err(f"Defect: violates {rid}, which isn't in the living spec; "
            "if no requirement covers this behavior, write 'spec gap'")
        return
    restated = [r for r in reqs if r.id == rid and r.tag == "MODIFIED"]
    if not restated:
        err(f"Defect: {rid} must be restated here as '### {rid} [MODIFIED] …' "
            "with the regression scenario")
    elif not any(r.id == rid for r, _ in regressions):
        err(f"Defect: the regression scenario must be in {rid}")


def check_requirement(req, level, err, warn, report):
    if not req.text:
        err(f"{req.id}: has no requirement statement")
    elif "shall" not in req.text.lower():
        warn(f"{req.id}: statement has no 'shall' (EARS: When <trigger>, the <system> shall <response>)")
    if not req.scenarios:
        err(f"{req.id}: has no scenarios (| ID | Category | Given | When | Then |)")
    ids = set()
    for s in req.scenarios:
        ref = f"{req.id}.{s['id']}"
        if not re.fullmatch(r"[A-Z]\d+", s["id"]):
            err(f"{ref}: scenario ID must be a letter and a number (S1, N1, B1)")
        if s["id"] in ids:
            err(f"{ref}: duplicate scenario ID")
        ids.add(s["id"])
        if s["category"] not in CATEGORIES:
            err(f"{ref}: unknown category '{s['category']}' (use: {', '.join(CATEGORIES)})")
        for part in ("given", "when", "then"):
            if not s[part]:
                err(f"{ref}: empty {part.capitalize()}")
        negative = s["category"] not in ("happy",)
        if negative and level != "prototype" and s["then"] and \
                not re.search(r"·|;|\band\b|\bno\b|\bnothing\b|\bunchanged\b", s["then"], re.I):
            warn(f"{ref}: Then checks one thing; a failure test should also check "
                 "that nothing else happened (no side effects)")
    present = {s["category"] for s in req.scenarios}
    if req.unwanted:
        # The requirement is itself failure coverage for another rule: no happy path, no walk.
        if req.scenarios and present <= {"happy"}:
            err(f"{req.id}: an If…then requirement describes failure behavior; "
                "it needs at least one non-happy scenario")
        hits = " · ".join(f"{c} {','.join(s['id'] for s in req.scenarios if s['category'] == c)}"
                          for c in CATEGORIES if c in present)
        report.coverage.append(f"{req.id}  (If…then) {hits}")
        return
    if req.scenarios and "happy" not in present:
        err(f"{req.id}: needs at least one happy-path scenario")
    for cat, reason in req.na.items():
        if cat not in CATEGORIES:
            err(f"{req.id}: N/A for unknown category '{cat}' (use: {', '.join(CATEGORIES)})")
        elif cat in present:
            warn(f"{req.id}: N/A {cat} but the requirement also has {cat} scenarios")
    for cat in REQUIRED[level]:
        if cat == "happy" or cat in present:
            continue
        if cat in req.na:
            if len(req.na[cat].split()) < 3:
                err(f"{req.id}: N/A {cat} needs a real reason (at least 3 words)")
            continue
        err(f"{req.id}: missing {cat} coverage ({CATEGORIES[cat]}): add a scenario or "
            f"'- N/A {cat}: <reason>'")
    cells = []
    for cat in CATEGORIES:
        hits = [s["id"] for s in req.scenarios if s["category"] == cat]
        if hits:
            cells.append(f"{cat} {','.join(hits)}")
        elif cat in req.na:
            cells.append(f"{cat} N/A")
        elif cat in REQUIRED[level]:
            cells.append(f"{cat} MISSING")
    report.coverage.append(f"{req.id}  " + " · ".join(cells))


def task_tier(task) -> str:
    """The tier a task runs on: the last step of its tier line, or 'untiered'."""
    if not task["tiers"]:
        return "untiered"
    return task["tiers"][0].split("→")[-1].strip()


def tier_problem(tid: str, value: str):
    """Why a tier line is invalid, or None: one tier, or a chain of one-tier steps."""
    if "->" in value:
        return f"{tid}: tier '{value}': an escalation is written with \"→\""
    parts = [part.strip() for part in value.split("→")]
    for part in parts:
        if part not in TIERS:
            return f"{tid}: tier '{value}' is not one of: {', '.join(TIERS)}"
    for low, high in zip(parts, parts[1:]):
        if TIERS.index(high) != TIERS.index(low) + 1:
            return f"{tid}: tier '{value}': each step must go up exactly one tier"
    return None


def tier_counts(tasks) -> dict:
    counts = {}
    for task in tasks:
        tier = task_tier(task)
        counts[tier] = counts.get(tier, 0) + 1
    return {t: counts[t] for t in [*TIERS, "untiered"] if counts.get(t)}


def check_evidence(task, err, warn):
    """A ticked task proves a real red → green, or declares pre-existing behavior."""
    tid, red = task["id"], task["red"].strip()
    for kind in ("red", "green"):
        if not evidence_present(task[kind]):
            err(f"{tid}: ticked without {kind} evidence "
                f"(record the {'failing' if kind == 'red' else 'passing'} run)")
    if not evidence_present(red):
        return
    if red.lower().startswith("pre-existing"):
        reason = re.sub(r"^pre-existing\s*[—–:-]*\s*", "", red, flags=re.I)
        if len(reason.split()) < 3:
            err(f"{tid}: 'pre-existing' needs a reason (at least 3 words)")
        else:
            warn(f"{tid}: pre-existing behavior, no red run: {reason}")
        return
    if not FAILURE_WORDS.search(red):
        err(f"{tid}: red evidence does not show a failure ('{red}'); record the failing run, "
            "or 'pre-existing — <reason>' if the behavior already existed")
    elif SETUP_ERRORS.search(red):
        warn(f"{tid}: red looks like a setup error, not a failing assertion ('{red}')")


def check_component_command(design: str, err, warn) -> None:
    """The design's `- Test component:` line: one per design, with {prefix} and closed quotes."""
    lines = re.findall(r"^\s*[-*]\s*Test component\s*:[ \t]*(.*)$", design, re.M)
    if len(lines) > 1:
        err('the design has more than one "Test component:" line: keep one')
        return
    command = lines[0].strip().strip("`").strip() if lines else ""
    if not command:
        warn('the design has no "Test component:" line (or it is empty): '
             "the component checkpoints will be skipped")
        return
    if "{prefix}" not in command:
        err('the "Test component:" command has no {prefix}: write where the capability\'s requirement '
            'prefix goes, e.g. "- Test component: `python3 -m unittest -k REQ_{prefix}_`"')
    try:
        shlex.split(command)
    except ValueError:
        err(f'the "Test component:" command has a quote that is not closed: {command}')


def check_plan(clean, tasks, scenario_refs, err, warn):
    if not test_command(clean):
        warn("no 'Test command:' line in the design; the Implementer and Verifier need it")
    if not tasks:
        err("no tasks yet: add one '- [ ] T1 REQ-...S1 ...' task per scenario")
    ids = set()
    referenced = set()
    known = set(scenario_refs)
    for task in tasks:
        if task["id"] in ids:
            err(f"{task['id']}: duplicate task ID")
        ids.add(task["id"])
        if not task["tiers"]:
            warn(f"{task['id']}: no tier (add '  - tier: light|mid|strong')")
        if not task["refs"]:
            err(f"{task['id']}: references no scenario (e.g. REQ-ABC-001.S1)")
        for ref in task["refs"]:
            if ref not in known:
                err(f"{task['id']}: references unknown scenario {ref}")
            referenced.add(ref)
    if tasks:
        for ref in scenario_refs:
            if ref not in referenced:
                err(f"{ref}: no task plans this scenario")


def project_text_files(project: Project) -> dict:
    """All text files outside specs/ (where tests live), keyed by relative path."""
    paths = None
    try:
        out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"],
                             cwd=project.root, capture_output=True, text=True, check=True)
        paths = [project.root / p for p in out.stdout.splitlines() if p]
    except (OSError, subprocess.CalledProcessError):
        paths = []
        for dirpath, dirnames, filenames in os.walk(project.root):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            paths += [Path(dirpath) / f for f in filenames]
    files = {}
    for path in paths:
        rel = path.relative_to(project.root)
        if rel.parts and rel.parts[0] == "specs":
            continue
        try:
            if path.stat().st_size > 2_000_000:
                continue
            files[str(rel)] = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
    return files


def next_step(project: Project, fm: dict, report: Report) -> str:
    status = fm.get("status", "draft")
    counts = report.counts
    if project.constitution_state()["changed"]:
        return f"{CONSTITUTION_ERROR}: review it, then sdd approve"
    if fm.get("size") == "standard":
        step = next_step_standard(status, counts, report)
        if step:
            return step
    if status == "draft":
        if counts["requirements"] == 0:
            return "sdd specify"
        if counts["tasks"]["total"] == 0:
            return "sdd tasks"
        if not report.ok:
            return "fix the check errors (sdd.py check), then ask for approval"
        if report.open_questions:
            return "answer the open questions, then ask for approval"
        if report.critic:
            return "run a Critic round (required at this assurance level): sdd clarify"
        return "awaiting operator approval: sdd approve"
    if any(LOCK_ERROR in e for e in report.errors):
        return "a spec amendment is pending: show the operator the change, then sdd approve"
    if status == "planned":
        return "sdd implement"
    if status == "implementing":
        done, total = counts["tasks"]["done"], counts["tasks"]["total"]
        return "sdd implement next" if done < total else "sdd verify"
    if status == "verifying":
        if fm.get("size") == "standard":
            return "sdd verify, then the operator approves the results (sdd approve)"
        return "sdd verify"
    if status == "verified":
        return "sdd archive"
    if status == "blocked":
        return "resolve the blocker, then sdd status"
    return "sdd quick \"<idea>\""


def next_step_standard(status, counts, report):
    """Steps before the plan gate; later statuses share the mini path."""
    if status in ("draft", "clarifying"):
        if counts["requirements"] == 0:
            return "sdd specify"
        if not report.ok:
            return "fix the check errors (sdd.py check), then ask for spec approval"
        if report.open_questions:
            return "answer the open questions, then ask for spec approval"
        if report.critic:
            return "run a Critic round: sdd clarify"
        return "awaiting operator approval of the spec: sdd approve"
    if any(LOCK_ERROR in e for e in report.errors):
        return "a spec amendment is pending: show the operator the change, then sdd approve"
    if status == "spec-approved":
        return "sdd design"
    if status == "designed":
        if counts["tasks"]["total"] == 0:
            return "sdd tasks"
        if not report.ok:
            return "fix the check errors (sdd.py check), then ask for plan approval"
        return "sdd analyze, then ask for plan approval"
    return None


# ---------------------------------------------------------------- commands

def render(template: str, **values) -> str:
    text = (TEMPLATES / template).read_text()
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def append_approval(path: Path, gate: str, evidence: str):
    path.write_text(with_approval(path.read_text(), gate, evidence))


def with_approval(text: str, gate: str, evidence: str) -> str:
    """The main file's text with one more row in ## Approvals (the section is created when missing)."""
    row = f"| {gate} | {today()} | {evidence.replace('|', chr(92) + '|').replace(chr(10), ' ')} |"
    lines = text.rstrip("\n").splitlines()
    try:
        start = next(i for i, l in enumerate(lines) if l.strip() == "## Approvals")
    except StopIteration:
        lines += ["", "## Approvals", "| Gate | Date | Evidence |", "| --- | --- | --- |"]
        start = len(lines) - 3
    end = start + 1
    while end < len(lines) and not lines[end].startswith("## "):
        end += 1
    insert_at = end
    while insert_at > start + 1 and not lines[insert_at - 1].strip():
        insert_at -= 1
    lines.insert(insert_at, row)
    return "\n".join(lines) + "\n"


def cmd_init(project: Project, args) -> int:
    if project.constitution.exists() and not args.force:
        raise SddError("already initialized (specs/constitution.md exists); "
                       f"use --force to refresh the folders, AGENTS.md/CLAUDE.md and a missing {LEXICON} only")
    lexicon = project.root / LEXICON
    if lexicon.exists() and not lexicon.is_file():  # checked before anything is written
        raise SddError(f"{LEXICON} is not a file")
    for folder in (project.capabilities, project.changes, project.archive):
        folder.mkdir(parents=True, exist_ok=True)
        (folder / ".gitkeep").touch()
    if not project.active_file.exists():
        project.set_active(None)
    created = not project.constitution.exists()
    if created:
        project.constitution.write_text(render(
            "constitution.md", assurance=args.assurance, assurance_meaning=LEVEL_MEANING[args.assurance]))
    lexicon_created = not lexicon.exists()
    if lexicon_created:  # an existing lexicon is never touched
        lexicon.write_text(LEXICON_SKELETON)

    # AGENTS.md carries the SDD rules for Codex; CLAUDE.md imports it for Claude Code.
    block = (TEMPLATES / "agents-section.md").read_text().strip()
    agents = project.root / "AGENTS.md"
    current = agents.read_text() if agents.exists() else ""
    marked = re.compile(r"<!-- sdd:begin -->.*?<!-- sdd:end -->", re.S)
    if marked.search(current):
        current = marked.sub(lambda _: block, current, count=1)
    else:
        current = (current.rstrip() + "\n\n" if current.strip() else "") + block + "\n"
    agents.write_text(current)
    claude = project.root / "CLAUDE.md"
    claude_text = claude.read_text() if claude.exists() else ""
    if not any(line.strip() == "@AGENTS.md" for line in claude_text.splitlines()):
        claude.write_text((claude_text.rstrip() + "\n\n" if claude_text.strip() else "") + "@AGENTS.md\n")

    level = read_front_matter(project.constitution.read_text()).get("assurance")
    print(f"initialized specs/ (assurance: {level})")
    if created:
        print("created specs/constitution.md (approval pending: sdd approve)")
    if lexicon_created:
        print(f"created {LEXICON}")
    print("updated AGENTS.md (SDD section) and CLAUDE.md (@AGENTS.md)")
    return 0


def add_proposal_label(lines: list) -> list:
    """REQ-CHG-002: a mini proposal's label line, after the first '# ' title line between the front matter
    and the first section, else right after the front matter's closing line; it takes that line's ending."""
    close = next(i for i in range(1, len(lines)) if lines[i].rstrip("\r\n") == "---")
    at = close
    for i in range(close + 1, len(lines)):
        bare = lines[i].rstrip("\r\n")
        if bare.startswith("## "):
            break
        if bare.startswith("# "):
            at = i
            break
    ending = lines[at][len(lines[at].rstrip("\r\n")):]
    if not ending:  # the last line, with no ending: the label starts a line of its own
        return lines[:at + 1] + ["\n" + MINI_PROPOSAL_LABEL]
    return lines[:at + 1] + [MINI_PROPOSAL_LABEL + ending] + lines[at + 1:]


def change_templates(size: str, values: dict) -> dict:
    """The rendered files of a new change, by name, in CHANGE_FILES order (REQ-CHG-001, REQ-CHG-002)."""
    files = {}
    for name in CHANGE_FILES:
        source = "design-mini.md" if size == "mini" and name == "design.md" else name
        text = render(f"change/{source}", **values)
        if size == "mini" and name == "proposal.md":
            text = "".join(add_proposal_label(text.splitlines(keepends=True)))
        files[name] = text
    return files


def cmd_new(project: Project, args) -> int:
    project.require_init()
    if not SLUG.match(args.slug):
        raise SddError(f"invalid slug '{args.slug}': use lowercase letters, digits and hyphens")
    if args.size not in SIZES_AVAILABLE:
        raise SddError(f"size '{args.size}' is not available yet (available: {', '.join(SIZES_AVAILABLE)})")
    base = project.level()
    level = args.assurance or base
    if LEVELS.index(level) < LEVELS.index(base):
        raise SddError(f"assurance '{level}' is lower than the project level '{base}': "
                       "lowering needs a recorded operator waiver (not available yet)")
    declared = parse_capabilities(", ".join(args.capability or []))
    check_declared(project, declared)
    change_id = f"{project.next_number():04d}-{args.slug}"
    folder = project.changes / change_id
    folder.mkdir(parents=True)
    caps = ", ".join(f"{name}={prefix}" for prefix, name in declared.items())
    defect = (TEMPLATES / "defect-section.md").read_text() if args.type == "defect" else ""
    values = dict(id=change_id, title=args.title, type=args.type, size=args.size, assurance=level,
                  capabilities=caps, date=today(), defect=defect)
    for name, text in change_templates(args.size, values).items():  # REQ-CHG-001, REQ-CHG-002
        (folder / name).write_text(text)
    created = f"specs/changes/{change_id}/ ({', '.join(CHANGE_FILES + [EXECUTION_LOG])})"
    (folder / EXECUTION_LOG).write_text(EXECUTION_LOG_TEXT)  # REQ-ORC-013
    previous = project.active()
    project.set_active(change_id)
    print(f"created {created} (size: {args.size}, assurance: {level})")
    print(f"active change: {change_id}")
    if previous and project.main_file(previous):
        status = read_front_matter(project.main_file(previous).read_text()).get("status")
        if status not in TERMINAL:
            print(f"note: {previous} is still '{status}'; switch back with `sdd.py use {previous}`")
    return 0


def check_declared(project: Project, declared: dict) -> None:
    """`new`'s registry refusals, shared with `baseline`: a prefix or a capability used otherwise."""
    registry = project.registry()
    for prefix, name in declared.items():
        if prefix in registry and registry[prefix]["name"] != name:
            raise SddError(f"prefix {prefix} is already used by capability '{registry[prefix]['name']}'")
        for other_prefix, info in registry.items():
            if info["name"] == name and other_prefix != prefix:
                raise SddError(f"capability '{name}' already uses prefix {other_prefix}")


def is_baseline(fm: dict) -> bool:
    """A baseline's front matter holds `baseline_from`, whatever its value (REQ-BSL-003)."""
    return "baseline_from" in fm


def archived_changes(project: Project) -> list:
    """The `NNNN-` folders of specs/archive/, by number then name."""
    if not project.archive.exists():
        return []
    return sorted((p.name for p in project.archive.iterdir() if p.is_dir() and re.match(r"^\d{4}-", p.name)),
                  key=lambda name: (int(name[:4]), name))


def open_adders(project: Project, skip: str = None) -> list:
    """(id, status) of each change in specs/changes/, in sorted order, neither archived nor abandoned, whose
    Requirements hold an untagged requirement (REQ-BSL-001): the test analyze uses for in-flight additions."""
    result = []
    for other in project.in_flight():
        if other["id"] == skip or other["status"] in TERMINAL:
            continue
        text = strip_comments(change_text(project.change_path(other["id"])))
        reqs, _ = parse_requirements(sections(text).get("Requirements", ""))
        if any(r.tag is None for r in reqs):
            result.append((other["id"], other["status"]))
    return result


def catch_up(project: Project, last: str) -> tuple:
    """(the full hash of the most recent commit that added a file under specs/archive/<last>/, the sorted
    files outside specs/ added, changed or deleted since, untracked included, ignored left out), run from
    the project root (REQ-BSL-002). Any git failure, a shallow clone or output that is not UTF-8 gives
    (None, [])."""
    def run(*args) -> str:
        done = subprocess.run(["git", *args], cwd=project.root, capture_output=True)
        if done.returncode != 0:
            raise ValueError(f"git {args[0]} failed")
        return done.stdout.decode("utf-8")  # strict: a UnicodeDecodeError is a ValueError

    try:
        if run("rev-parse", "--is-shallow-repository").strip() == "true":
            return None, []
        commit = run("log", "-1", "--format=%H", "--diff-filter=A", "--", f"specs/archive/{last}/").strip()
        if not commit:
            return None, []
        changed = run("diff", "--name-only", "--no-renames", "--relative", "-z", commit, "--").split("\0")
        untracked = run("ls-files", "--others", "--exclude-standard", "-z").split("\0")
    except (OSError, ValueError):
        return None, []
    paths = {p for p in changed + untracked if p and p.split("/", 1)[0] != "specs"}
    return commit, sorted(paths)


def cmd_baseline(project: Project, args) -> int:
    """REQ-BSL-001, REQ-BSL-002: create an initial or a catch-up baseline and make it active."""
    project.require_init()
    if not SLUG.match(args.slug):
        raise SddError(f"invalid slug '{args.slug}': use lowercase letters, digits and hyphens")
    declared = parse_capabilities(", ".join(args.capability or []))
    check_declared(project, declared)
    for other in project.in_flight():  # one open baseline at a time (REQ-BSL-001.N4, REQ-BSL-002.N1)
        if other["status"] not in TERMINAL and is_baseline(read_front_matter(
                project.main_file(other["id"]).read_text())):
            raise SddError(f"baseline {other['id']} is still open ({other['status']}): approve or abandon it first")
    level = project.level()
    archived = archived_changes(project)
    last = archived[-1] if archived else None
    taken = any(p.is_dir() and p.name.startswith("0000-")
                for base in (project.changes, project.archive) if base.exists() for p in base.iterdir())
    number = project.next_number() if last or taken else 0
    change_id = f"{number:04d}-{args.slug}"
    folder = project.changes / change_id
    commit, paths = catch_up(project, last) if last else (None, [])
    caps = ", ".join(f"{name}={prefix}" for prefix, name in declared.items())
    values = dict(id=change_id, title=args.title, type="feature", size="standard", assurance=level,
                  capabilities=caps, date=today(), defect="")
    files = change_templates("standard", values)
    files["proposal.md"] = set_front_matter(files["proposal.md"], "baseline_from", last or "none")
    if last:
        files["proposal.md"] = set_front_matter(files["proposal.md"], "baseline_commit", commit or "none")
    files[EXECUTION_LOG] = EXECUTION_LOG_TEXT
    files[FINDINGS] = (TEMPLATES / "change" / FINDINGS).read_text()
    adders = open_adders(project, change_id)
    folder.mkdir(parents=True)
    for name, text in files.items():
        (folder / name).write_text(text)
    project.set_active(change_id)
    kind = "catch-up baseline" if last else "initial baseline"
    print(f"created specs/changes/{change_id}/ ({', '.join(files)}) "
          f"({kind}, size: standard, assurance: {level})")
    if last and commit:
        print(f"catch-up baseline: covers what changed since {last} (commit {commit[:12]})")
        print(f"changed since {last}: {len(paths)} file(s)")
        for rel in paths:
            print(f"  {rel}")
    elif last:
        print(f"no git history for {last}: the agent compares the whole code with the living spec")
    for other, status in adders:
        print(f"note: {other} is still '{status}' and adds requirements; "
              "abandon it (sdd.py advance abandoned) if the baseline records them")
    return 0


def split_sections(text: str):
    """REQ-CHG-005: (preamble, [(name, text)], unclosed) of a raw text, every line kept with its ending.
    A section starts at a '## ' line outside HTML comments and fenced code, named line[3:].strip() as
    sections() names it; unclosed is true when a comment or a fence is still open at the end."""
    preamble, found, current = [], [], None
    comment, fence = False, None
    for line in text.splitlines(keepends=True):
        bare = line.rstrip("\r\n")
        if not comment and fence is None and bare.startswith("## "):
            current = (bare[3:].strip(), [line])
            found.append(current)
        else:
            (current[1] if current else preamble).append(line)
        if not comment and FENCE.match(bare):
            marker = FENCE.match(bare).group(1)[0]
            if fence is None:
                fence = marker
            elif marker == fence:
                fence = None
        elif fence is None:
            pos = 0
            while True:
                mark = "-->" if comment else "<!--"
                at = bare.find(mark, pos)
                if at < 0:
                    break
                comment, pos = not comment, at + len(mark)
    return "".join(preamble), [(name, "".join(lines)) for name, lines in found], comment or fence is not None


def has_raw_front_matter(text: str) -> bool:
    """A first line '---' and a later one, each with its line ending removed (so CRLF counts, a BOM doesn't)."""
    lines = [line.rstrip("\r\n") for line in text.splitlines(keepends=True)]
    return bool(lines) and lines[0] == "---" and "---" in lines[1:]


def plan_migration(project: Project) -> list:
    """REQ-CHG-005: every earlier-layout change of specs/changes/ in ID order, as (id, folder, kind, files),
    files mapping each name to write to its bytes (kind "standard": spec-delta.md is renamed last). Every read,
    decode, template and refusal happens here, before any write."""
    plans = []
    folders = sorted(p for p in project.changes.iterdir() if p.is_dir()) if project.changes.exists() else []
    templates = {size: change_templates(size, {}) for size in SIZES_AVAILABLE}
    for folder in folders:
        cid = folder.name
        spec, earlier = (folder / CHANGE_FILES[1]).exists(), (folder / EARLIER_SPEC).exists()
        proposal = (folder / CHANGE_FILES[0]).exists()
        if spec and earlier:
            raise SddError(f"{cid} has both spec.md and spec-delta.md: keep one, then run migrate again")
        if proposal and earlier:
            missing = [name for name in CHANGE_FILES[2:] if not (folder / name).exists()]
            files = {name: templates["standard"][name].encode() for name in missing}
            if not (folder / EXECUTION_LOG).exists():
                files[EXECUTION_LOG] = EXECUTION_LOG_TEXT.encode()
            plans.append((cid, folder, "standard", files))
        elif spec and not proposal:
            text = (folder / CHANGE_FILES[1]).read_bytes().decode("utf-8")
            if not has_raw_front_matter(text):
                raise SddError(f"{cid}: spec.md has no front matter, so it can't be moved")
            for name in CHANGE_FILES[2:]:
                if (folder / name).exists():
                    raise SddError(f"{cid}: {name} already exists, so it can't be moved")
            preamble, found, unclosed = split_sections(text)
            if unclosed:
                raise SddError(f"{cid}: spec.md has an unclosed comment or code fence, so it can't be moved: "
                               "close it, then run migrate again")
            routed = {name: "" for name in CHANGE_FILES}
            routed["proposal.md"] = preamble
            for name, body in found:
                routed[MIGRATE_ROUTES.get(name, "proposal.md")] += body
            routed["proposal.md"] = "".join(add_proposal_label(routed["proposal.md"].splitlines(keepends=True)))
            if routed["design.md"]:
                first = routed["design.md"].splitlines(keepends=True)[0]
                routed["design.md"] = MINI_DESIGN_LABEL + (first[len(first.rstrip("\r\n")):] or "\n") + routed["design.md"]
            files = {name: (routed[name] or templates["mini"][name]).encode("utf-8")
                     for name in CHANGE_FILES if name != CHANGE_FILES[1]}
            if not (folder / EXECUTION_LOG).exists():
                files[EXECUTION_LOG] = EXECUTION_LOG_TEXT.encode()
            files[CHANGE_FILES[1]] = (routed["spec.md"] or templates["mini"]["spec.md"]).encode("utf-8")
            plans.append((cid, folder, "mini", files))
    return plans


def migrate_change(cid: str, folder: Path, kind: str, files: dict):
    """Write one planned change whole, or put it back as it was: the new files first, then spec.md last
    (mini: a temp file in the folder and os.replace; standard: spec-delta.md renamed)."""
    created, tmp, current = [], None, None
    try:
        for name, data in files.items():
            if name == CHANGE_FILES[1]:
                continue
            current = folder / name
            with open(current, "xb") as handle:
                created.append(current)
                handle.write(data)
        current = folder / CHANGE_FILES[1]
        if kind == "standard":
            os.rename(folder / EARLIER_SPEC, current)
        else:
            fd, tmp = tempfile.mkstemp(prefix=".spec.md.", dir=folder)
            with os.fdopen(fd, "wb") as handle:
                handle.write(files[CHANGE_FILES[1]])
            os.replace(tmp, current)
            tmp = None
    except OSError:
        for path in created + ([Path(tmp)] if tmp else []):
            try:
                path.unlink()
            except OSError:
                pass
        raise SddError(f"cannot write specs/changes/{cid}/{current.name}: {cid} is left as it was")


def cmd_migrate(project: Project, args) -> int:
    """REQ-CHG-005: move every earlier-layout change in specs/changes/ to the uniform files."""
    project.require_init()
    plans = plan_migration(project)
    if not plans:
        print("nothing to move: every change in specs/changes/ has the uniform files")
        return 0
    for cid, folder, kind, files in plans:
        migrate_change(cid, folder, kind, files)
        print(f"moved {cid} to the uniform files", flush=True)
    print(f"moved {len(plans)} change(s); specs/archive/ unchanged")
    return 0


def cmd_status(project: Project, args) -> int:
    project.require_init()
    state = project.constitution_state()
    design = project.ui_state()
    constitution = state["fm"]
    effective = project.level()
    pending = constitution.get("assurance") if state["changed"] and \
        constitution.get("assurance") != effective else None
    data = {"initialized": True, "assurance": effective, "assurance_pending": pending,
            "constitution_approved": constitution.get("approved") == "yes",
            "constitution_changed": state["changed"],
            "change": None, "in_flight": project.in_flight(), "notes": [],
            "capabilities": [{"name": info["name"], "prefix": prefix, "requirements": len(info["reqs"])}
                             for prefix, info in sorted(project.registry().items(),
                                                        key=lambda kv: kv[1]["name"])]}
    if not data["constitution_approved"]:
        data["notes"].append("constitution not approved yet (sdd approve)")
    if state["changed"]:
        data["notes"].append(f"{CONSTITUTION_ERROR}: review the edits, then sdd approve")
    active = project.active()
    if active and project.main_file(active):
        path = project.main_file(active)
        fm = read_front_matter(path.read_text())
        report = analyze(project, path)
        data["change"] = {"id": active, "title": fm.get("title"), "type": fm.get("type"),
                          "size": fm.get("size"), "assurance": fm.get("assurance"),
                          "status": fm.get("status"), **report.counts,
                          "open_questions": report.open_questions,
                          "check": {"stage": report.stage, "errors": len(report.errors),
                                    "warnings": len(report.warnings)}}
        data["next"] = next_step(project, fm, report)
    else:
        data["next"] = "sdd quick \"<idea>\" (or sdd propose \"<idea>\")"
    log = read_defect_log(project)  # the log belongs to the project, not to a change
    data["defects"] = defect_counts(log)
    holds = read_holds(project)  # REQ-BSL-007: the record belongs to the project, not to a change
    data["holds"] = hold_states(project, holds)
    if holds.problem:  # REQ-BSL-013: status reports an invalid record, never raises
        data["notes"].append(f"holds: {holds.problem}")
    if design["has_ui"] or design["rows"] or design["problem"]:
        record = design["record"] or {}
        data["design_drift"] = design["drift"]
        data["design"] = {"folder": record.get("folder"), "version": record.get("version"),
                          "items": design["items"], "problem": design["problem"],
                          "review": design["review"]}
    if args.json:
        print(json.dumps(data, indent=2))
        return 0
    shown = data["assurance"] + (f" ({pending} pending approval)" if pending else "")
    print(f"project assurance: {shown}"
          + ("" if data["constitution_approved"] else " (constitution not approved)"))
    if state["changed"]:
        print(f"{CONSTITUTION_ERROR}: review the edits, then sdd approve")
    for note in constitution_notes(state["text"]):
        print(note)
    if design["has_ui"] and not design["drift"]:
        record = design["record"]
        print(f"design: {record['folder']} · standard {record['version']} · approved")
    elif design["drift"]:
        print(design_drift_line(design))
    if design["review"]:  # REQ-UIK-005: until the next design approval
        folder = design["record"]["folder"]
        print("to review: " + ", ".join(f"{folder}/{rel} ({why})" for rel, why in sorted(design["review"].items())))
    if ui_declined(state["text"]):  # REQ-UIK-008: the operator's opt-out; text mode only
        print(UI_DECLINED_LINE)
    change = data["change"]
    if change:
        sc, tk = change["scenarios"], change["tasks"]
        print(f"active change: {change['id']} — {change['title']}")
        print(f"  {change['type']} · size {change['size']} · assurance {change['assurance']}"
              f" · status {change['status']}")
        print(f"  {change['requirements']} requirements · scenarios: {sc['happy']} happy, "
              f"{sc['negative']} negative, {sc['boundary']} boundary · tasks {tk['done']}/{tk['total']}"
              f" · {change['known_gaps']} known gaps · " + (f"{change['lines']} lines (baseline: no size cap)"
                                                             if report.baseline else
                                                             f"{change['lines']}/{change['cap']} lines"))
        if report.baseline and change["status"] not in TERMINAL:  # REQ-BSL-011: while it is open
            refs = refs_of(report.reqs)
            files = report.test_files if report.test_files is not None else test_files(project)
            found = tested(refs, files)
            n, m, k = baseline_count(refs, found, read_links(path.parent, refs, files)[0])
            print(f"  tests: {n} of {m} scenarios have a test ({k} by link)")
        if change.get("tiers"):
            print("  tiers: " + ", ".join(f"{n} {t}" for t, n in change["tiers"].items()))
        ck = change["check"]
        print(f"  check ({ck['stage']}): {ck['errors']} errors, {ck['warnings']} warnings"
              f" · {change['open_questions']} open questions")
    else:
        print("active change: none")
    if log.problem:
        print(f"defect log: {log.problem}")
    elif defect_line(data["defects"]):
        print(defect_line(data["defects"]))
    if holds.problem:
        print(f"holds: {holds.problem}")
    for hold in data["holds"]:  # REQ-BSL-007; REQ-BSL-009: a closed hold has its own line
        if hold["closed"]:
            print(f"hold: closed for baseline {hold['baseline']}: every scenario has a test "
                  f"(sdd.py hold lift {hold['baseline']} records it)")
            continue
        print(f"hold: new work waits for the tests to catch up with baseline {hold['baseline']} "
              f"(since {hold['since']}; {hold['tested']} of {hold['scenarios']} scenarios have a test)")
    if data["capabilities"]:
        print("living spec: " + ", ".join(
            f"{c['name']} ({c['prefix']}, {c['requirements']} requirement{'' if c['requirements'] == 1 else 's'})"
            for c in data["capabilities"]))
    others = [c for c in data["in_flight"] if not change or c["id"] != change["id"]]
    if others:
        print("other changes: " + ", ".join(f"{c['id']} ({c['status']})" for c in others))
    print(f"next: {data['next']}")
    return 0


def report_json(report: Report) -> dict:
    return {"ok": report.ok, "stage": report.stage, "errors": report.errors,
            "warnings": report.warnings, "coverage": report.coverage,
            "open_questions": report.open_questions, **report.counts, "defects": report.defects}


def defect_findings(project: Project, report: Report) -> None:
    """The defect log's counts on the report, and its problem as an error at verify, else a warning
    (REQ-DEF-004, REQ-DEF-006); analyze() itself, which the gates call, never reads the log."""
    log = read_defect_log(project)
    report.defects = defect_counts(log)
    if log.problem:
        (report.errors if report.stage == "verify" else report.warnings).append(log.problem)
    elif report.stage == "verify":  # REQ-DEF-009
        report.errors.extend(blocking_defects(log, report.change_id))


def cmd_check(project: Project, args) -> int:
    project.require_init()
    design = project.ui_state()
    drift = design_drift_line(design)
    if not (args.change or project.active()) and (design["has_ui"] or design["rows"] or design["problem"]):
        return check_design_only(design, drift, args.json,
                                 constitution_notes(project.constitution.read_text()))  # REQ-UIK-003
    report = analyze(project, project.current(args.change), args.stage)  # the drift error comes from analyze()
    defect_findings(project, report)
    report.warnings.extend(constitution_notes(project.constitution.read_text()))  # REQ-APR-004
    if args.json:
        print(json.dumps(report_json(report), indent=2))
    else:
        print(report.render())
    return 0 if report.ok else 1


def check_design_only(design: dict, drift, as_json: bool, warnings: list) -> int:
    """check with no active change in a project with a UI: the design findings and the constitution notes."""
    errors = [drift] if drift else []
    if as_json:
        print(json.dumps({"ok": not errors, "stage": "design", "errors": errors, "warnings": warnings}, indent=2))
        return 1 if errors else 0
    print("check design (no active change)")
    if errors:
        print(f"errors ({len(errors)}):")
        print(f"  - {drift}")
    if warnings:
        print(f"warnings ({len(warnings)}):")
        print("\n".join(f"  - {w}" for w in warnings))
    print("result: " + ("FAIL" if errors else "OK"))
    return 1 if errors else 0


def design_view(path: Path):
    """design.md without comments, fenced code blanked line by line; None for a mini change."""
    if read_front_matter(path.read_text()).get("size") != "standard":
        return None
    path = path.parent / "design.md"
    if not path.exists():
        return ""
    return blank_fences(strip_comments(path.read_text()))


def design_rules_apply(fm: dict) -> bool:
    """A standard change at designed or later; blocked counts as blocked_from, abandoned never."""
    if fm.get("size") != "standard":
        return False
    status = fm.get("status", "draft")
    status = fm.get("blocked_from") if status == "blocked" else status
    if status == "abandoned":
        return False
    return status in STATUS_ORDER and STATUS_ORDER.index(status) >= STATUS_ORDER.index("designed")


def design_findings(project: Project, path: Path, report: Report, err, warn):
    """The design rules of a standard change at designed or later: trace, failure modes, presence."""
    fm = read_front_matter(path.read_text())
    if not design_rules_apply(fm):
        return
    view = design_view(path) or ""
    known_ids = known_requirement_ids(project, report.reqs)
    check_design_trace(view, report, known_ids, err, warn)
    check_failure_modes(view, known_ids, counting_scenarios(project, report.reqs), err)
    level = report.level if report.level in LEVELS else project.level()  # as analyze() falls back
    check_failure_modes_present(view, level, err, warn)


def known_requirement_ids(project: Project, reqs: list) -> set:
    """Every requirement that exists: the change's (any tag) and the living spec's."""
    return {r.id for r in reqs} | {rid for info in project.registry().values() for rid in info["reqs"]}


def living_scenarios(project: Project) -> dict:
    """REQ ID -> scenario IDs, parsed from each capability's ## Requirements."""
    result = {}
    for info in project.registry().values():
        text = strip_comments(info["path"].read_text())
        reqs, _ = parse_requirements(sections(text).get("Requirements", ""))
        for req in reqs:
            result[req.id] = [s["id"] for s in req.scenarios]
    return result


def counting_scenarios(project: Project, reqs: list) -> set:
    """Scenario references that count: the change's (not removed), plus the living spec's for
    requirements the change neither modifies nor removes."""
    modified_ids = {r.id for r in reqs if r.tag == "MODIFIED"}
    removed_ids = {r.id for r in reqs if r.tag == "REMOVED"}
    result = {f"{r.id}.{s['id']}" for r in reqs if r.tag != "REMOVED" for s in r.scenarios}
    for rid, ids in living_scenarios(project).items():
        if rid in modified_ids or rid in removed_ids:
            continue
        result |= {f"{rid}.{i}" for i in ids}
    return result


def check_design_trace(view: str, report: Report, known_ids: set, err, warn):
    """REQ-ANL-002: design.md names only requirements that exist, and names every one of the change's."""
    named = list(dict.fromkeys(m.group(0) for m in REQ_TOKEN.finditer(view)))
    for rid in named:
        if rid not in known_ids:
            err(f"design.md names {rid}, which doesn't exist (in this change or the living spec)")
    for req in report.reqs:
        if req.id not in named and req.tag != "REMOVED":
            warn(f"{req.id} is not named in design.md: trace each component to its requirements")


def failure_mode_bullets(view: str) -> list:
    """The text of each bullet under design.md's ## Failure modes, marker and outer spaces removed."""
    body = sections(view).get("Failure modes", "")
    return [line[BULLET.match(line).end():].strip() for line in body.splitlines() if BULLET.match(line)]


def check_failure_modes(view: str, known_ids: set, scenario_ids: set, err):
    """REQ-ANL-003: each bullet under ## Failure modes is a well-formed entry."""
    bullets = failure_mode_bullets(view)
    entries, nones = [], []
    for text in bullets:
        m = FM_ENTRY.match(text)
        if not m:
            err(f'Failure modes: "{text}" is neither a failure-mode entry nor a None line')
        elif m.group(2):
            entries.append(text)
            check_fm_entry(m.group(1), text[m.end():], known_ids, scenario_ids, err)
        else:
            nones.append(text)
            check_none_line(text[m.end():], err)
    if nones and (entries or len(nones) > 1):
        err("Failure modes: a None line can't sit next to entries")
    check_fm_numbers(bullets, err)


def failure_mode_entries(view: str) -> list:
    """The bullets under ## Failure modes that are entries (FM<n> or None first), well formed or not."""
    return [text for text in failure_mode_bullets(view) if FM_ENTRY.match(text)]


def check_failure_modes_present(view: str, level: str, err, warn):
    """REQ-ANL-004: design.md has an entry under ## Failure modes; an error at production and above,
    a warning below."""
    if failure_mode_entries(view):
        return
    emit = err if LEVELS.index(level) >= LEVELS.index("production") else warn
    emit('design.md has no failure modes: list each as "- FM<n> <what fails> → <scenario>", '
         'or write "- None — <reason>"')


def check_fm_numbers(bullets: list, err):
    """An FM number is used once; numbers compare as integers, and each repeat is reported once."""
    seen_numbers, reported = set(), set()
    for text in bullets:
        m = FM_ENTRY.match(text)
        if not (m and m.group(2)):
            continue
        number = int(m.group(2))
        if number in seen_numbers:
            if number not in reported:
                err(f"Failure modes: FM{number} is repeated")
                reported.add(number)
        seen_numbers.add(number)


def check_none_line(body: str, err):
    """A None line: ':' or '—' then a reason of at least three words."""
    if body.strip() and not re.match(r"\s*[:—]", body):
        err('Failure modes: the None line needs ":" or "—" before its reason')
        return
    none_reason = re.sub(r"^\s*[:—]\s*", "", body)
    if len(none_reason.split()) < 3:
        err("Failure modes: the None line needs a reason of at least 3 words")


def check_fm_entry(label: str, body: str, known_ids: set, scenario_ids: set, err):
    """One FM<n> entry: its body (after the label) holds text, an arrow and an outcome."""
    if "→" not in body:
        err(f"Failure modes: {label} has no outcome (end the line with → <scenarios> or → N/A: <reason>)")
        return
    text, outcome = (part.strip() for part in body.rsplit("→", 1))
    if not re.sub(r"^[:—]\s*", "", text):
        err(f"Failure modes: {label} has no text before its arrow")
        return
    na = NA_OUTCOME.match(outcome)
    if na:
        na_reason = na.group(1).strip()
        if len(na_reason.split()) < 3:
            err(f"Failure modes: {label}'s N/A needs a real reason (at least 3 words)")
        return
    refs = [part.strip() for part in outcome.split(",")]
    for part in refs:
        if not SCENARIO_REF.fullmatch(part):
            err(f"Failure modes: {label}'s outcome is neither scenario references nor N/A: {outcome}")
            return
    check_fm_refs(label, refs, known_ids, scenario_ids, err)


def check_fm_refs(label: str, refs: list, known_ids: set, scenario_ids: set, err):
    """Each reference names a scenario that counts; one whose requirement doesn't exist is left to
    the design trace (REQ-ANL-002), so it is reported once."""
    for ref in refs:
        if ref.split(".")[0] not in known_ids:
            continue
        if ref not in scenario_ids:
            err(f"Failure modes: {label} names {ref}, which doesn't exist: a failure mode the spec "
                "doesn't cover needs an amendment (sdd amend)")


def split_contracts(view: str) -> tuple:
    """(the view's lines outside ## Contracts, the lines inside it)."""
    outside, inside, current = [], [], None
    for line in view.splitlines():
        if line.startswith("## "):
            current = line[3:].strip()
        (inside if current == "Contracts" else outside).append(line)
    return outside, inside


def contract_name(name: str) -> str:
    """A name as written, trimmed of spaces, then of surrounding backticks."""
    return name.strip().strip("`")


def interface_names(lines: list) -> list:
    """The name on each interface line, in order ("" for a line with no name)."""
    return [contract_name(m.group(1)) for m in map(INTERFACE_LINE.match, lines) if m]


def contract_entries(lines: list) -> list:
    """The name of each ### entry, in order ("" for an entry with no name)."""
    return [contract_name(m.group(1)) for m in map(CONTRACT_ENTRY.match, lines) if m]


def check_contracts(view: str, err, warn):
    """REQ-ANL-005: each interface listed outside ## Contracts has a ### entry inside it."""
    outside, inside = split_contracts(view)
    interfaces, entries = interface_names(outside), contract_entries(inside)
    for name in interfaces:
        if not name:
            err("an interface line has no name")
    for name in entries:
        if not name:
            err("a contract entry under ## Contracts has no name")
    for name in dict.fromkeys(n for n in interfaces if n):
        if name not in entries:
            err(f'the interface "{name}" has no contract entry (add "### {name}" under ## Contracts)')
    seen_entries = set()
    for name in filter(None, entries):
        if name in seen_entries:
            err(f'the contract entry "{name}" is repeated')
        seen_entries.add(name)
    listed = set(interfaces)
    for name in dict.fromkeys(n for n in entries if n):
        if name not in listed:
            warn(f'the contract entry "{name}" has no interface line')


def clause_words(clause: str) -> set:
    """A clause's words: runs of five or more ASCII letters, lowercased."""
    return {word.lower() for word in CLAUSE_WORD.findall(clause)}


def distinctive_words(clauses: list) -> list:
    """For each clause, the words no other clause of the statement has."""
    words = [clause_words(clause) for clause in clauses]
    return [own - set().union(*(other for j, other in enumerate(words) if j != i))
            for i, own in enumerate(words)]


def scenario_words(req) -> set:
    """The lowercased letter runs of the Given, When and Then cells of the requirement's scenarios."""
    return {word.lower() for s in req.scenarios for cell in (s["given"], s["when"], s["then"])
            for word in LETTERS.findall(cell)}


def check_requirement_clauses(req, warn):
    """REQ-ANL-006: warn about each clause of the statement whose distinctive words no scenario has."""
    clauses = [c.strip() for c in req.text.split(";") if c.strip()]
    if len(clauses) < 2:
        return
    mentioned = scenario_words(req)
    for clause, distinct in zip(clauses, distinctive_words(clauses)):
        if distinct and not distinct & mentioned:
            shown = clause[:-1] if clause.endswith(".") else clause
            warn(f'{req.id}: no scenario exercises the clause "{shown}" (heuristic)')


def check_balance(report: Report, warn):
    """REQ-ANL-007: warn when happy scenarios outnumber every non-happy one (boundary included)."""
    sc = report.counts["scenarios"]
    happy, negative, boundary, level = sc["happy"], sc["negative"], sc["boundary"], report.level
    if happy > negative + boundary and level != "prototype":
        warn(f"{happy} happy scenarios outweigh {negative + boundary} non-happy ones")


def cross_artifact(project: Project, path: Path, report: Report):
    """Analyze-only findings, appended to check's report; design errors also land in design_errors."""
    design_findings(project, path, report, report.design_error, report.warnings.append)
    for req in (r for r in report.reqs if r.tag != "REMOVED"):
        check_requirement_clauses(req, report.warnings.append)
    check_balance(report, report.warnings.append)


def full_analysis(project: Project, path: Path) -> Report:
    """check's plan-stage report; the cross-artifact findings are appended to it."""
    report = analyze(project, path, "plan")
    cross_artifact(project, path, report)
    return report


def render_analysis(report: Report) -> str:
    """analyze's text report: check's, headed for analyze, with the scenarios line."""
    return report.render(head=f"analyze {report.change_id} (assurance: {report.level})", scenarios=True)


def cmd_analyze(project: Project, args) -> int:
    project.require_init()
    report = full_analysis(project, project.current(args.change))
    defect_findings(project, report)
    if args.json:
        print(json.dumps(report_json(report), indent=2))
    else:
        print(render_analysis(report))
    return 1 if report.errors else 0


GATE_LINES = {
    "spec": "gate: the operator approves the spec (sdd approve spec)",
    "plan": "gate: the operator approves the plan (sdd approve plan)",
    "results": "gate: the operator approves the results (sdd approve results)",
    "review": "gate: the operator reviews the verification, then sdd archive",
    "gaps": "gate: the operator decides on the gaps (amend or accept), then sdd verify",
    "amend": "gate: the operator approves the amendment (sdd approve amend)",
    "none": "gate: none",
}


def next_lines(project: Project, path: Path) -> list:
    """What sdd.py next prints: the numbered steps to the next gate, then the gate line."""
    fm = read_front_matter(path.read_text())
    early = early_lines(project, path, fm)
    if early is not None:
        return early
    steps, gate = next_plan(project, path, fm)
    return [f"{n}. sdd {step}" for n, step in enumerate(steps, 1)] + [GATE_LINES[gate]]


def amendment_logged(whole: str) -> bool:
    """Whether an edit is logged under ## Amendments and not yet approved: more entries than amend approvals."""
    logged = sum(1 for line in sections(strip_comments(whole)).get("Amendments", "").splitlines()
                 if AMENDMENT_ENTRY.match(line))
    return logged > approvals(whole).count("amend")


def early_lines(project: Project, path: Path, fm: dict):
    """The one line (or amend step and gate) that replaces everything else, or None, in design.md's
    order: an abandoned change, a changed constitution, design drift, an edited approved spec (its amend gate alone
    once the edit is logged), a blocked change."""
    if fm.get("status") == "abandoned":
        return ["nothing to run: the change is abandoned"]
    changed = project.constitution_state()["changed"]
    if changed:
        return [f"{CONSTITUTION_ERROR}: review it, then sdd approve (constitution)"]
    if project.ui_state()["drift"]:  # REQ-UIK-003, after the constitution's line
        return [f"{DESIGN_DRIFT}: review the gallery, then sdd approve design"]
    whole = change_text(path)
    if spec_edited_since_approval(fm, whole, path.read_text()):
        if not amendment_logged(whole):
            return ["1. sdd amend", GATE_LINES["amend"]]
        return [GATE_LINES["amend"]]
    if fm.get("status") == "blocked":
        return ["blocked: resolve the blocker, then sdd status"]
    return None


def next_plan(project: Project, path: Path, fm: dict) -> tuple:
    """(steps, gate) by size and status, as in design.md's table for sdd.py next."""
    status, size = fm.get("status", "draft"), fm.get("size", "mini")
    if size == "standard" and status in ("draft", "clarifying"):
        return spec_stage_steps(project, path), "spec"
    if size == "standard" and status in ("spec-approved", "designed"):
        return plan_stage_steps(project, path, status), "plan"
    if size == "mini" and status == "draft":
        return mini_draft_steps(project, path), "plan"
    if status in ("planned", "implementing"):
        return implement_stage_steps(status, path), results_gate(size)
    if status == "verifying":
        return verify_stage_steps(path), verify_stage_gate(path, size)
    if status == "verified" and size == "mini":
        return [], "review"
    if status == "verified":
        return ["archive"], "none"
    raise SddError(f'cannot list steps: unknown status "{status}"')


def results_gate(size: str) -> str:
    """The gate after verify: the operator approves the results (standard) or reviews them (mini)."""
    return "results" if size == "standard" else "review"


def implement_stage_steps(status: str, path: Path) -> list:
    """A change between the plan gate and its results gate: implement while it is planned or a task
    is unticked, then verify."""
    tasks, _ = parse_tasks(sections(strip_comments(change_text(path))).get("Tasks", ""))
    unticked = sum(1 for task in tasks if not task["done"])
    steps = ["implement"] if status == "planned" or unticked else []
    return steps + ["verify"]


def verifier_verdict(path: Path):
    """(word, rest) of the change's latest Verifier verdict, or None."""
    return latest_verdict(sections(strip_comments(change_text(path))).get("Verification", ""))


def verify_stage_steps(path: Path) -> list:
    """A change at verifying: verify until the Verifier has written a verdict."""
    return ["verify"] if verifier_verdict(path) is None else []


def verify_stage_gate(path: Path, size: str) -> str:
    """The results gate, or the gaps gate when the latest verdict is not PASS."""
    found = verifier_verdict(path)
    return "gaps" if found and found[0].upper() != "PASS" else results_gate(size)


def spec_stage_steps(project: Project, path: Path) -> list:
    """A standard change before the spec gate: propose while a core topic is uncovered, specify while
    the spec has another problem, then clarify while it applies."""
    report = analyze(project, path, "spec")
    steps = [step for step in (propose_step(report),) if step]
    if spec_needs_work(report):
        steps.append("specify")
    if clarify_applies(report):
        steps.append("clarify")
    return steps


def propose_step(report: Report):
    """REQ-ORC-005: the propose step while the Topics table leaves a core topic uncovered, else None."""
    if report.uncovered_topics:
        return f"propose: finish the interview (missing: {', '.join(report.uncovered_topics)})"
    return None


def spec_needs_work(report: Report) -> bool:
    """No requirements yet, or a spec error that is not about a Critic round or an uncovered topic
    (clarify and propose fix those): specify fixes it."""
    return report.counts["requirements"] == 0 or bool(spec_errors_outside_rounds(report))


def mini_draft_steps(project: Project, path: Path) -> list:
    """A mini draft, which has one gate (plan): propose, specify, tasks, then clarify, each while it applies."""
    report = analyze(project, path, "spec")
    wanted = [
        (propose_step(report), bool(propose_step(report))),
        ("specify", spec_needs_work(report)),
        ("tasks", needs_tasks(project, path, report)),
        ("clarify", clarify_applies(report)),
    ]
    return [step for step, applies in wanted if applies]


def needs_tasks(project: Project, path: Path, report: Report) -> bool:
    """No tasks yet, or a plan-stage error that the spec stage does not report (tasks fixes those)."""
    return not report.counts["tasks"]["total"] or bool(plan_errors_only(project, path, report))


def plan_errors_only(project: Project, path: Path, spec_report: Report) -> list:
    """The plan-stage errors the spec stage does not report, other than the design errors (REQ-ANL-002 to 005)."""
    full = full_analysis(project, path)
    return [error for error in full.errors if error not in spec_report.errors and error not in full.design_errors]


def spec_errors_outside_rounds(report: Report) -> list:
    """The spec-stage errors that are not about a Critic round or an uncovered topic (those are for
    clarify and propose to fix)."""
    return [error for error in report.errors if error not in report.round_errors and error not in report.topic_errors]


def clarify_applies(report: Report) -> bool:
    """Whether the Spec Critic's round still has work: a gate error, an open question or a finding."""
    return bool(report.critic or report.open_questions)


def plan_stage_steps(project: Project, path: Path, status: str) -> list:
    """A standard change between the spec and plan gates: design, tasks, analyze; at designed, design
    only while a design rule (REQ-ANL-002 to REQ-ANL-005) reports an error, tasks only while there
    are none or a plan error (other than a design error) is reported."""
    if status == "spec-approved":
        return ["design", "tasks", "analyze"]
    report = full_analysis(project, path)
    steps = []
    if report.design_errors:
        steps.append("design")
    if needs_tasks(project, path, analyze(project, path, "spec")):
        steps.append("tasks")
    return steps + ["analyze"]


def cmd_next(project: Project, args) -> int:
    project.require_init()
    for line in next_lines(project, project.current(args.change)):
        print(line)
    return 0


def topic_lines(path: Path, whole: str) -> list:
    """The errors check_topics gives on the change's main file (REQ-PRP-001), warnings dropped."""
    found = []
    scratch = Report(path.parent.name, "spec", "")
    check_topics(sections(blank_fences(strip_comments(whole))), whole, scratch, found.append, lambda message: None)
    return found


def intent_problems(project: Project, path: Path, fm: dict) -> tuple:
    """What refuses approve intent (REQ-APR-008, REQ-STK-005): the lines to print and the first refusal, or None."""
    whole = path.read_text()
    secs = sections(strip_comments(whole))
    lines, errors = [], []
    if not secs.get("Intent", "").strip():
        errors.append("the Intent section is empty")
    if not secs.get("Scope", "").strip():
        errors.append("the Scope section is empty")
    if fm.get("type") == "defect":  # its Defect fields, Root cause excepted; its topics aren't checked
        fields = {}
        for line in secs.get("Defect", "").splitlines():
            match = DEFECT_FIELD.match(line)
            if match:
                fields[match.group(1).strip().lower()] = match.group(2).strip()
        empty = [f"Defect: '{name}' is empty" for name in DEFECT_FIELDS if not fields.get(name.lower())]
        if empty:
            lines.extend(empty)
            errors.append("the Defect section is incomplete")
    elif fm.get("type") in ("feature", "hardening"):
        found = topic_lines(path, whole)
        if found:
            lines.extend(found)
            errors.append("the interview is not covered")
    open_questions = sum(secs.get(name, "").count("[NEEDS CLARIFICATION") for name in ("Intent", "Scope"))
    if open_questions:
        errors.append(f"{open_questions} open question(s) in the intent must be answered first")
    if had_round(path) and not round_closed(path):  # REQ-STK-005.N6: after every REQ-APR-008 refusal
        errors.append("the stakeholder round is still open: when the product owner says every return is in, "
                      "close it (sdd stakeholders close)")
    elif read_returns(fm):  # REQ-STK-005: the stakeholder input is reconciled, checked after every other refusal
        unreconciled = []
        check_stakeholders(project, path, fm, sections(blank_fences(strip_comments(whole))), unreconciled.append)
        if unreconciled:
            lines.extend(unreconciled)
            errors.append("the stakeholder input is not reconciled")
    return lines, (errors[0] if errors else None)


def approve_intent(project: Project, path: Path, evidence: str) -> int:
    """REQ-APR-008: record the operator's approval of the documented intent and lock it (REQ-APR-009)."""
    text = path.read_text()
    fm = read_front_matter(text)
    status = fm.get("status")
    if status not in UNLOCKED_STATUSES:
        raise SddError(f"change is '{status}': intent approval applies to an open change (draft or clarifying)")
    if "intent" in approvals(text):
        raise SddError("the intent is already approved: change it through an amendment (sdd amend)")
    lines, error = intent_problems(project, path, fm)
    for line in lines:
        print(line)
    if error:
        raise SddError(f"intent approval refused: {error}")
    append_approval(path, "intent", evidence)
    text = path.read_text()
    path.write_text(set_front_matter(text, "intent_hash", intent_hash(text)))
    print(f"{path.parent.name}: intent approved; the intent is locked (status stays '{status}')")
    return 0


def amend_intent(project: Project, path: Path, status: str, evidence: str) -> int:
    """REQ-APR-009: the operator accepts an edit of the approved intent on an open change; status is unchanged."""
    text = path.read_text()
    current = intent_hash(text)
    if read_front_matter(text).get("intent_hash") == current:
        raise SddError("nothing to amend: the spec hasn't changed since it was last approved")
    if not amendment_logged(change_text(path)):
        raise SddError("log the amendment first under ## Amendments: "
                       "'- A<n> <date>: <reason> → <what changed>'")
    path.write_text(set_front_matter(text, "intent_hash", current))
    report = analyze(project, path)
    if not report.ok:
        path.write_text(text)
        print(report.render())
        raise SddError("amendment refused: fix the check errors first (nothing was recorded)")
    append_approval(path, "amend", evidence)
    print(f"{path.parent.name}: amendment approved; the intent is locked again (status stays '{status}')")
    return 0


def require_intent_for_ultra(args, path: Path) -> None:
    """An ultra approval needs the exact "intent" row (REQ-APR-005.N6, N7, B4); an unmarked one never asks."""
    if args.ultra and "intent" not in [gate.strip() for gate in approvals(path.read_text())]:
        raise SddError("an ultra approval needs the operator's intent approval first (sdd.py approve intent)")


def had_round(path: Path) -> bool:
    """The change had a stakeholder round: an interview file or a recorded return (REQ-STK-005, REQ-STK-006)."""
    folder = path.parent / STAKEHOLDERS
    return (folder / "interview.md").is_file() or bool(read_returns(read_front_matter(path.read_text())))


def require_intent_for_round(path: Path, gate: str) -> None:
    """A change that had a stakeholder round needs the exact "intent" row before its spec gate (REQ-STK-006)."""
    if had_round(path) and "intent" not in [row.strip() for row in approvals(path.read_text())]:
        raise SddError(f"{gate} approval refused: the stakeholder round needs the product owner's "
                       "intent approval first (sdd approve intent)")


RESILIENCE_POLICY_HEADER = ("Rule", "Kind", "Waiver", "Rule text")
RESILIENCE_DEPARTURE_HEADER = ("Rule", "Terms", "Scope", "Decision")
RESILIENCE_RECORDS = "resilience-decisions"
RESILIENCE_DRAFT_FIELDS = ("rule", "terms", "scope", "rationale", "risk")


def resilience_rule(project: Project, rule: str) -> tuple[str, str]:
    state = project.constitution_state()
    body = constitution_parts(state["text"]).get("Resilience", "")
    rules = read_table(body, RESILIENCE_POLICY_HEADER)
    if not state["reference"] or state["changed"] or not rules:
        raise SddError("no approved resilience policy")
    matching = [row for row in rules if row[0] == rule]
    if len(matching) != 1 or not matching[0][3]:
        raise SddError(f"unidentified or ambiguous resilience rule: {rule}")
    _, kind, waiver, rule_text = matching[0]
    if kind != "operational" or waiver != "waivable":
        raise SddError(f"non-waivable resilience rule: {rule}")
    return state["current"], rule_text


def resilience_digest(record: dict) -> str:
    encoded = json.dumps(record, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def resilience_departures(path: Path) -> list:
    parts = constitution_parts(path.read_text())
    body = parts.get("Resilience departures", "").strip()
    if not body:
        return []
    rows = read_table(body, RESILIENCE_DEPARTURE_HEADER)
    if rows is None:
        raise SddError("Resilience departures needs Rule, Terms, Scope and Decision columns")
    return rows


def validate_resilience_departures(project: Project, path: Path, departures: list) -> None:
    for rule, terms, scope, reference in departures:
        decision = read_resilience_record(path.parent, reference)
        fingerprint, _ = resilience_rule(project, rule)
        if decision.get("rule") != rule:
            raise SddError("resilience approval rule does not match")
        if decision.get("constitution") != fingerprint:
            raise SddError("resilience approval constitution does not match")
        if decision.get("terms") != terms:
            raise SddError("resilience approval terms do not match")
        if decision.get("scope") != scope:
            raise SddError("resilience approval scope does not match")
        require_current_resilience_decision(path.parent, reference)


def resilience_gate_evidence(path: Path, evidence: str, include_empty: bool = False) -> str:
    departures = resilience_departures(path)
    if not departures and not include_empty:
        return evidence
    references = [row[3] for row in departures]
    if references:
        evidence += f" · resilience decisions {', '.join(references)}"
    return f"{evidence} · resilience departures fingerprint {resilience_digest({'departures': departures})}"


def approved_resilience_fingerprint(proposal: str) -> str:
    body = constitution_parts(proposal).get("Approvals", "")
    rows = read_table(body, ("Gate", "Date", "Evidence")) or []
    for gate, _, evidence in reversed(rows):
        if gate not in ("spec", "spec (ultra)", "plan", "plan (ultra)", "amend"):
            continue
        marker = re.search(r" · resilience departures fingerprint ([a-f0-9]{64})$", evidence)
        if marker:
            return marker.group(1)
    return resilience_digest({"departures": []})


def read_resilience_record(change: Path, reference: str) -> dict:
    if not reference:
        raise SddError("missing resilience approval reference")
    change_id, _, decision = reference.partition(":")
    if change_id != change.name:
        raise SddError("resilience approval references the wrong change")
    if not re.fullmatch(r"[a-f0-9]{64}\.[a-f0-9]{64}", decision):
        raise SddError("invalid resilience approval reference")
    slot, _, digest = decision.partition(".")
    path = change / RESILIENCE_RECORDS / f"{slot}.json"
    record, stored_digest = load_resilience_record(path)
    if stored_digest != digest:
        raise SddError("resilience approval binding mismatch")
    if record.get("change") != change_id:
        raise SddError("resilience approval references the wrong change")
    return record


def load_resilience_record(path: Path) -> tuple[dict, str]:
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError) as error:
        raise SddError("missing or incomplete resilience approval") from error
    except OSError as error:
        raise SddError("unreadable resilience approval") from error
    if not isinstance(record, dict):
        raise SddError("missing or incomplete resilience approval")
    digest = record.pop("digest", None)
    if resilience_digest(record) != digest:
        raise SddError("resilience approval binding mismatch")
    return record, digest


def require_current_resilience_decision(change: Path, reference: str) -> None:
    history, successors = {}, {}
    for path in (change / RESILIENCE_RECORDS).glob("*.json"):
        record, digest = load_resilience_record(path)
        entry = f"{change.name}:{path.stem}.{digest}"
        predecessor = record.get("predecessor")
        history[entry] = predecessor
        if predecessor:
            successors[predecessor] = successors.get(predecessor, 0) + 1
    if successors.get(reference, 0) > 1:
        raise SddError("ambiguous resilience approval history")
    if reference in successors:
        raise SddError("resilience approval was superseded")
    visited = set()
    while reference:
        if reference in visited or reference not in history or successors.get(reference, 0) > 1:
            raise SddError("ambiguous resilience approval history")
        visited.add(reference)
        reference = history[reference]


def write_resilience_record(folder: Path, slot: str, record: dict) -> str:
    """Publish a complete decision without replacing a predecessor or competing writer."""
    digest = resilience_digest(record)
    reference = f"{record['change']}:{slot}.{digest}"
    try:
        folder.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=folder) as staging:
            staged = Path(staging) / "decision"
            with staged.open("w", encoding="utf-8") as handle:
                json.dump({**record, "digest": digest}, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
                handle.flush()
                os.fsync(handle.fileno())
            os.link(staged, folder / f"{slot}.json")
    except FileExistsError as error:
        raise SddError(f"resilience decision already recorded or competing approval at {slot}") from error
    except OSError as error:
        raise SddError(f"cannot store resilience decision: {error.strerror or error}") from error
    return reference


def approve_resilience_exception(project: Project, path: Path, args, evidence: str) -> int:
    if args.role != "product-owner":
        raise SddError("resilience exception approval requires --role product-owner")
    try:
        draft = json.loads(Path(args.decision).read_text(encoding="utf-8")) if args.decision else None
    except (OSError, ValueError) as error:
        raise SddError("cannot read resilience decision draft") from error
    if not isinstance(draft, dict):
        raise SddError("resilience exception approval requires a decision draft")
    for field in RESILIENCE_DRAFT_FIELDS:
        if not isinstance(draft.get(field), str) or not draft[field].strip():
            raise SddError(f"resilience decision is missing {field}")
    constitution, rule_text = resilience_rule(project, draft["rule"])
    record = {field: draft[field] for field in RESILIENCE_DRAFT_FIELDS}
    record.update(change=path.parent.name, constitution=constitution, rule_text=rule_text,
                  role=args.role, evidence=evidence)
    predecessor = draft.get("predecessor")
    if predecessor is None:
        slot = resilience_digest({"rule": record["rule"], "scope": record["scope"]})
    else:
        if not isinstance(predecessor, str) or not predecessor:
            raise SddError("invalid resilience predecessor reference")
        previous = read_resilience_record(path.parent, predecessor)
        if previous.get("rule") != record["rule"]:
            raise SddError("resilience revision references a different rule")
        require_current_resilience_decision(path.parent, predecessor)
        record["predecessor"] = predecessor
        slot = resilience_digest({"predecessor": predecessor})
    reference = write_resilience_record(path.parent / RESILIENCE_RECORDS, slot, record)
    print(f"resilience exception approved: {reference}")
    return 0


def cmd_approve(project: Project, args) -> int:
    project.require_init()
    if args.ultra and args.gate in OPERATOR_GATES:  # before every status and evidence error (REQ-APR-006)
        raise SddError(f"the {args.gate} approval is the operator's own: it cannot be marked ultra")
    tests_error = "--tests applies only to the spec approval of a baseline"  # REQ-BSL-005
    if args.tests is not None and args.gate != "spec":
        raise SddError(tests_error)
    evidence = args.evidence.strip()
    if not evidence:
        raise SddError("approval needs --evidence: the operator's words and where they were given")
    if args.gate == "design":  # before project.current(): it needs no active change
        return approve_design(project, evidence)
    if args.gate == "constitution":
        state = project.constitution_state()
        text, fm = state["text"], state["fm"]
        level = fm.get("assurance", "")
        if level not in LEVELS:
            raise SddError(f"the constitution's assurance level '{level or '(missing)'}' is not one of: "
                           f"{', '.join(LEVELS)}")
        problem = constitution_section_error(text)
        if problem:
            raise SddError(problem)
        if state["reference"] and not state["changed"]:
            raise SddError("nothing changed since approval: the constitution matches its last approval")
        again = fm.get("approved") == "yes"
        note = f"· fingerprint {state['current']} · level {level}"
        previous = state["approved_level"]
        if previous and LEVELS.index(level) < LEVELS.index(previous):
            note += f" · assurance lowered {previous} → {level}"
        for key, value in (("approved", "yes"), ("fingerprint", state["current"]), ("approved_level", level)):
            text = set_front_matter(text, key, value)
        project.constitution.write_text(text)
        append_approval(project.constitution, "constitution (re-approval)" if again else "constitution",
                        f"{evidence} {note}")
        print("constitution re-approval recorded" if again else "constitution approved")
        return 0
    path = project.current(args.change)
    if args.gate == "resilience-exception":
        return approve_resilience_exception(project, path, args, evidence)
    if args.gate == "intent":
        return approve_intent(project, path, evidence)
    fm = read_front_matter(path.read_text())
    status, size = fm.get("status"), fm.get("size", "mini")
    if args.gate == "spec" and is_baseline(fm):
        return approve_baseline(project, path, args, evidence)
    if args.tests is not None:
        raise SddError(tests_error)
    if args.gate == "spec":
        if size != "standard":
            raise SddError("mini changes have a single gate: sdd.py approve plan")
        if status not in ("draft", "clarifying"):
            raise SddError(f"change is '{status}': spec approval applies to a draft change")
        require_intent_for_ultra(args, path)
        require_intent_for_round(path, "spec")
        report = analyze(project, path, "spec")
        if not report.ok:
            print(report.render())
            raise SddError("spec approval refused: fix the check errors first")
        if report.open_questions:
            raise SddError(f"spec approval refused: {report.open_questions} open question(s) "
                           "must be answered first")
        if report.critic:
            raise SddError("spec approval refused: " + "; ".join(report.critic))
        append_approval(path, "spec (ultra)" if args.ultra else "spec", resilience_gate_evidence(path, evidence))
        text = set_front_matter(path.read_text(), "status", "spec-approved")
        path.write_text(text)
        path.write_text(set_front_matter(text, "spec_hash", spec_hash(change_text(path), text)))
        print(f"{path.parent.name}: spec approved → spec-approved (the spec is now locked)")
        return 0
    if args.gate == "results":
        if size != "standard" and not run_in_ultra(path.read_text()):  # REQ-APR-007
            raise SddError("mini changes have no results gate: use sdd.py advance verified")
        if status != "verifying":
            raise SddError(f"change is '{status}': results approval applies to a verifying change")
        defect_gate(project, path.parent.name)
        report = analyze(project, path, "verify")
        if not report.ok:
            print(report.render())
            raise SddError("results approval refused: the verify check fails")
        problem = verdict_problem(change_text(path))
        if problem:
            raise SddError(f"results approval refused: {problem}")
        append_approval(path, "results", evidence)
        path.write_text(set_front_matter(path.read_text(), "status", "verified"))
        print(f"{path.parent.name}: results approved → verified")
        return 0
    if args.gate == "plan":
        expected = "designed" if size == "standard" else "draft"
        if status != expected:
            if size == "standard":
                raise SddError(f"plan approval comes after design: the change is '{status}', "
                               "not 'designed' (sdd.py advance designed)")
            raise SddError(f"change is '{status}': plan approval applies to a draft change")
        require_intent_for_ultra(args, path)
        if fm.get("type", "feature") == "feature":  # REQ-BSL-006: a defect or hardening gate never reads it
            hold_gate(project)
        if size != "standard":
            require_intent_for_round(path, "plan")
        report = full_analysis(project, path)
        if report.errors:
            print(render_analysis(report))
            raise SddError("plan approval refused: fix the analyze errors first")
        if report.open_questions:
            raise SddError(f"plan approval refused: {report.open_questions} open question(s) "
                           "must be answered first")
        if size != "standard" and report.critic:  # standard met this at the spec gate
            raise SddError("plan approval refused: " + "; ".join(report.critic))
        if size != "standard":
            evidence = resilience_gate_evidence(path, evidence)
        append_approval(path, "plan (ultra)" if args.ultra else "plan", evidence)
        text = set_front_matter(path.read_text(), "status", "planned")
        path.write_text(text)
        if size != "standard":  # standard locked its spec at the spec gate
            path.write_text(set_front_matter(text, "spec_hash", spec_hash(change_text(path), text)))
        print(f"{path.parent.name}: plan approved → planned")
        return 0
    # amend: the operator accepts a spec change made after approval; status is unchanged.
    if status in UNLOCKED_STATUSES and "intent" in approvals(path.read_text()):
        return amend_intent(project, path, status, evidence)
    if status not in AMENDABLE:
        raise SddError(f"change is '{status}': amendments apply to an approved, unfinished change")
    text = path.read_text()
    whole = change_text(path)
    current = spec_hash(whole, text)
    if read_front_matter(text).get("spec_hash") == current:
        raise SddError("nothing to amend: the spec hasn't changed since it was last approved")
    if not amendment_logged(whole):
        raise SddError("log the amendment first under ## Amendments: "
                       "'- A<n> <date>: <reason> → <what changed>'")
    departures = resilience_departures(path)
    if resilience_digest({"departures": departures}) != approved_resilience_fingerprint(text):
        validate_resilience_departures(project, path, departures)
        evidence = resilience_gate_evidence(path, evidence, include_empty=True)
    path.write_text(set_front_matter(text, "spec_hash", current))
    report = analyze(project, path)
    if not report.ok:
        path.write_text(text)
        print(report.render())
        raise SddError("amendment refused: fix the check errors first (nothing was recorded)")
    append_approval(path, "amend", evidence)
    print(f"{path.parent.name}: amendment approved; the spec is locked again (status stays '{status}')")
    return 0


class HoldRecord:
    """specs/holds.md as read (REQ-BSL-013): whether it exists, its text, its rows and its first problem.
    Each row is a dict with the six cells and `line`, its index in the text's lines."""
    def __init__(self):
        self.exists, self.text, self.rows, self.problem = False, None, [], None


HOLD_KEYS = ("baseline", "status", "since", "evidence", "lifted", "lift_evidence")


def read_holds(project: Project) -> HoldRecord:
    """Read specs/holds.md as UTF-8, comments blanked with line numbers kept; rows numbered from 1 after the
    header, separator rows skipped; the first problem only (REQ-BSL-013). No file: no hold."""
    record, path = HoldRecord(), project.root / HOLDS
    if not path.exists():
        return record
    record.exists = True
    try:
        record.text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        record.problem = f"cannot read {HOLDS}"
        return record
    blank = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), record.text, flags=re.S)
    table = [(i, table_cells(line)) for i, line in enumerate(blank.splitlines()) if line.strip().startswith("|")]
    if not table or tuple(table[0][1]) != HOLD_HEADER:
        record.problem = f"{HOLDS}: the table needs the header {hold_row(HOLD_HEADER)}"
        return record
    number = 0
    for i, cells in table[1:]:
        if is_separator(cells):
            continue
        number += 1
        if len(cells) != len(HOLD_HEADER):
            record.problem = f"{HOLDS}: row {number} has {len(cells)} cells, not {len(HOLD_HEADER)}"
            return record
        if cells[1] not in ("open", "lifted"):
            record.problem = f"{HOLDS}: row {number} has an unknown status '{cells[1]}' (open, lifted)"
            return record
        record.rows.append({**dict(zip(HOLD_KEYS, cells)), "line": i})
    return record


def hold_row(cells) -> str:
    """One row of specs/holds.md: a '|' in a cell written '\\|', line breaks as spaces (REQ-BSL-013)."""
    return "| " + " | ".join(" ".join(str(cell).replace("|", "\\|").splitlines()) for cell in cells) + " |"


def holds_with(text, row: str) -> str:
    """The hold record with `row` after its last row; a new record when `text` is None."""
    if text is None:
        return ("# Holds\n\n" + hold_row(HOLD_HEADER) + "\n" + hold_row(["---"] * len(HOLD_HEADER)) + "\n"
                + row + "\n")
    lines = text.splitlines()
    last = max(i for i, line in enumerate(lines) if line.strip().startswith("|"))
    lines.insert(last + 1, row)
    return "\n".join(lines) + "\n"


def hold_states(project: Project, record: HoldRecord, files=None) -> list:
    """Per open row of the record, in record order, {"baseline", "since", "closed", "tested", "scenarios"}
    (REQ-BSL-009, REQ-BSL-007): the current scenarios, in the living spec, of each requirement the archived
    baseline added or modified; one counts when a test names it or a row of the archived test-links.md
    names a test file still holding the linked name. Computed at each read, never written."""
    rows = [row for row in record.rows if row["status"] == "open"]
    if not rows:
        return []
    files = test_files(project) if files is None else files
    living = living_scenarios(project)
    states = []
    for row in rows:
        folder = project.archive / row["baseline"]
        try:
            text = strip_comments((folder / "spec.md").read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            text = None
        refs = []
        if text is not None:
            reqs, _ = parse_requirements(sections(text).get("Requirements", ""))
            refs = [f"{r.id}.{sid}" for r in reqs if r.tag in (None, "MODIFIED") and r.id in living
                    for sid in living[r.id]]
        links = read_links(folder, refs, files)[0] if text is not None else {}
        n, m, _ = baseline_count(refs, tested(refs, files), links)
        states.append({"baseline": row["baseline"], "since": row["since"],
                       "closed": text is not None and n == m, "tested": n, "scenarios": m})
    return states


def hold_gate(project: Project) -> None:
    """REQ-BSL-006: a feature change's plan gate refuses on an invalid record or an open hold not closed."""
    record = read_holds(project)
    if record.problem:  # REQ-BSL-006.N4: fail closed
        raise SddError(record.problem)
    waiting = [state["baseline"] for state in hold_states(project, record) if not state["closed"]]
    if waiting:
        raise SddError(f"plan approval refused: new work is on hold until the tests catch up with baseline "
                       f"{', '.join(waiting)} (sdd.py hold lift {waiting[0]} lifts it)")


def cmd_hold_lift(project: Project, args) -> int:
    """REQ-BSL-008: the operator lifts a baseline's open hold; only that row changes."""
    project.require_init()
    evidence = (args.evidence or "").strip()
    if not evidence:
        raise SddError("hold lift needs --evidence: the operator's words and where they were given")
    none = f"no open hold for {args.baseline}"
    record = read_holds(project)
    if record.problem:  # REQ-BSL-008.N6; no record has no row, so no open hold
        raise SddError(record.problem)
    row = next((r for r in record.rows if r["baseline"] == args.baseline and r["status"] == "open"), None)
    if row is None:
        raise SddError(none)
    path = project.root / HOLDS
    if not (writable(path) and writable(path.parent)):  # os.replace would succeed over a read-only file
        raise SddError(f"cannot write {HOLDS}")
    lines = path.read_bytes().decode("utf-8").splitlines(keepends=True)
    old = lines[row["line"]]
    ending = old[len(old.rstrip("\r\n")):]
    lines[row["line"]] = hold_row([row["baseline"], "lifted", row["since"], row["evidence"], today(),
                                   evidence]) + ending
    try:
        write_atomic(path, "".join(lines).encode("utf-8"))
    except OSError:
        raise SddError(f"cannot write {HOLDS}")
    print(f"hold on {args.baseline} lifted: new work may pass the plan gate")
    return 0


def writable(path: Path) -> bool:
    """os.access on the path, or on its nearest existing folder when it does not exist yet."""
    while not path.exists() and path != path.parent:
        path = path.parent
    return os.access(path, os.W_OK)


def approve_baseline(project: Project, path: Path, args, evidence: str) -> int:
    """REQ-BSL-005: a baseline's spec approval records the operator's test decision and archives it: every
    check first, then every text built in memory, then the writes, proposal.md last, then the move."""
    if args.ultra:  # REQ-APR-005.N8: right after the change is read, before every other check
        raise SddError("the spec approval of a baseline is the operator's own: it cannot be marked ultra")
    fm = read_front_matter(path.read_text())
    status, change_id, decision = fm.get("status"), path.parent.name, args.tests
    if fm.get("size", "mini") != "standard":
        raise SddError("mini changes have a single gate: sdd.py approve plan")
    if status not in ("draft", "clarifying"):
        raise SddError(f"change is '{status}': spec approval applies to a draft change")
    if decision is None:
        raise SddError("a baseline's spec approval needs the operator's test decision: "
                       "--tests hold or --tests proceed")
    if decision not in ("hold", "proceed"):
        raise SddError(f"--tests takes hold or proceed, not '{decision}'")
    require_intent_for_round(path, "spec")
    report = analyze(project, path, "spec")
    if not report.ok:
        print(report.render())
        raise SddError("spec approval refused: fix the check errors first")
    if report.open_questions:
        raise SddError(f"spec approval refused: {report.open_questions} open question(s) "
                       "must be answered first")
    if report.critic:
        raise SddError("spec approval refused: " + "; ".join(report.critic))
    destination = project.archive / change_id
    if destination.exists():  # REQ-BSL-005.N5: before anything is built
        raise SddError(f"specs/archive/{change_id} already exists; nothing was changed")
    current = read_holds(project) if decision == "hold" else None  # REQ-BSL-005.B3: proceed never reads it
    if current is not None and current.problem:
        raise SddError(current.problem)

    refs = refs_of(report.reqs)
    files = report.test_files if report.test_files is not None else test_files(project)
    found = tested(refs, files)
    links = read_links(path.parent, refs, files)[0]

    def coverage(prefixes):  # REQ-BSL-005: the capability's scenarios, counted as REQ-BSL-011 counts
        n, m, _ = baseline_count([ref for ref in refs if ref.split("-")[1] in prefixes], found, links)
        return [f"{m - n} of {m} scenarios have no test naming them; the operator chose to {decision}"] \
            if n < m else []

    pending, actions, gaps, lexicon, merged = merge_plan(project, path, "baseline: recorded as observed", coverage)
    holds, record = project.root / HOLDS, None
    if current is not None:
        record = holds_with(current.text, hold_row([change_id, "open", today(), evidence, "", ""]))
    main = with_approval(path.read_text(), "spec", f"{evidence} · tests: {decision}")
    main = set_front_matter(main, "status", "archived")
    main = set_front_matter(main, "spec_hash", spec_hash(change_text(path, main), main))

    lexicon_text = merged[0] if merged and (merged[1] or merged[2]) else None
    targets = [*pending, *([lexicon] if lexicon_text is not None else []), *([holds] if record is not None else []),
               path, path.parent, project.changes, project.archive, project.root / "specs"]
    blocked = next((target for target in targets if not writable(target)), None)
    if blocked is not None:  # REQ-BSL-005.N10: checked before the first write
        raise SddError(f"cannot write {blocked.relative_to(project.root)}")

    target = None
    try:
        for target, new_text in pending.items():
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(new_text)
        if lexicon_text is not None:
            target = lexicon
            with open(lexicon, "w", encoding="utf-8", newline="") as handle:
                handle.write(lexicon_text)
        if record is not None:
            target = holds
            write_atomic(holds, record)
        target = path
        path.write_text(main)
        target = destination
        project.archive.mkdir(parents=True, exist_ok=True)
        shutil.move(str(path.parent), str(destination))
    except OSError:
        raise SddError(f"cannot write {target.relative_to(project.root)}")
    if project.active() == change_id:
        project.set_active(None)
    print_merged(project, change_id, actions, gaps, merged)
    n, m, k = baseline_count(refs, found, links)
    print(f"tests: {n} of {m} scenarios have a test ({k} by link)")
    print(f"{change_id}: spec approved → archived (baseline; tests: {decision})")
    return 0


def cmd_advance(project: Project, args) -> int:
    project.require_init()
    path = project.current(args.change)
    text = path.read_text()
    status, size = read_front_matter(text).get("status"), read_front_matter(text).get("size", "mini")
    moves = TRANSITIONS.get(size, TRANSITIONS["mini"])
    target = args.status
    change_id = path.parent.name
    if status in TERMINAL:
        raise SddError(f"change is '{status}' and cannot move")
    if target == "abandoned":
        pass
    elif target == "blocked":
        if status == "blocked":
            raise SddError("change is already blocked")
        text = set_front_matter(text, "blocked_from", status)
    elif status == "blocked":
        back = read_front_matter(text).get("blocked_from", "draft")
        if target != back:
            raise SddError(f"change is blocked (it was '{back}'): it can only return to '{back}'")
        text = drop_front_matter(text, "blocked_from")
    elif size == "standard" and target == "verified":
        raise SddError("standard changes need the operator's results approval: sdd.py approve results")
    elif status == "verifying" and target == "verified" and run_in_ultra(text):  # REQ-APR-007
        raise SddError("this change ran in ultra: the operator approves the results (sdd.py approve results)")
    elif status in ("draft", "clarifying") and target not in moves.get(status, set()):
        gate = "spec approval first (sdd.py approve spec)" if size == "standard" \
            else "plan approval first (sdd approve)"
        raise SddError(f"change is '{status}': it needs {gate}")
    elif target not in moves.get(status, set()):
        allowed = ", ".join(sorted(moves.get(status, set()) | {"blocked", "abandoned"}))
        raise SddError(f"cannot go from '{status}' to '{target}' (allowed: {allowed})")
    if target == "designed" and not test_command(strip_comments(change_text(path))):
        raise SddError("design.md needs a 'Test command:' line before the change is designed")
    if target == "verified":
        defect_gate(project, change_id)
        report = analyze(project, path, "verify")
        if not report.ok:
            print(report.render())
            raise SddError("cannot mark verified: the verify check fails")
        problem = verdict_problem(change_text(path))
        if problem:
            raise SddError(f"cannot mark verified: {problem}")
    path.write_text(set_front_matter(text, "status", target))
    if target == "abandoned" and project.active() == path.parent.name:
        project.set_active(None)
    print(f"{path.parent.name}: {status} → {target}")
    return 0


def cmd_archive(project: Project, args) -> int:
    project.require_init()
    path = project.current(args.change)
    text = change_text(path)
    fm = read_front_matter(text)
    change_id = path.parent.name
    if fm.get("status") != "verified":
        raise SddError(f"archive needs a verified change (status is '{fm.get('status')}')")
    defect_gate(project, change_id=change_id)
    report = analyze(project, path, "verify")
    if not report.ok:
        print(report.render())
        raise SddError("archive refused: the verify check fails")
    destination = project.archive / change_id
    if destination.exists():
        raise SddError(f"specs/archive/{change_id} already exists; nothing was changed")
    pending, actions, gaps, lexicon, merged = merge_plan(project, path)

    for cap_path, new_text in pending.items():
        cap_path.parent.mkdir(parents=True, exist_ok=True)
        cap_path.write_text(new_text)
    if merged and (merged[1] or merged[2]):
        with open(lexicon, "w", encoding="utf-8", newline="") as handle:
            handle.write(merged[0])
    path.write_text(set_front_matter(path.read_text(), "status", "archived"))
    project.archive.mkdir(parents=True, exist_ok=True)
    shutil.move(str(path.parent), str(destination))
    if project.active() == change_id:
        project.set_active(None)
    print_merged(project, change_id, actions, gaps, merged)
    return 0


def print_merged(project: Project, change_id: str, actions: dict, gaps: list, merged) -> None:
    """archive's lines: each capability's actions, the lexicon, the carried gaps, the archive folder."""
    for cap_path, done in actions.items():
        print(f"{cap_path.relative_to(project.root)}: " + ", ".join(done))
    if merged and (merged[1] or merged[2]):
        print(f"{LEXICON}: " + "; ".join(f"{verb} {', '.join(names)}"
                                        for verb, names in (("added", merged[1]), ("changed", merged[2])) if names))
    if gaps:
        print(f"carried {len(gaps)} known gap(s) into the living spec")
    print(f"archived {change_id} → specs/archive/{change_id}")


def merge_plan(project: Project, path: Path, history_note: str = None, extra_gaps=None) -> tuple:
    """archive's merge, in memory: (pending {capability spec: new text}, actions {capability spec: [verbs]},
    the change's gaps, the lexicon path, merge_lexicon's result or None). Nothing is written, so a failure
    changes nothing. `history_note` follows the date in the history line; `extra_gaps(prefixes)` gives more
    gap texts for the capability spec holding those prefixes (REQ-BSL-005)."""
    text = change_text(path)
    fm = read_front_matter(text)
    change_id = path.parent.name
    # Build every capability's new text in memory first, so a failure changes nothing.
    declared = parse_capabilities(fm.get("capabilities", ""))
    registry = project.registry()
    secs = sections(strip_comments(text))
    reqs, _ = parse_requirements(secs.get("Requirements", ""))
    pending, actions, touched = {}, {}, {}
    for req in reqs:
        info = registry.get(req.prefix)
        if info is None:
            name = declared[req.prefix]
            info = registry[req.prefix] = {"name": name, "reqs": set(),
                                           "path": project.capabilities / name / "spec.md"}
        cap_path = info["path"]
        touched[req.prefix] = (info["name"], cap_path)  # removed requirements touch too
        if cap_path not in pending:
            pending[cap_path] = (cap_path.read_text() if cap_path.exists()
                                 else render("capability-spec.md", name=info["name"], prefix=req.prefix))
        head, blocks = split_capability(pending[cap_path])
        if req.tag == "REMOVED":
            blocks.pop(req.id, None)
        else:
            blocks[req.id] = req.block(drop_tag=True)
        pending[cap_path] = join_capability(head, blocks)
        verb = {"MODIFIED": "modified", "REMOVED": "removed"}.get(req.tag, "added")
        actions.setdefault(cap_path, []).append(f"{verb} {req.id}")

    # Known gaps and the change history travel with the requirements.
    gaps = [re.sub(r"^\s*[-*]\s+", "", line).strip()
            for line in secs.get("Known gaps", "").splitlines() if re.match(r"^\s*[-*]\s+\S", line)]
    gaps = [g for g in gaps if g.lower().rstrip(".") != "none"]
    routed = [route_gap(g, touched) for g in gaps]
    for cap_path, done in actions.items():  # per file: one spec may hold several prefixes
        prefixes = {prefix for prefix, (_, path) in touched.items() if path == cap_path}
        head, blocks = split_capability(pending[cap_path])
        head = insert_in_section(head, "Known gaps",
                                 [f"- {text} ({change_id})" for text, to in routed if prefixes & to]
                                 + [f"- {text} ({change_id})" for text in (extra_gaps(prefixes) if extra_gaps else [])])
        note = f", {history_note}" if history_note else ""
        head = insert_in_section(head, "Change history",
                                 [f"- {change_id} — {fm.get('title', '')} ({today()}{note}): {', '.join(done)}"])
        pending[cap_path] = join_capability(head, blocks)

    # The change's terms go into the lexicon (REQ-LEX-003); the verify check has validated both.
    lexicon, merged = project.root / LEXICON, None
    terms = change_terms(path)
    if terms:
        current = LEXICON_SKELETON
        if lexicon.exists():
            with open(lexicon, encoding="utf-8", newline="") as handle:  # line endings kept (FM28)
                current = handle.read()
        merged = merge_lexicon(current, terms)

    return pending, actions, gaps, lexicon, merged


GAP_TAG = re.compile(r"^(.*\S) \(([a-z0-9-]+(?:, ?[a-z0-9-]+)*)\)(\.?)$")


def route_gap(gap: str, touched: dict) -> tuple:
    """(text, prefixes) of the touched capabilities a known gap is written into.

    A trailing "(name, name)" tag naming touched capabilities wins and is removed (a final
    period stays); else the touched capabilities whose requirement IDs the gap names; else all."""
    tag = GAP_TAG.match(gap)
    if tag:
        names = {n.strip() for n in tag.group(2).split(",")}
        by_name = {name: prefix for prefix, (name, _) in touched.items()}
        if names <= set(by_name):
            return tag.group(1) + tag.group(3), {by_name[n] for n in names}
    named = {m for m in re.findall(r"REQ-([A-Z][A-Z0-9]{1,5})-\d{3,}", gap) if m in touched}
    return gap, named or set(touched)


def insert_in_section(head: str, name: str, new_lines: list) -> str:
    """Append lines at the end of '## name' in a capability header (created before Requirements)."""
    if not new_lines:
        return head
    lines = head.splitlines()
    if f"## {name}" not in lines:
        at = lines.index("## Requirements") if "## Requirements" in lines else len(lines)
        lines[at:at] = [f"## {name}", ""]
    start = lines.index(f"## {name}")
    end = start + 1
    while end < len(lines) and not lines[end].startswith("## "):
        end += 1
    insert_at = end
    while insert_at > start + 1 and not lines[insert_at - 1].strip():
        insert_at -= 1
    lines[insert_at:insert_at] = new_lines
    if insert_at + len(new_lines) < len(lines) and lines[insert_at + len(new_lines)].strip():
        lines.insert(insert_at + len(new_lines), "")
    return "\n".join(lines)


def split_capability(text: str) -> tuple:
    """Split a capability spec into its header and {REQ id: block text}."""
    lines = text.splitlines()
    head, blocks, current = [], {}, None
    for line in lines:
        match = REQ_HEAD.match(line)
        if match:
            current = match.group(1)
            blocks[current] = [line]
        elif current and (line.startswith("## ") or line.startswith("### ")):
            current = None
            head.append(line)
        elif current:
            blocks[current].append(line)
        else:
            head.append(line)
    return "\n".join(head), {k: "\n".join(v).rstrip() for k, v in blocks.items()}


def join_capability(head: str, blocks: dict) -> str:
    def number(rid):
        return int(rid.rsplit("-", 1)[1])
    ordered = [blocks[k] for k in sorted(blocks, key=number)]
    return head.rstrip() + "\n\n" + "\n\n".join(ordered) + "\n" if ordered else head.rstrip() + "\n"


def append_to_section(text: str, name: str, new_lines: list, before=("Amendments", "Approvals")) -> str:
    """Append lines at the end of '## name'; create the section (before `before`) if missing."""
    lines = text.rstrip("\n").splitlines()
    if f"## {name}" not in lines:
        at = next((i for i, l in enumerate(lines) if l in [f"## {b}" for b in before]), len(lines))
        lines[at:at] = [f"## {name}", ""]
    start = lines.index(f"## {name}")
    end = start + 1
    while end < len(lines) and not lines[end].startswith("## "):
        end += 1
    while end > start + 1 and not lines[end - 1].strip():
        end -= 1
    lines[end:end] = [""] + new_lines
    return "\n".join(lines) + "\n"


def cmd_round(project: Project, args) -> int:
    project.require_init()
    path = project.current(args.change)
    fm = read_front_matter(path.read_text())
    if fm.get("status") not in ("draft", "clarifying"):
        raise SddError(f"change is '{fm.get('status')}': Critic rounds happen before the gate; "
                       "after approval, spec changes go through sdd amend")
    secs = sections(strip_comments(change_text(path)))
    reqs, _ = parse_requirements(secs.get("Requirements", ""))
    current = [r.id for r in reqs if r.tag != "REMOVED"]
    if not current:
        raise SddError("no requirements to review yet: write them first (sdd specify)")
    rounds = parse_rounds(secs.get("Clarifications", ""))
    number = max([r["number"] for r in rounds] or [0]) + 1
    mode = f"subagent ({args.subagent})" if args.subagent else \
        "fresh session" if args.fresh else "same session"
    block = [f"### Round {number} — {today()} · Critic: {mode}", "",
             "| REQ | Verdict | Notes |", "| --- | --- | --- |"]
    block += [f"| {rid} | ? | |" for rid in current]
    block += ["", "<!-- Findings: - F1 [type] REQ-…: <problem> → fixed: … | accepted: … | "
              "rejected: <reason> | Q1", "Questions (substantive only, any number): - Q1 <question> A) … B) … — "
              "recommended: …", "  - Answer: pending -->"]
    target = path.parent / "clarifications.md" if path.name == "proposal.md" else path
    if not target.exists():
        target.write_text(render("change/clarifications.md"))
    target.write_text(append_to_section(target.read_text(), "Clarifications", block))
    if fm.get("size") == "standard" and fm.get("status") == "draft":
        path.write_text(set_front_matter(path.read_text(), "status", "clarifying"))
    print(f"added Round {number} ({mode}) to {target.relative_to(project.root)}: give each "
          "requirement a verdict (ok or issues), then findings and the substantive questions")
    return 0


# ---------------------------------------------------------------- scripted evidence (replay, mutate)

def test_one(clean_text: str) -> str:
    """The design's per-test command template; refuses when there is none."""
    match = re.search(r"^\s*[-*]\s*Test one\s*:[ \t]*(.*)$", clean_text, re.M)
    template = match.group(1).strip().strip("`").strip() if match else ""
    if not template:
        raise SddError('no "Test one:" line in the design: add one, e.g. '
                       '"- Test one: `python3 -m unittest {name}`"')
    return template


def expand(template: str, test_line: str):
    """The command for one test, or None when the template needs '::' and the line has none."""
    file, sep, name = test_line.partition("::")
    if not sep and ("{file}" in template or "{name}" in template):
        return None
    values = {"{test}": test_line, "{file}": file, "{name}": name}
    argv = []
    for token in shlex.split(template):
        for key, value in values.items():
            token = token.replace(key, value)
        argv.append(token)
    return argv


def run_test(argv: list, cwd: Path) -> bool:
    """Exit code 0 is a pass; anything else, or a runner that can't start, is a failure."""
    try:
        result = subprocess.run(argv, cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        return False
    return result.returncode == 0


@contextlib.contextmanager
def scratch(kind: str):
    folder = Path(tempfile.mkdtemp(prefix=f"sdd-{kind}-"))
    try:
        yield folder
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def require_git(project: Project, command: str):
    try:
        inside = subprocess.run(["git", "rev-parse", "--is-inside-work-tree"], cwd=project.root,
                                capture_output=True, text=True)
    except OSError:
        inside = None
    if inside is None or inside.returncode != 0 or inside.stdout.strip() != "true":
        raise SddError(f"{command} needs a git repository (git must be installed and the project "
                       "under version control)")


def git_output(project: Project, *args) -> str:
    return subprocess.run(["git", *args], cwd=project.root, capture_output=True, text=True,
                          check=True).stdout


def base_copy(project: Project, rev: str, folder: Path) -> Path:
    """Extract the base revision into folder; return the project root inside it."""
    prefix = git_output(project, "rev-parse", "--show-prefix").strip()
    archive = subprocess.run(["git", "archive", "--format=tar", rev], cwd=project.root,
                             capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        if hasattr(tarfile, "data_filter"):  # Python 3.12+, and patched earlier releases
            tar.extractall(folder, filter="data")
        else:
            tar.extractall(folder)
    return folder / prefix


def listed_files(project: Project) -> list:
    """Tracked and untracked, not ignored, files that exist, relative to the project root."""
    out = git_output(project, "ls-files", "--cached", "--others", "--exclude-standard")
    return [rel for rel in out.splitlines() if rel and (project.root / rel).is_file()]


def overlay_tests(project: Project, target: Path):
    """Lay every current test file (outside specs/) over a copy of another revision."""
    for rel in listed_files(project):
        if is_test_path(rel) and Path(rel).parts[0] != "specs":
            (target / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(project.root / rel, target / rel)


def cmd_replay(project: Project, args) -> int:
    project.require_init()
    path = project.current(args.change)
    clean = strip_comments(change_text(path))
    template = test_one(clean)
    require_git(project, "replay")
    known = subprocess.run(["git", "rev-parse", "--verify", "--quiet", f"{args.base}^{{commit}}"],
                           cwd=project.root, capture_output=True)
    if known.returncode != 0:
        raise SddError(f"unknown base revision '{args.base}'")
    tasks, _ = parse_tasks(sections(clean).get("Tasks", ""))
    mismatches, earlier = 0, set()
    with scratch("replay") as folder:
        base_root = base_copy(project, args.base, folder)
        overlay_tests(project, base_root)
        for task in tasks:
            depends = re.search(r"\(after (T\d+)\)", task["red"])
            depends = depends.group(1) if depends and depends.group(1) in earlier else None
            earlier.add(task["id"])
            if not task["done"]:
                print(f"{task['id']} skipped (not ticked)")
                continue
            if not evidence_present(task["test"]):
                mismatches += 1
                print(f"{task['id']} mismatch: no test to run")
                continue
            argv = expand(template, task["test"])
            if argv is None:
                mismatches += 1
                print(f'{task["id"]} mismatch: the test line has no "::"')
                continue
            print(f"run: {' '.join(shlex.quote(a) for a in argv)}")
            if depends:
                if run_test(argv, project.root):
                    print(f"{task['id']} confirmed now (depends on {depends})")
                else:
                    mismatches += 1
                    print(f"{task['id']} mismatch: the test fails now")
                continue
            at_base, now = run_test(argv, base_root), run_test(argv, project.root)
            claims_red = not task["red"].lower().startswith("pre-existing")
            if not now:
                problem = "the test fails now"
            elif claims_red and at_base:
                problem = "red claimed, but the test passes at the base"
            elif not claims_red and not at_base:
                problem = "pre-existing claimed, but the test fails at the base"
            else:
                problem = None
            if problem:
                mismatches += 1
                print(f"{task['id']} mismatch: {problem}")
            else:
                print(f"{task['id']} confirmed")
    ticked = sum(1 for task in tasks if task["done"])
    if not ticked:
        print("nothing to replay: no ticked task")
    else:
        print(f"replay: {ticked - mismatches} confirmed, {mismatches} mismatch, "
              f"{len(tasks) - ticked} skipped")
    return 1 if mismatches else 0


def tree_copy(project: Project, target: Path):
    for rel in listed_files(project):
        (target / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(project.root / rel, target / rel)


def run_mutation(project: Project, m: dict, tasks: list, template: str) -> str:
    """'caught', 'survived' or 'invalid: <why>' for one planned mutation."""
    if m.get("find") is None or m.get("replace") is None:
        return "invalid: the entry is incomplete (run sdd check)"
    tests = [task["test"] for task in tasks
             if m["scenario"] in task["refs"] and evidence_present(task["test"])]
    if not tests:
        return "invalid: no test to run"
    commands = [expand(template, test) for test in tests]
    if None in commands:
        return 'invalid: the test line has no "::"'
    if not m["file"] or unsafe_path(m["file"]):
        return "invalid: the file is missing or outside the project"
    if not (project.root / m["file"]).is_file():
        return "invalid: the file doesn't exist"
    occurrences = (project.root / m["file"]).read_text().count(m["find"])
    if occurrences == 0:
        return "invalid: the find text is not in the file"
    if occurrences > 1:
        return f"invalid: the find text occurs {occurrences} times"
    with scratch("mutate") as folder:
        tree_copy(project, folder)
        if not all(run_test(argv, folder) for argv in commands):
            return "invalid: the test fails without the mutation"
        target = (folder / m["file"]).resolve()
        if folder.resolve() not in target.parents:
            return "invalid: the file is missing or outside the project"
        target.write_text(target.read_text().replace(m["find"], m["replace"], 1))
        after = [run_test(argv, folder) for argv in commands]
    return "survived" if all(after) else "caught"


def cmd_mutate(project: Project, args) -> int:
    project.require_init()
    clean = strip_comments(change_text(project.current(args.change)))
    secs = sections(clean)
    mutations = parse_mutations(secs.get("Mutations", ""))
    if not mutations:
        print("no mutations are planned: nothing to run")
        return 0
    template = test_one(clean)
    require_git(project, "mutate")
    tasks, _ = parse_tasks(secs.get("Tasks", ""))
    failed = 0
    for m in mutations:
        result = run_mutation(project, m, tasks, template)
        failed += result != "caught"
        print(f"{m['id']} {result}")
    print(f"mutate: {len(mutations) - failed} caught, {failed} survived or invalid")
    return 1 if failed else 0


def cmd_next_req(project: Project, args) -> int:
    project.require_init()
    if not PREFIX.match(args.prefix):
        raise SddError(f"prefix '{args.prefix}' must be 2–6 uppercase letters/digits")
    highest = 0
    for path in project.specs.rglob("*.md"):
        for match in REQ_TOKEN.finditer(strip_comments(path.read_text())):
            if match.group(1) == args.prefix:
                highest = max(highest, int(match.group(2)))
    print(f"REQ-{args.prefix}-{highest + 1:03d}")
    return 0


def cmd_use(project: Project, args) -> int:
    project.require_init()
    project.change_path(args.change_id)
    project.set_active(args.change_id)
    print(f"active change: {args.change_id}")
    return 0


# ---------------------------------------------------------------- test

def task_argv(one: str, task: dict) -> tuple:
    """("none", None) without a test line, ("no-colons", None) when the command needs '::' and
    the line has none, else ("ok", the words of the Test one command filled from the line)."""
    line = task["test"]
    if not evidence_present(line):
        return "none", None
    argv = expand(one, line)
    return ("ok", argv) if argv is not None else ("no-colons", None)


def component_command(template: str, prefix: str) -> str:
    return template.replace("{prefix}", prefix)


JUNIT_OUTCOMES = {"failure": "failed", "error": "error", "skipped": "skipped"}


def write_atomic(path: Path, text: str | bytes, *, before_replace=None):
    """Write the whole file or nothing: a temporary file in the same folder, then os.replace.
    Bytes are written as given (binary mode)."""
    fd, tmp = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        if isinstance(text, bytes):
            handle = os.fdopen(fd, "wb")
        else:
            handle = os.fdopen(fd, "w", encoding="utf-8", newline="")
        with handle:
            handle.write(text)
        try:
            mode = os.stat(path).st_mode & 0o7777  # an existing file keeps its mode
        except OSError:
            umask = os.umask(0)  # a new file gets the umask default, not mkstemp's 0600
            os.umask(umask)
            mode = 0o666 & ~umask
        os.chmod(tmp, mode)
        replacement = None
        if before_replace is not None:
            replacement = os.stat(tmp)
            before_replace()
        os.replace(tmp, path)
        return replacement
    except BaseException:
        with contextlib.suppress(OSError):
            os.unlink(tmp)
        raise


def step_command(design: str, tasks: list, step: str) -> tuple:
    """The step's command as printed, and the words it runs as."""
    if step == "full":
        command = design_line(design, "Test command")
        return command, shlex.split(command)
    component = re.match(r"^component (\S+)$", step)
    if component:
        command = component_command(design_line(design, "Test component"), component.group(1))
        return command, shlex.split(command)
    if re.match(r"^T\d+$", step):
        _, argv = task_argv(design_line(design, "Test one"), {t["id"]: t for t in tasks}[step])
        return shlex.join(argv), argv
    raise SddError(f'"{step}" is not a step test takes: use T<n>, component <PREFIX> or full')


def read_junit(path: Path):
    """Each testcase of the JUnit report as {name, outcome, lines}, in document order; None
    when there is no report to read."""
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError):
        return None
    if root.tag not in ("testsuites", "testsuite"):
        return None
    tests = []
    for case in root.iter("testcase"):
        outcome, lines = "passed", []
        for child in case:
            if child.tag in JUNIT_OUTCOMES:
                outcome = JUNIT_OUTCOMES[child.tag]
                text = (child.get("message") or "") + "\n" + (child.text or "")
                lines = [line.rstrip() for line in text.splitlines() if line.strip()][:5]
                break
        classname = case.get("classname")
        tests.append({"name": f"{classname}.{case.get('name')}" if classname else case.get("name"),
                      "outcome": outcome, "lines": lines})
    return tests


def run_step(project: Project, step: str, command: str, argv: list, report: str) -> dict:
    """Run the step's words with no shell from the project folder, then write the log."""
    if report:
        with contextlib.suppress(FileNotFoundError):
            (project.root / report).unlink()
    started = time.monotonic()
    try:
        proc = subprocess.Popen(argv, cwd=project.root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    except OSError as exc:
        raise SddError(f'cannot start "{argv[0]}": {exc.strerror or exc}')
    out, _ = proc.communicate()
    seconds = time.monotonic() - started
    output = out.decode("utf-8", errors="replace")
    return {"step": step, "command": command, "exit": proc.returncode, "seconds": seconds,
            "tests": read_junit(project.root / report) if report else None,
            "tail": output.splitlines()[-20:], "write_error": write_log(project, output)}


def write_log(project: Project, log: str):
    """specs/.sdd/runs/last-run.log, replacing the previous one, and a .gitignore holding only *.
    None when both are written, else (path, reason) of the file that could not be."""
    folder = project.specs / ".sdd" / "runs"
    failing = "specs/.sdd/runs"
    try:
        folder.mkdir(parents=True, exist_ok=True)
        failing = "specs/.sdd/runs/last-run.log"
        write_atomic(folder / "last-run.log", log)
        failing = "specs/.sdd/runs/.gitignore"
        ignore = folder / ".gitignore"
        try:
            current = ignore.read_text(encoding="utf-8")
        except OSError:
            current = None
        if current != "*\n":
            write_atomic(ignore, "*\n")
    except OSError as exc:
        return failing, exc.strerror or str(exc)
    return None


def log_line(record: dict) -> list:
    """The log line of the report, none when the log could not be written."""
    return [] if record["write_error"] else ["log: specs/.sdd/runs/last-run.log"]


def report_lines(record: dict) -> tuple:
    """The report of a run, and the exit code: 1 when a test failed or errored, or the command
    failed with no failure in the report."""
    if record["tests"] is None:
        return [f"test {record['step']}: {record['command']}",
                f"result: exit {record['exit']}, no test report: each test's outcome is unknown",
                *[f"  {line}" for line in record["tail"]],
                *log_line(record)], 1 if record["exit"] != 0 or record["write_error"] else 0
    tests = record["tests"] or []
    count = {kind: sum(t["outcome"] == kind for t in tests) for kind in ("passed", "failed", "error", "skipped")}
    lines = [f"test {record['step']}: {record['command']}",
             f"result: {count['passed']} passed, {count['failed']} failed, {count['error']} errors, "
             f"{count['skipped']} skipped ({len(tests)} tests) in {record['seconds']:.1f}s"]
    bad = [t for t in tests if t["outcome"] in ("failed", "error")]
    for test in bad:
        lines.append(f"{test['outcome']}: {test['name']}")
        lines += [f"  {line}" for line in test["lines"]] or ["  (no message)"]
    silent = record["exit"] != 0 and not bad
    if silent:
        lines.append(f"warning: the command exited {record['exit']} but the report shows no failure")
    lines += log_line(record)
    return lines, 1 if bad or silent or record["write_error"] else 0


def cmd_test(project: Project, args) -> int:
    project.require_init()
    path = project.current(args.change)
    _, tasks = change_plan(path)
    design = design_text(path)
    step = " ".join(args.step)
    refuse_status(path)
    refuse_step_form(step)
    refuse_step_kind(path, tasks, step)
    refuse_step_lines(project, tasks, design, step)
    command, argv = step_command(design, tasks, step)
    record = run_step(project, step, command, argv, design_line(design, "Test report"))
    lines, code = report_lines(record)
    for line in lines:
        print(line)
    if record["write_error"]:
        path, reason = record["write_error"]
        print(f"error: cannot write {path}: {reason}", file=sys.stderr)
    return code


STEP_FORM = re.compile(r"^(T\d+|component \S+|full)$")


def refuse_step_form(step: str):
    if not STEP_FORM.match(step):
        raise SddError(f'"{step}" is not a step test takes: use T<n>, component <PREFIX> or full')


def refuse_step_kind(path: Path, tasks: list, step: str):
    """An unknown task or prefix: before anything is run."""
    if re.match(r"^T\d+$", step) and step not in {t["id"] for t in tasks}:
        raise SddError(f"{step} is not a task of the plan")
    if step.startswith("component "):
        declared = list(parse_capabilities(read_front_matter(path.read_text()).get("capabilities", "")))
        if step[10:] not in declared:
            raise SddError(f"{step[10:]} is not a prefix of this change: it declares {', '.join(declared) or 'none'}")


def refuse_report_path(project: Project, rel: str):
    """The Test report path must be inside the project, a file git does not track."""
    if rel.replace("\\", "/").startswith("/") or re.match(r"^[A-Za-z]:", rel):
        raise SddError(f'the "Test report:" path is absolute: {rel}')
    root = project.root.resolve()
    target = (root / rel).resolve()
    if target != root and root not in target.parents:
        raise SddError(f'the "Test report:" path leads outside the project: {rel}')
    try:
        tracked = subprocess.run(["git", "ls-files", "-z", "--", rel], cwd=project.root,
                                 capture_output=True, text=True)
    except OSError:
        tracked = None
    if tracked is not None and tracked.returncode == 0 and tracked.stdout.strip("\0"):
        raise SddError(f'the "Test report:" path is a file git tracks ({rel}): git tracks {rel}, '
                       "and a run deletes the report first")
    if target.is_dir():
        raise SddError(f'the "Test report:" path names a folder: {rel}')


def refuse_step_lines(project: Project, tasks: list, design: str, step: str):
    """The step's design line missing, empty or unclosed; the Test report path; then a task
    step's test line: before anything is run."""
    key = "Test one" if re.match(r"^T\d+$", step) else "Test component" if step.startswith("component ") \
        else "Test command"
    given = design_line(design, key)
    if not given:
        raise SddError(f'test needs a "{key}:" line in the design, and it is missing or empty')
    try:
        shlex.split(given)
    except ValueError:
        raise SddError(f'the "{key}:" command has a quote that is not closed: {given}')
    if design_line(design, "Test report"):
        refuse_report_path(project, design_line(design, "Test report"))
    if key == "Test one":
        kind, _ = task_argv(design_line(design, key), {t["id"]: t for t in tasks}[step])
        if kind == "none":
            raise SddError(f"{step} has no test line: write its test as path::name")
        if kind == "no-colons":
            raise SddError(f'{step}\'s test line has no "::", and Test one: uses {{file}} or {{name}}')


TEST_STATUSES = ("planned", "implementing", "verifying")


def refuse_status(path: Path):
    """test runs a change at planned, implementing or verifying."""
    status = read_front_matter(path.read_text()).get("status", "?")
    if status not in TEST_STATUSES:
        raise SddError(f"test needs a change at {', '.join(TEST_STATUSES)}: {path.parent.name} is at {status}")


# ---------------------------------------------------------------- sort-failures

def change_plan(path: Path) -> tuple:
    """The change's scenario refs (its non-removed requirements) and its tasks, in plan order."""
    secs = sections(strip_comments(change_text(path)))
    reqs, _ = parse_requirements(secs.get("Requirements", ""))
    refs = [f"{r.id}.{s['id']}" for r in reqs if r.tag != "REMOVED" for s in r.scenarios]
    tasks, _ = parse_tasks(secs.get("Tasks", ""))
    return refs, tasks


def read_names(file) -> list[str]:
    """The test names in the file, one per line: blank lines skipped, spaces trimmed, first of duplicates kept."""
    try:
        lines = Path(file).read_text().splitlines()
    except (OSError, UnicodeDecodeError) as exc:
        raise SddError(f"cannot read {file}: {exc.strerror if isinstance(exc, OSError) else exc}")
    return list(dict.fromkeys(line.strip() for line in lines if line.strip()))  # file order, first kept


def cmd_sort_failures(project: Project, args) -> int:
    project.require_init()
    path = project.current(args.change)
    names = read_names(args.file)
    passed = set(read_names(args.passed_before)) if args.passed_before is not None else set()
    refs, tasks = change_plan(path)
    lines, counts = sort_lines(names, passed, refs, tasks)
    for line in lines:
        print(line)
    if args.passed_before is not None and not passed:
        print(f"warning: {args.passed_before} names no test that passed before the run")
    print(sorted_line(counts))
    return 1 if counts["regression"] else 0


def sort_lines(names: list, passed: set, refs: list, tasks: list) -> tuple:
    """One `<kind>: <name> (<detail>)` line per name, and the count of each kind."""
    counts = {"regression": 0, "expected": 0, "outside": 0}
    lines = []
    for name in names:
        found = sorted((m.start(), ref) for ref in refs for m in [scenario_pattern(ref).search(name)] if m)
        ids = [ref for _, ref in found]
        ticked = [(ref, t) for ref in ids for t in tasks if t["done"] and ref in t["refs"]]
        if not found:
            kind, detail = "outside", ""
        elif ticked:
            ref, task = ticked[0]
            kind, detail = "regression", f"{ref}, {task['id']} done"
        else:
            planners = [t["id"] + " not done" for t in tasks if ids[0] in t["refs"]]
            kind, detail = "expected", f"{ids[0]}, {planners[0] if planners else 'no task'}"
        if name in passed:
            kind = "regression"
            detail = detail + ", passed before the run" if detail else "passed before the run"
        counts[kind] += 1
        lines.append(f"{kind}: {name} ({detail})" if detail else f"{kind}: {name}")
    return lines, counts


def sorted_line(counts: dict) -> str:
    return (f"sorted: {counts['regression']} regression, {counts['expected']} expected, "
            f"{counts['outside']} outside the change")


# ---------------------------------------------------------------- defect log

DEFECT_COLUMNS = ["ID", "Status", "Severity", "Decision", "Capability", "Change", "Test", "Evidence",
                  "Close evidence"]
DEFECT_HEADER = "| " + " | ".join(DEFECT_COLUMNS) + " |"
DEFECT_SEPARATOR = "| --- " * len(DEFECT_COLUMNS) + "|"
DEFECT_STATUSES = ["open", "closed"]
DEFECT_SEVERITIES = ["critical", "major", "minor"]
DEFECT_DECISIONS = ["fix-now", "later", "wont-fix"]
NAME_REQ = re.compile(r"REQ[-_]([A-Z][A-Z0-9]{1,5})[-_]\d+", re.I)


def defect_row(cells: list) -> str:
    """A row as written: '| ' + cells joined by ' | ' + ' |' (an empty cell is two spaces, a | is \\|)."""
    return "| " + " | ".join(cell.replace("|", "\\|") for cell in cells) + " |"


class DefectLog:
    """specs/defects.md as written: its text, its lines, its rows (with line numbers) and the first problem."""

    def __init__(self, path: Path):
        self.path = path
        self.exists = path.exists()
        self.text = path.read_text() if self.exists else ""
        self.lines = self.text.splitlines()
        self.rows, self.problem = [], None
        # comments blanked to as many newlines, so that line numbers stay true
        view = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), self.text, flags=re.S)
        self.table = [(number, line) for number, line in enumerate(view.splitlines(), 1) if line.startswith("|")]
        for number, line in self.table[:1]:
            if table_cells(line) != DEFECT_COLUMNS:  # table_cells trims each cell
                self.problem = f"specs/defects.md line {number}: the header must be the cells " + \
                    ", ".join(DEFECT_COLUMNS)
                return
        if len(self.table) == 1:
            self.problem = f"specs/defects.md line {self.table[0][0]}: the header has no separator row after it"
            return
        for number, line in self.table[1:2]:
            if not all(re.fullmatch(r":?-+:?", cell) for cell in table_cells(line)):
                self.problem = f"specs/defects.md line {number}: the second table line must be a separator row"
                return
        for number, line in self.table[2:]:
            cells = table_cells(line)
            padded = cells + [""] * (len(DEFECT_COLUMNS) - len(cells))
            row = {"line": number, "cells": cells, "id": padded[0], "status": padded[1],
                   "severity": padded[2], "decision": padded[3], "test": padded[6]}
            problem = self.row_problem(row)
            first = [r["line"] for r in self.rows if r["id"] == row["id"]]
            if not problem and first:
                problem = f"{row['id']} is repeated (first on line {first[0]})"
            if problem:
                self.problem = f"specs/defects.md line {number}: {problem}"
                break
            self.rows.append(row)

    @staticmethod
    def row_problem(row: dict) -> str:
        """What is wrong with a row ("" when it is valid)."""
        if len(row["cells"]) != len(DEFECT_COLUMNS):
            return f"a row needs {len(DEFECT_COLUMNS)} cells, found {len(row['cells'])}"
        if not re.fullmatch(r"D\d+", row["id"]):
            return f'the ID "{row["id"]}" is not D<n>'
        for name, allowed in (("status", DEFECT_STATUSES), ("severity", DEFECT_SEVERITIES),
                              ("decision", ["undecided"] + DEFECT_DECISIONS)):
            if row[name] not in allowed:
                return f'{name} "{row[name]}" is not {", ".join(allowed[:-1])} or {allowed[-1]}'
        return ""


def read_defect_log(project: Project) -> DefectLog:
    return DefectLog(project.specs / "defects.md")


def blocking_defects(log: DefectLog, change_id: str) -> list:
    """The REQ-DEF-007 line of each blocking defect of the change, in the log's order."""
    return [f"{r['id']} ({r['severity']}, {r['decision']}) is open: close it, or decide later or wont-fix, first"
            for r in log.rows if r["cells"][5] == change_id and r["status"] == "open"
            and r["severity"] in ("critical", "major") and r["decision"] in ("undecided", "fix-now")]


def defect_gate(project: Project, change_id: str) -> None:
    """Refuse a verify gate while the change has a blocking defect (REQ-DEF-007) or the log is invalid
    (REQ-DEF-008); writes nothing."""
    log = read_defect_log(project)
    if log.problem:  # REQ-DEF-008: the gate can't show that nothing blocks
        raise SddError(log.problem)
    blocking = blocking_defects(log, change_id)
    if blocking:
        raise SddError("\n".join(blocking))


def defect_counts(log: DefectLog):
    """The open defects, how many critical and how many undecided; None for an invalid log (REQ-DEF-004)."""
    if log.problem:
        return None
    open_rows = [r for r in log.rows if r["status"] == "open"]
    return {"open": len(open_rows), "critical": sum(r["severity"] == "critical" for r in open_rows),
            "undecided": sum(r["decision"] == "undecided" for r in open_rows)}


def defect_line(counts) -> str:
    """The text line for the open defects ("" when there are none)."""
    if not counts or not counts["open"]:
        return ""
    return f"open defects: {counts['open']} ({counts['critical']} critical, {counts['undecided']} undecided)"


def defect_capability(test: str) -> str:
    """The first requirement prefix the test name carries, in capitals."""
    match = NAME_REQ.search(test)
    if not match:
        raise SddError("the test name carries no requirement ID: name the capability with --capability <PREFIX>")
    return match.group(1).upper()


def cmd_defect_add(project: Project, args) -> int:
    project.require_init()
    path = project.current(args.change)
    change_id = path.parent.name
    if not args.test.strip():
        raise SddError("the test name is empty")
    capability = args.capability or defect_capability(args.test)
    declared = parse_capabilities(read_front_matter(path.read_text()).get("capabilities", ""))
    if capability not in project.registry() and capability not in declared:
        raise SddError(f'capability "{capability}" is not a prefix of the living spec or of {change_id}')
    log = read_defect_log(project)
    if log.problem:  # an invalid log is never appended to
        raise SddError(log.problem)
    for r in log.rows:
        if r["test"] == args.test and r["status"] == "open":
            raise SddError(f"{args.test} already has an open defect: {r['id']}")
    number = 1 + max([int(r["id"][1:]) for r in log.rows if re.fullmatch(r"D\d+", r["id"])] or [0])
    row = defect_row([f"D{number}", "open", args.severity, "undecided", capability, change_id, args.test, "", ""])
    table = f"{DEFECT_HEADER}\n{DEFECT_SEPARATOR}\n{row}\n"
    ending = "" if log.text.endswith("\n") else "\n"
    if not log.text.strip():
        log.path.write_text(f"# Defects\n\n{table}")
    else:  # append: the lines already written stay as they are
        with log.path.open("a") as handle:
            handle.write(ending + (row + "\n" if log.table else "\n" + table))
    print(f"D{number} added ({args.severity}, {capability})")
    return 0


def set_cells(line: str, changes: dict) -> str:
    """The row line with cell index → value written as ' value ' (a | as \\|) where the cell's value
    differs; every other segment stays as written."""
    parts = re.split(r"(?<!\\)\|", line)
    for index, value in changes.items():
        if parts[1 + index].strip().replace("\\|", "|") != value:
            escaped = value.replace("|", "\\|")
            parts[1 + index] = f" {escaped} "
    return "|".join(parts)


def one_line(text: str) -> str:
    """Evidence as one cell: line breaks become spaces, surrounding spaces are removed."""
    return re.sub(r"\r\n|\r|\n", " ", text).strip()


def defect_lookup(project: Project, defect_id: str):
    """The log and the row a decide or close names (REQ-DEF-002, REQ-DEF-003)."""
    if not re.fullmatch(r"D\d+", defect_id):
        raise SddError(f'"{defect_id}" is not a defect ID: write D<n>')
    log = read_defect_log(project)
    if not log.exists:
        raise SddError("no defect is logged (specs/defects.md does not exist)")
    if log.problem:  # an invalid log is never rewritten
        raise SddError(log.problem)
    for row in log.rows:
        if row["id"] == defect_id:
            return log, row
    raise SddError(f"no defect {defect_id} in specs/defects.md")


def write_cells(log: DefectLog, row: dict, changes: dict) -> None:
    """Rewrite only the row's line, with its changed cells; every other byte of the log stays as written."""
    with log.path.open(newline="") as handle:
        lines = handle.read().splitlines(keepends=True)
    old = lines[row["line"] - 1]
    content = old.rstrip("\r\n")
    new = set_cells(content, changes)
    if new == content:
        return
    lines[row["line"] - 1] = new + old[len(content):]
    with log.path.open("w", newline="") as handle:
        handle.write("".join(lines))


def cmd_defect_decide(project: Project, args) -> int:
    project.require_init()
    if not (args.evidence or "").strip():
        raise SddError("a decision needs the operator's words: add --evidence \"<what they said>\"")
    log, row = defect_lookup(project, args.id)
    if row["status"] == "closed":
        raise SddError(f"{args.id} is closed: its decision can't change")
    write_cells(log, row, {3: args.decision, 7: one_line(args.evidence)})
    print(f"{args.id}: {args.decision}")
    return 0


def cmd_defect_close(project: Project, args) -> int:
    project.require_init()
    log, row = defect_lookup(project, args.id)
    if row["status"] == "closed":
        raise SddError(f"{args.id} is already closed")
    if row["decision"] == "undecided":
        raise SddError(f"{args.id} has no decision: the operator decides first (sdd.py defect decide)")
    if not (args.evidence or "").strip():
        raise SddError("closing needs --evidence: what fixed the defect, or why it is closed")
    write_cells(log, row, {1: "closed", 8: one_line(args.evidence)})
    print(f"{args.id} closed")
    return 0


# ---------------------------------------------------------------- ui (REQ-UIK)

THEME_PATH = "design/theme.css"


def read_theme_file(path: Path, label: str) -> bytes:
    try:
        return path.read_bytes()
    except OSError as exc:
        raise SddError(f"cannot read {label}: {exc.strerror or exc}") from exc


def parse_theme_file(data: bytes, label: str, defaults=None, *, migrate=False):
    try:
        css = data.decode("utf-8")
        return ui_theme.starter(css) if defaults is None else ui_theme.read(css, defaults, migrate=migrate)
    except (UnicodeDecodeError, ui_theme.ThemeError, RecursionError) as exc:
        raise SddError(f"incompatible theme {label}: {exc}") from exc


def read_theme_starter():
    label = "profile/theme.css"
    data = read_theme_file(UI_DIR / label, label)
    return data, parse_theme_file(data, label)


@contextlib.contextmanager
def ui_write_lock(project: Project):
    """Serialize SDD UI writers using a stable filesystem object per project."""
    if os.name == "nt":
        import msvcrt
        # The constitution is not replaced by UI writes. Lock a byte in it
        # without modifying the file or leaving a lock artifact behind.
        with project.constitution.open("r+b") as handle:
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
            yield
    else:
        import fcntl
        fd = os.open(project.specs, os.O_RDONLY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            yield
        finally:
            os.close(fd)


def ui_record_path(project: Project) -> Path:
    return project.specs / "ui.json"


def ui_staging(project: Project) -> Path:
    return project.specs / ".sdd" / "ui-staging"


def ui_record_shaped(record) -> bool:
    """A UI record has a text folder and version, objects for bases, kept, review and approved."""
    return isinstance(record, dict) and isinstance(record.get("folder"), str) \
        and isinstance(record.get("bases"), dict) \
        and all(isinstance(record.get(k, {}), dict) for k in ("kept", "review", "approved")) \
        and isinstance(record.get("version", ""), str)


def ui_folder_inside(project, folder: str) -> bool:
    """A record's folder is relative and stays inside the project, so nothing outside is read."""
    return bool(folder) and not Path(folder).is_absolute() and inside(project.root / folder, project.root)


def file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inside(path: Path, base: Path) -> bool:
    """True when the nearest existing ancestor of path (resolved), or a parent of it, is base:
    a symlink is followed and a case variant of base matches on a case-insensitive disk."""
    resolved = path.resolve()
    existing = next(p for p in [resolved, *resolved.parents] if p.exists())
    for candidate in [existing, *existing.parents]:
        with contextlib.suppress(OSError):
            if os.path.samefile(candidate, base):
                return True
    return False


def load_standard() -> tuple:
    """The installed UI standard's version and its files {path under app/: sha256}."""
    manifest = json.loads((UI_DIR / "manifest.json").read_text(encoding="utf-8"))
    files = dict(manifest["files"])
    for rel in sorted(files):
        if not (UI_DIR / "app" / rel).is_file():
            raise SddError(f"the installed UI standard is missing {rel} (listed in its manifest)")
        if file_sha256(UI_DIR / "app" / rel) != files[rel]:
            raise SddError(f"the installed UI standard's {rel} does not match the manifest")
    return manifest["version"], files


def copy_file(source: Path, target: Path):
    """Copy one file's bytes; the one place set-up and update write a shipped file."""
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)


def write_ui_record(project: Project, record: dict):
    write_atomic(ui_record_path(project), json.dumps(record, indent=2, sort_keys=True) + "\n")


def design_approvals_path(project: Project) -> Path:
    return project.specs / "design-approvals.md"


def shipped_changes(project: Project, record: dict) -> list:
    """Shipped files, not kept, that differ from their base or are missing."""
    web = project.root / record["folder"]
    return [rel for rel in sorted(set(record["bases"]) - set(record.get("kept", {})))
            if not (web / rel).is_file() or file_sha256(web / rel) != record["bases"][rel]]


UI_SKIP_DIRS = {"node_modules", ".git", ".next"}  # anywhere in the UI folder; out/ only at its top
UI_LOCK_FILES = {"package-lock.json", "npm-shrinkwrap.json", "pnpm-lock.yaml", "yarn.lock",
                 "bun.lock", "bun.lockb"}
UI_JUNK = re.compile(r"(\.DS_Store|Thumbs\.db|.*~|.*\.swp|.*\.bak|.*\.orig)$")


def app_files(web: Path) -> list:
    """Every file under the UI folder, without walking installed packages, build output or .git."""
    found = []
    for top, dirs, files in os.walk(web):
        here = Path(top)
        dirs[:] = sorted(d for d in dirs if d not in UI_SKIP_DIRS and not (here == web and d == "out"))
        found += [here / name for name in sorted(files) if (here / name).is_file()]
    return found


def never_counts(rel: str, shipped: dict) -> bool:
    """A UI-folder file that is never a project component: a page not on the manifest, build output,
    a package lock, or OS or editor junk (REQ-UIK-003); app_files never walks into packages,
    .next/, out/ or .git/."""
    parts = rel.split("/")
    name = parts[-1]
    if parts[0] == "app" and name.split(".")[0] == "page" and "." in name and rel not in shipped:
        return True
    return (name in UI_LOCK_FILES or name.endswith(".tsbuildinfo") or rel == "next-env.d.ts"
            or bool(UI_JUNK.fullmatch(name)))


def design_entries(project: Project, record: dict, theme_bytes=None) -> dict:
    """What the design fingerprint covers: {project path: bytes, or None for a removed shipped file}."""
    folder = record["folder"]
    web = project.root / folder
    kept = set(record.get("kept", {}))
    shipped = set(record["bases"]) - kept
    entries = {"specs/ui.json": ui_record_path(project).read_bytes()}
    for path in app_files(web):
        rel = path.relative_to(web).as_posix()
        if rel not in shipped and rel != "design/approved.json" \
                and (rel in kept or not never_counts(rel, record["bases"])):
            entries[f"{folder}/{rel}"] = (theme_bytes if rel == THEME_PATH and theme_bytes is not None
                                          else path.read_bytes())
    for rel in shipped_changes(project, record):
        path = web / rel
        entries[f"{folder}/{rel}"] = path.read_bytes() if path.is_file() else None
    return entries


def design_fingerprint(entries: dict) -> str:
    """12 hex of SHA-256 over 'path NUL f<length> NUL bytes' per entry, 'path NUL r NUL' if removed."""
    digest = hashlib.sha256()
    for path in sorted(entries):
        data = entries[path]
        digest.update(path.encode() + b"\0" + (b"r\0" if data is None else b"f%d\0" % len(data) + data))
    return digest.hexdigest()[:12]


def design_items(project: Project, record: dict) -> dict:
    """The names drift is reported by, with their hashes: each fingerprinted file but the UI record,
    and each shipped file not kept ('removed' when missing), so a rewritten base still names it."""
    folder, web = record["folder"], project.root / record["folder"]
    items = {path: "removed" if data is None else hashlib.sha256(data).hexdigest()
             for path, data in design_entries(project, record).items() if path != "specs/ui.json"}
    for rel in sorted(set(record["bases"]) - set(record.get("kept", {}))):
        path = web / rel
        items[f"{folder}/{rel}"] = file_sha256(path) if path.is_file() else "removed"
    return dict(sorted(items.items()))


def record_hash(record: dict) -> str:
    """The UI record's hash without its own entry in 'approved': an edit anywhere else in it shows."""
    approved = {k: v for k, v in record.get("approved", {}).items() if k != "specs/ui.json"}
    return hashlib.sha256(json.dumps(dict(record, approved=approved), sort_keys=True).encode()).hexdigest()


def drift_items(project: Project, record: dict, reference) -> list:
    """Each drifted item named: the theme, a file added, changed or removed, the UI record."""
    if reference is None:
        return ["never approved"]
    record_item = "the UI record (specs/ui.json) changed"
    if "approved" not in record:
        return [record_item]
    approved, current = record["approved"], design_items(project, record)
    theme = f"{record['folder']}/design/theme.css"
    names = [] if approved.get("specs/ui.json") == record_hash(record) else [record_item]
    for path in sorted((set(approved) | set(current)) - {"specs/ui.json"}):
        old, new = approved.get(path, "removed"), current.get(path, "removed")
        if old == new:
            continue
        kind = "added" if old == "removed" else "removed" if new == "removed" else "changed"
        names.append(f"{'the theme (' + path + ')' if path == theme else path} {kind}")
    return names or [record_item]  # only the record's bytes differ, e.g. its layout


def design_drift_line(state: dict):
    """The drift line status and check print, or None when the design matches its approval."""
    if not state["drift"]:
        return None
    named = state["problem"] or ", ".join(state["items"])
    return f"{DESIGN_DRIFT}: {named}: review the gallery, then sdd approve design"


def approve_design(project: Project, evidence: str) -> int:
    state = project.ui_state()
    if not state["has_ui"] and not state["rows"]:  # REQ-UIK-002.N3
        raise SddError("no UI is set up: sdd.py ui setup <folder>")
    if state["problem"]:
        raise SddError(state["problem"])
    record = state["record"]
    web = project.root / record["folder"]
    if state["reference"] and not state["drift"]:
        raise SddError("nothing changed since approval: the design matches its last approval")
    path = design_approvals_path(project)
    if not path.exists():
        path.write_text(DESIGN_APPROVALS_HEADER)
    changed = shipped_changes(project, record)
    write_atomic(web / "design" / "approved.json", json.dumps({"changed": changed}, indent=2) + "\n")
    record = dict(record, review={}, approved=design_items(project, record))
    record["approved"]["specs/ui.json"] = record_hash(record)
    write_ui_record(project, record)
    fingerprint = design_fingerprint(design_entries(project, record))
    again = state["reference"] is not None
    append_approval(path, "design (re-approval)" if again else "design", f"{evidence} · fingerprint {fingerprint}")
    print(f"design {'re-approval recorded' if again else 'approved'} · fingerprint {fingerprint}")
    return 0


def clear_staging(project: Project):
    """Remove the staging folder, a leftover of a killed run included."""
    staging = ui_staging(project)
    if staging.exists():
        shutil.rmtree(staging)


def cmd_ui_setup(project: Project, args) -> int:
    project.require_init()  # set-up's first refusal: not initialized
    with ui_write_lock(project):
        return setup_ui_locked(project, args.folder)


def setup_ui_locked(project: Project, folder: str) -> int:
    if not folder:
        raise SddError("a folder is required: sdd.py ui setup <folder>")
    if ui_record_path(project).exists():
        raise SddError("this project already has a UI (specs/ui.json)")
    target = project.root / folder
    if Path(folder).is_absolute() or not inside(target, project.root):
        raise SddError("folder must be inside the project")
    if inside(target, project.specs):
        raise SddError("folder must be outside specs/")
    if target.exists() and not target.is_dir():
        raise SddError(f"{folder} is not a folder")
    if target.is_dir() and any(target.iterdir()):
        raise SddError(f"{folder} is not empty")
    version, files = load_standard()
    staging = ui_staging(project)
    app = staging / "app"
    shown = Path(folder).as_posix()
    sources = [(UI_DIR / "app" / rel, rel) for rel in sorted(files)]
    theme_bytes, _ = read_theme_starter()
    written, was_empty, moved, current = [], target.is_dir(), False, ""
    try:
        current = "specs/.sdd/ui-staging"
        undo_staging(project)  # a leftover of a killed run
        app.mkdir(parents=True)
        (staging / ".gitignore").write_text("*\n")
        for source, rel in sources:
            current = f"{shown}/{rel}"
            copy_file(source, app / rel)
            written.append(rel)
        current = f"{shown}/{THEME_PATH}"
        (app / THEME_PATH).parent.mkdir(parents=True, exist_ok=True)
        (app / THEME_PATH).write_bytes(theme_bytes)
        written.append(THEME_PATH)
        current = shown
        if was_empty:
            target.rmdir()  # an empty folder: the staged app takes its place
        os.replace(app, target)
        moved = True
        current = "specs/ui.json"
        write_ui_record(project, {"folder": shown, "version": version,
                                  "bases": files, "kept": {}, "review": {}})
    except OSError as exc:
        undo = [lambda: moved and shutil.rmtree(target),
                lambda: was_empty and not target.exists() and target.mkdir(),
                lambda: clear_staging(project)]
        for step in undo:
            with contextlib.suppress(OSError):
                step()
        raise SddError(f"could not write {current}: {exc.strerror or exc}; the project is unchanged")
    clear_staging(project)
    print(f"ui setup: standard {version} in {shown}")
    for rel in written:
        print(f"  wrote {shown}/{rel}")
    print("  wrote specs/ui.json")
    print(f"install: cd {shown} && npm install")
    return 0


def version_key(version: str) -> tuple:
    """A MAJOR.MINOR.BUILD version as integers, so 1.10.0 sorts after 1.9.0."""
    return tuple(int(part) for part in version.split("."))


def update_outcomes(record: dict, web: Path, files: dict) -> tuple:
    """Each path's outcome for an update to the manifest files (REQ-UIK-005): (writes, review, kept, lines)."""
    bases, kept = record["bases"], dict(record.get("kept", {}))
    writes, review, lines = [], {}, []
    for rel in sorted(files):
        path = web / rel
        if rel in bases and rel not in kept:
            if not path.is_file():  # its deletion was approved: not re-added
                review[rel] = "deleted"
                lines.append(("not re-added", rel, "deleted: review it"))
            elif file_sha256(path) != bases[rel]:
                review[rel] = "changed"
                lines.append(("kept", rel, "changed: review it"))
            elif files[rel] == bases[rel]:
                lines.append(("unchanged", rel, ""))
            else:
                writes.append(rel)
                lines.append(("replaced", rel, ""))
        elif path.exists() or rel in kept:  # the project's file at a newly shipped path, or one kept
            kept[rel] = review[rel] = "clash"
            lines.append(("kept", rel, "clash: review it"))
        else:
            writes.append(rel)
            lines.append(("added", rel, ""))
    for rel in sorted(set(bases) - set(files) - set(kept)):
        if (web / rel).is_file():  # no longer shipped: the project's own component from now on
            kept[rel] = review[rel] = "removed upstream"
            lines.append(("kept", rel, "removed upstream: review it"))
    return writes, review, kept, lines


def undo_staging(project: Project):
    """Undo what the staging folder's journal lists (an update that stopped part way), then remove
    the folder; an update whose UI record was written is complete and is not undone."""
    staging = ui_staging(project)
    journal_path = staging / "journal.json"
    if journal_path.is_file():
        journal = json.loads(journal_path.read_text(encoding="utf-8"))
        record = ui_record_path(project)
        done = record.is_file() and record.read_text(encoding="utf-8") == journal["record"]
        if done and "previous_record_inode" in journal:
            done = record.stat().st_ino != journal["previous_record_inode"]
        for entry in [] if done else reversed(journal["entries"]):
            target, backup = project.root / entry["path"], staging / "backup" / entry["path"]
            if backup.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                os.replace(backup, target)
            elif not entry["replaced"] and target.exists():
                target.unlink()
    clear_staging(project)


def apply_update(project: Project, folder: str, writes: list, record: dict, theme_bytes=None):
    """Stage each new file, then swap: each replaced file goes to backup/ first, listed in journal.json;
    specs/ui.json is written last. An OSError undoes the swap: the project is unchanged."""
    web, staging = project.root / folder, ui_staging(project)
    current = "specs/.sdd/ui-staging"
    try:
        (staging / "new").mkdir(parents=True)
        (staging / ".gitignore").write_text("*\n")
        for rel in writes:
            current = f"{folder}/{rel}"
            copy_file(UI_DIR / "app" / rel, staging / "new" / rel)
        if theme_bytes is not None:
            current = f"{folder}/{THEME_PATH}"
            staged_theme = staging / "new" / THEME_PATH
            staged_theme.parent.mkdir(parents=True, exist_ok=True)
            write_atomic(staged_theme, theme_bytes)
            staged_theme.chmod((web / THEME_PATH).stat().st_mode & 0o7777)
            writes = [*writes, THEME_PATH]
        journal = {"record": json.dumps(record, indent=2, sort_keys=True) + "\n", "entries": []}
        if ui_record_path(project).read_text(encoding="utf-8") == journal["record"]:
            journal["previous_record_inode"] = ui_record_path(project).stat().st_ino
        for rel in writes:
            current = f"{folder}/{rel}"
            target, backup = web / rel, staging / "backup" / f"{folder}/{rel}"
            entry = {"path": f"{folder}/{rel}", "replaced": target.exists()}
            journal["entries"].append(entry)  # listed before it is done, so a killed run is undone
            write_atomic(staging / "journal.json", json.dumps(journal, indent=2) + "\n")
            if entry["replaced"]:
                backup.parent.mkdir(parents=True, exist_ok=True)
                os.replace(target, backup)
            target.parent.mkdir(parents=True, exist_ok=True)
            os.replace(staging / "new" / rel, target)
        current = "specs/ui.json"
        write_ui_record(project, record)
    except OSError as exc:
        with contextlib.suppress(OSError):
            undo_staging(project)
        raise SddError(f"could not write {current}: {exc.strerror or exc}; the project is unchanged")
    with contextlib.suppress(OSError):  # done: a leftover folder is removed by the next run
        clear_staging(project)


THEME_EDITOR_PATH = "design/theme-editor.html"


def theme_editor_server(project):
    """Preflight the active profile and bind the local service without reading stock hashes."""
    project.require_init()
    error = ui_theme_editor.EditorError
    record_path = ui_record_path(project)

    def folder_from_record():
        try:
            data, _ = files.read(record_path)
            record = json.loads(data)
            if not ui_record_shaped(record):
                raise ValueError("not a UI record")
            return record["folder"]
        except (ValueError, RecursionError) as exc:
            raise error(500, "read", "cannot read specs/ui.json: invalid UI record") from exc

    def verify_record():
        if folder_from_record() != folder:
            raise ui_theme_editor.changed_path("configured UI folder")

    @contextlib.contextmanager
    def transaction():
        try:
            files.verify_directories()
            transaction_guard = ui_write_lock(project)
            with transaction_guard:
                files.verify_directories()
                recovering = (ui_staging(project) / "journal.json").is_file()
                undo_staging(project)
                yield recovering
        except OSError as exc:
            raise error(500, "write", f"could not access the UI files: {exc.strerror or exc}") from exc

    try:
        files = ui_theme_editor.ProjectFiles(project.root)
        with transaction():
            if not record_path.exists():
                raise SddError("no UI is set up: sdd.py ui setup <folder>")
            folder = folder_from_record()
            files.configure(folder, THEME_PATH, THEME_EDITOR_PATH)
            _, defaults = read_theme_starter()

            def parse(css, label):
                try:
                    data = css.encode("utf-8") if isinstance(css, str) else css
                    return parse_theme_file(data, label, defaults)
                except (SddError, UnicodeEncodeError) as exc:
                    raise error(422, "invalid", str(exc)) from exc

            session = ui_theme_editor.ThemeSession(files, transaction, parse,
                                                      lambda *args, **kwargs: write_atomic(*args, **kwargs),
                                                      verify_record)
        return ui_theme_editor.ThemeServer(session)
    except (OSError, ui_theme_editor.EditorError) as exc:
        raise SddError(str(exc)) from exc


def cmd_ui_theme(project: Project, args) -> int:
    with theme_editor_server(project) as server:
        print(f"Theme editor: {server.origin}/#{server.secret}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0


def cmd_ui_update(project: Project, args) -> int:
    project.require_init()
    lock = ui_write_lock(project)
    with lock:
        return update_ui_locked(project)


def update_ui_locked(project: Project) -> int:
    undo_staging(project)  # a leftover of a killed run, before anything is read
    state = project.ui_state(read_active_theme=True)
    if not state["has_ui"] and not state["rows"]:  # REQ-UIK-005.N3, before the drift check
        raise SddError("no UI is set up: sdd.py ui setup <folder>")
    if state["drift"]:  # REQ-UIK-005: the drift check runs first, even at the current version
        raise SddError(f"{design_drift_line(state)}; ui update refuses until then")
    record = state["record"]
    version, files = load_standard()
    if version_key(version) < version_key(record["version"]):
        raise SddError(f"installed standard {version} is older than {record['version']}: update SDD first")
    folder = record["folder"]
    _, defaults = read_theme_starter()
    original_theme = state["theme_bytes"]
    theme = parse_theme_file(original_theme, f"{folder}/{THEME_PATH}", defaults, migrate=True)
    migrated = theme.source.encode("utf-8")
    theme_changed = migrated != original_theme
    if version == record["version"] and files == record["bases"] and not theme_changed:
        print(f"ui update: already up to date (standard {version})")
        return 0
    writes, review, kept, lines = update_outcomes(record, project.root / folder, files)
    if theme_changed:
        lines.append(("merged", THEME_PATH, "added missing theme defaults"))
    new_record = dict(record, version=version, bases=files, kept=kept, review=review)
    apply_update(project, folder, writes, new_record, migrated if theme_changed else None)
    print(f"ui update: standard {record['version']} -> {version} in {folder}")
    for outcome, rel, note in lines:
        print(f"  {outcome} {folder}/{rel}" + (f" ({note})" if note else ""))
    print("  wrote specs/ui.json")
    return 0


def round_refusal(path: Path, fm: dict, intent_row: bool = True):
    """What refuses a stakeholder round on the change (REQ-STK-001), in order: its status, an "intent" row
    (not tested when intent_row is false) and its type."""
    if fm.get("status") not in UNLOCKED_STATUSES:
        raise SddError(ROUND_STATUS_ERROR.format(fm.get("status")))
    if intent_row and "intent" in approvals(path.read_text()):
        raise SddError("the intent is already approved: a stakeholder round comes before the intent approval")
    if fm.get("type") not in ("feature", "hardening"):
        raise SddError("a stakeholder round is for feature and hardening changes")


def interview_parts(path: Path, fm: dict) -> dict:
    """What the interview file carries (REQ-STK-001): the title, Intent and Scope with comments removed,
    the Topics as (topic, answer) rows and the Terms as (term, meaning) rows."""
    secs = sections(strip_comments(path.read_text()))
    topics = read_table(secs.get("Topics", ""), TOPIC_HEADER) or []
    terms = read_table(secs.get("Terms", ""), TERM_HEADER) or []
    return {"title": fm.get("title", ""), "Intent": secs.get("Intent", "").strip(),
            "Scope": secs.get("Scope", "").strip(),
            "Topics": [row[:2] for row in topics if row[0].lower() != STAKEHOLDERS],
            "Terms": [row[:2] for row in terms]}


def vision_text(text: str) -> str:
    """The constitution's Vision for the interview file (REQ-STK-001): the span from the last `## Vision`
    line to the next `## ` line, both found with comments removed and fenced code blanked (as
    constitution_parts() splits it), taken from the comment-stripped text so code blocks are kept, trimmed;
    "" when there is no Vision heading."""
    clean = strip_comments(text)
    match = FRONT_MATTER.match(clean)
    skip = clean[:match.end()].count("\n") if match else 0
    lines, located = clean.splitlines(), blank_fences(clean).splitlines()
    start, end = None, len(lines)
    for i in range(skip, len(located)):
        if located[i].startswith("## "):
            if start is not None and end == len(lines):
                end = i
            if located[i][3:].strip() == "Vision":
                start, end = i, len(lines)
    return "" if start is None else "\n".join(lines[start + 1:end]).strip()


def read_context(project: "Project", path: Path) -> str:
    """The text of a file the interview file takes its context from; an unreadable one refuses (REQ-STK-001)."""
    try:
        return path.read_text()
    except (OSError, UnicodeDecodeError):
        raise SddError(f"interview file not written: cannot read {path.relative_to(project.root).as_posix()}")


def interview_context(project: "Project", fm: dict) -> dict:
    """What the interview file carries from the project's specs (REQ-STK-001): the constitution's Vision
    and, per capability the change names (front-matter order, each once), the titles of its living
    spec's requirements in file order, without their IDs."""
    parse_capabilities(fm.get("capabilities", ""))  # its errors come first (REQ-STK-001.N12)
    names = dict.fromkeys(item.split("=", 1)[0].strip()
                          for item in fm.get("capabilities", "").split(",") if item.strip())
    vision = vision_text(read_context(project, project.constitution))
    if is_declined(vision):
        vision = ""
    current = []
    for name in names:
        path = project.capabilities / name / "spec.md"
        if not path.is_file():
            continue
        text = read_context(project, path)
        titles = [m.group(5).strip() for m in map(REQ_HEAD.match, strip_comments(text).splitlines()) if m]
        if titles:
            current.append((name, titles))
    return {"Vision": vision, "Current": current}


LEADING_MARKS = "\"'`([{<\u201c\u2018"
TRAILING_MARKS = "\"'`)]}>\u201d\u2019.,;:!?"


def word_finding(word: str):
    """The private detail a word of the interview text holds, or None (REQ-STK-002): the word without
    its leading quotes and brackets and its trailing marks."""
    word = word.lstrip(LEADING_MARKS).rstrip(TRAILING_MARKS)
    if word.startswith("/") and len([part for part in word.split("/") if part]) >= 2:
        return word
    if word.startswith("~/"):
        return word
    if re.match(r"[A-Za-z]:\\", word):
        return word
    address = re.search(r"[^\s@]+@[^\s@]+\.[^\s@]+", word)
    if address:
        return address.group(0).rstrip(TRAILING_MARKS)
    return None


def text_findings(section: str, text: str) -> list:
    """The finding lines of one section's text: a fenced block, closed or not, is one finding with its first
    line of content and its lines are not scanned again; the other lines are scanned word by word."""
    found, fence, block = [], None, None  # the open fence's marker and its finding as [first line of content]
    for line in text.splitlines():
        match = FENCE.match(line)
        if fence is None and match:
            fence, block = match.group(1)[0], [""]
            found.append(block)
        elif fence and match and match.group(1)[0] == fence:
            fence = None
        elif fence:
            block[0] = block[0] or line.strip()
        else:
            found.extend(hit for hit in map(word_finding, line.split()) if hit)
    return [f'private detail in {section}: fenced code block "{item[0]}"' if isinstance(item, list)
            else f"private detail in {section}: {item}" for item in found]


def private_findings(parts: dict) -> list:
    """One line per private detail in the text the interview file takes from the change (REQ-STK-002),
    in section order: Title, Intent, Scope, Topics, Terms, Vision, then Current behavior per capability."""
    blocks = [("Title", parts["title"]), ("Intent", parts["Intent"]), ("Scope", parts["Scope"]),
              ("Topics", "\n".join(cell for row in parts["Topics"] for cell in row)),
              ("Terms", "\n".join(cell for row in parts["Terms"] for cell in row)),
              ("Vision", parts.get("Vision", "")),
              *((f"Current behavior ({name})", "\n".join(titles)) for name, titles in parts.get("Current", []))]
    return [line for section, text in blocks for line in text_findings(section, text)]


def interview_text(change_id: str, parts: dict) -> str:
    """The interview file: the shipped instructions, then the parts of the change it carries."""
    text = render("stakeholder-interview.md", id=change_id, title=parts["title"]).rstrip("\n") + "\n"
    text += f"\n## Intent\n{parts['Intent']}\n\n## Scope\n{parts['Scope']}\n"
    text += "\n## Topics\n| Topic | Answer |\n| --- | --- |\n" + "".join(
        term_row(row) + "\n" for row in parts["Topics"])
    if parts["Terms"]:
        text += "\n## Terms\n| Term | Meaning |\n| --- | --- |\n" + "".join(
            term_row(row) + "\n" for row in parts["Terms"])
    if parts.get("Vision"):
        text += f"\n## Vision\n{parts['Vision']}\n"
    for name, titles in parts.get("Current", []):
        text += f"\n## Current behavior ({name})\n" + "".join(f"- {title}\n" for title in titles)
    return text


def cmd_stakeholders_interview(project: Project, args) -> int:
    """REQ-STK-001: write stakeholders/interview.md for the active change from its main file."""
    project.require_init()
    path = project.current()
    fm = read_front_matter(path.read_text())
    round_refusal(path, fm)
    if round_closed(path):  # REQ-STK-001.N11
        raise SddError("the stakeholder round is closed: the interview file is not written again")
    change_id = path.parent.name
    context = interview_context(project, fm)  # read after the round checks, before the content checks
    parts = interview_parts(path, fm)
    parts.update(context)
    lines, errors = [], []
    for name in ("Intent", "Scope"):
        if not parts[name]:
            errors.append(f"the {name} section is empty")
    uncovered = topic_lines(path, path.read_text())
    if uncovered:
        lines.extend(uncovered)
        errors.append("the interview is not covered")
    private = private_findings(parts)
    if private:
        lines.extend(private)
        errors.append("remove the private details first")
    for line in lines:
        print(line)
    if errors:
        raise SddError(f"interview file not written: {errors[0]}")
    folder = path.parent / STAKEHOLDERS
    created = not folder.exists()
    try:
        folder.mkdir(exist_ok=True)
        write_atomic(folder / "interview.md", interview_text(change_id, parts))
    except OSError:
        if created and folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
        raise SddError(f"cannot write specs/changes/{change_id}/{STAKEHOLDERS}/interview.md")
    print(f"{change_id}: wrote specs/changes/{change_id}/{STAKEHOLDERS}/interview.md: send it to each stakeholder")
    return 0


def text_form(data: bytes) -> str:
    """A return's text as its fingerprint reads it (FM35): CRLF and CR made LF, trailing whitespace
    stripped from each line, so a rewrite by git or a whitespace hook keeps the fingerprint."""
    text = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return "\n".join(line.rstrip() for line in text.split("\n"))


def fingerprint(data: bytes) -> str:
    """The recorded fingerprint of a stored return: the first 12 hex of sha256 of its text form."""
    return hashlib.sha256(text_form(data).encode("utf-8")).hexdigest()[:12]


def read_returns(fm: dict) -> dict:
    """The stored returns recorded in the front matter (REQ-STK-003): label -> fingerprint, in storing order."""
    returns = {}
    for item in fm.get(RETURNS_KEY, "").split(","):
        label, sign, value = item.partition("=")
        if sign == "=":  # an item without "=" is skipped
            returns[label.strip()] = value.strip()
    return returns


def read_return(data: bytes, change_id: str) -> tuple:
    """The label and the point IDs of a return file (REQ-STK-003): the first "Change:" line, the first
    "Stakeholder:" line and the point lines; every other line is free text. A leading BOM is ignored."""
    if b"\0" in data:
        raise SddError("the return file is not text")
    try:
        lines = data.decode("utf-8-sig").splitlines()
    except UnicodeDecodeError:
        raise SddError("the return file is not text")
    values = {}
    for key in ("Change:", "Stakeholder:"):
        values[key] = next((line[len(key):].strip() for line in lines if line.startswith(key)), None)
    if values["Change:"] is None:
        raise SddError("the return file names no change")
    if values["Change:"] != change_id:
        raise SddError(f"the return file is for change {values['Change:']}, not {change_id}")
    if values["Stakeholder:"] is None:
        raise SddError("the return file names no stakeholder")
    if not LABEL.match(values["Stakeholder:"]):
        raise SddError(f"stakeholder label '{values['Stakeholder:']}': use 1 to 40 lowercase letters, "
                       "digits and hyphens")
    for number, line in enumerate(lines, 1):
        if NEAR_POINT.match(line.lstrip(" ")) and not POINT_LINE.match(line):
            raise SddError(f"line {number} looks like a point but is not written '- P<n> <text>'")
    points = [match.group(1) for match in map(POINT_LINE.match, lines) if match]
    if not points:
        raise SddError("the return file holds no input point")
    for number, point in enumerate(points):
        if point in points[:number]:
            raise SddError(f"point {point} is listed twice in the return file")
    return values["Stakeholder:"], points


def round_closed(path: Path) -> bool:
    """The product owner closed the stakeholder round: an exact "returns closed" cell in ## Approvals (REQ-STK-007)."""
    return "returns closed" in approvals(path.read_text())


def cmd_stakeholders_close(project: Project, args) -> int:
    """REQ-STK-007: record the product owner's cut-off of the stakeholder round as a "returns closed" row."""
    project.require_init()
    evidence = args.evidence.strip()
    if not evidence:  # REQ-STK-007.N1: before anything else
        raise SddError("closing the stakeholder round needs --evidence: the product owner's words and where "
                       "they were given")
    path = project.current()
    change_id = path.parent.name
    fm = read_front_matter(path.read_text())
    round_refusal(path, fm, intent_row=False)  # REQ-STK-007.N3: the status, then the type
    interview = path.parent / STAKEHOLDERS / "interview.md"
    if not interview.is_file():  # REQ-STK-007.N2
        raise SddError(NO_ROUND_ERROR)
    if round_closed(path):  # REQ-STK-007.S2: the first close stays the cut-off
        print(f"{change_id}: the stakeholder round is already closed, unchanged")
        return 0
    append_approval(path, "returns closed", evidence)
    print(f"{change_id}: stakeholder round closed ({len(read_returns(fm))} returns stored): no further return is taken")
    return 0


def cmd_stakeholders_return(project: Project, args) -> int:
    """REQ-STK-003: copy a stakeholder's return file byte-for-byte to stakeholders/returns/<label>.md and
    record its label and fingerprint in the front matter; the source path is recorded nowhere."""
    project.require_init()
    path = project.current()
    change_id = path.parent.name
    round_refusal(path, read_front_matter(path.read_text()), intent_row=False)
    if not (path.parent / STAKEHOLDERS / "interview.md").is_file():
        raise SddError(NO_ROUND_ERROR)
    if round_closed(path):  # REQ-STK-003.N20, N21: before the file is read, so no file is taken
        raise SddError("the stakeholder round is closed: no return is taken after the product owner's cut-off; "
                       "its input can start a new draft change (sdd new)")
    try:
        data = Path(args.file).read_bytes()
    except OSError:
        raise SddError(f"cannot read {args.file}")
    label, points = read_return(data, change_id)
    stored = read_returns(read_front_matter(path.read_text()))
    if label in stored and stored[label] != fingerprint(data):
        raise SddError(f"a return from {label} is already stored: a corrected return needs its own label")
    if label in stored:
        print(f"{change_id}: the return of {label} is already stored, unchanged")
        return 0
    folder = path.parent / STAKEHOLDERS / "returns"
    if (folder / f"{label}.md").exists():
        raise SddError(f"{STAKEHOLDERS}/returns/{label}.md exists but is not a recorded return")
    main_error = f"cannot write specs/changes/{change_id}/{path.name}"
    if not os.access(path, os.W_OK):
        raise SddError(main_error)
    created = not folder.exists()
    try:
        folder.mkdir(exist_ok=True)
        write_atomic(folder / f"{label}.md", data)
    except OSError:
        if created and folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
        raise SddError(f"cannot write specs/changes/{change_id}/{STAKEHOLDERS}/returns/{label}.md")
    record = {**stored, label: fingerprint(data)}
    value = ",".join(f"{name}={found}" for name, found in record.items())
    try:
        write_atomic(path, set_front_matter(path.read_text(), RETURNS_KEY, value))
    except OSError:
        (folder / f"{label}.md").unlink(missing_ok=True)
        if created and not any(folder.iterdir()):
            folder.rmdir()
        raise SddError(main_error)
    print(f"{change_id}: stored the return of {label} ({len(points)} points)")
    return 0


# ---------------------------------------------------------------- entry point

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="sdd.py", description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", help="repository root (default: nearest folder with specs/)")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("init", help="create specs/, constitution, AGENTS.md/CLAUDE.md wiring")
    p.add_argument("--assurance", required=True, choices=LEVELS)
    p.add_argument("--force", action="store_true")
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("new", help="create a change and make it active")
    p.add_argument("slug")
    p.add_argument("--title", required=True)
    p.add_argument("--type", default="feature", choices=TYPES)
    p.add_argument("--size", default="mini")
    p.add_argument("--assurance", choices=LEVELS)
    p.add_argument("--capability", action="append", metavar="name=PREFIX")
    p.set_defaults(func=cmd_new)

    p = sub.add_parser("baseline", help="create a baseline: draft the spec of existing code, and make it active")
    p.add_argument("slug")
    p.add_argument("--title", required=True)
    p.add_argument("--capability", action="append", metavar="name=PREFIX")
    p.set_defaults(func=cmd_baseline)

    p = sub.add_parser("status", help="where things stand and the next step")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("check", help="validate the active change")
    p.add_argument("--stage", default="auto", choices=["auto", *STAGES])
    p.add_argument("--change")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("analyze", help="check's plan report plus the cross-artifact findings")
    p.add_argument("--change")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_analyze)

    p = sub.add_parser("next", help="the steps to the next gate, in order (writes nothing)")
    p.add_argument("--change")
    p.set_defaults(func=cmd_next)

    p = sub.add_parser("approve", help="record an operator approval")
    p.add_argument("gate", choices=["constitution", "intent", "spec", "plan", "results", "amend", "design",
                                    "resilience-exception"])
    p.add_argument("--evidence", default="")
    p.add_argument("--ultra", action="store_true", help="mark a spec or plan approval as run in ultra")
    p.add_argument("--tests", help="a baseline's spec approval: the operator's test decision, hold or proceed")
    p.add_argument("--decision", help="resilience exception decision draft file")
    p.add_argument("--role", help="operator's stated approval role for a resilience exception")
    p.add_argument("--change")
    p.set_defaults(func=cmd_approve)

    p = sub.add_parser("advance", help="move the active change to its next status")
    p.add_argument("status", choices=["draft", "clarifying", "spec-approved", "designed", "planned",
                                      "implementing", "verifying", "verified",
                                      "blocked", "abandoned"])
    p.add_argument("--change")
    p.set_defaults(func=cmd_advance)

    p = sub.add_parser("archive", help="merge a verified change into the living spec")
    p.add_argument("--change")
    p.set_defaults(func=cmd_archive)

    p = sub.add_parser("round", help="start a Spec Critic review round on the active change")
    runner = p.add_mutually_exclusive_group()
    runner.add_argument("--fresh", action="store_true", help="the Critic runs in a fresh session")
    runner.add_argument("--subagent", choices=TIERS, help="the Critic runs as a subagent on this tier")
    p.add_argument("--change")
    p.set_defaults(func=cmd_round)

    p = sub.add_parser("replay", help="rerun each ticked task's test at a base revision and now")
    p.add_argument("--base", required=True, help="the revision before the change (e.g. main)")
    p.add_argument("--change")
    p.set_defaults(func=cmd_replay)

    p = sub.add_parser("mutate", help="run the change's planned mutations against their tests")
    p.add_argument("--change")
    p.set_defaults(func=cmd_mutate)

    p = sub.add_parser("next-req", help="next free requirement ID for a prefix")
    p.add_argument("prefix")
    p.set_defaults(func=cmd_next_req)

    p = sub.add_parser("migrate", help="move the changes in specs/changes/ to the uniform files (proposal.md, spec.md, ...)")
    p.set_defaults(func=cmd_migrate)

    p = sub.add_parser("use", help="make another change active")
    p.add_argument("change_id")
    p.set_defaults(func=cmd_use)

    p = sub.add_parser("test", help="run a test step of the change and report its exceptions")
    p.add_argument("step", nargs="*", help="T<n>, component <PREFIX> or full")
    p.add_argument("--change")
    p.set_defaults(func=cmd_test)

    p = sub.add_parser("sort-failures", help="sort failing tests into regressions, expected failures and the rest")
    p.add_argument("file", help="the failing test names, one per line")
    p.add_argument("--change")
    p.add_argument("--passed-before")
    p.set_defaults(func=cmd_sort_failures)

    p = sub.add_parser("stakeholders", help="the stakeholder round of the active change")
    stakeholders = p.add_subparsers(dest="stakeholders_command", required=True)
    p = stakeholders.add_parser("interview", help="write stakeholders/interview.md for the stakeholders")
    p.set_defaults(func=cmd_stakeholders_interview)
    p = stakeholders.add_parser("return", help="store a stakeholder's return file in stakeholders/returns/")
    p.add_argument("file", help="the return file the stakeholder sent back")
    p.set_defaults(func=cmd_stakeholders_return)
    p = stakeholders.add_parser("close", help="record the product owner's cut-off: no further return is taken")
    p.add_argument("--evidence", default="", help="the product owner's words, where and when")
    p.set_defaults(func=cmd_stakeholders_close)

    p = sub.add_parser("ui", help="set up or update the project's UI from the shipped standard")
    ui = p.add_subparsers(dest="ui_command", required=True)
    p = ui.add_parser("setup", help="write the shipped Next.js app, the design profile and specs/ui.json")
    p.add_argument("folder", nargs="?", help="the app folder, inside the project and outside specs/")
    p.set_defaults(func=cmd_ui_setup)
    p = ui.add_parser("update", help="bring the shipped files to the installed standard, keeping the project's edits")
    p.set_defaults(func=cmd_ui_update)
    p = ui.add_parser("theme", help="open the local theme editor for the configured UI")
    p.set_defaults(func=cmd_ui_theme)

    p = sub.add_parser("hold", help="the holds of specs/holds.md")
    hold = p.add_subparsers(dest="hold_command", required=True)
    p = hold.add_parser("lift", help="lift a baseline's open hold on the operator's words")
    p.add_argument("baseline", help="the baseline's change ID")
    p.add_argument("--evidence", default="", help="the operator's words and where they were given")
    p.set_defaults(func=cmd_hold_lift)

    p = sub.add_parser("defect", help="record a defect in specs/defects.md")
    defect = p.add_subparsers(dest="defect_command", required=True)
    p = defect.add_parser("add", help="add an open, undecided defect for a failing test")
    p.add_argument("--test", required=True)
    p.add_argument("--severity", required=True, choices=DEFECT_SEVERITIES)
    p.add_argument("--capability", metavar="PREFIX")
    p.add_argument("--change")
    p.set_defaults(func=cmd_defect_add)
    p = defect.add_parser("decide", help="record the operator's decision on an open defect")
    p.add_argument("id", help="the defect ID, D<n>")
    p.add_argument("decision", choices=DEFECT_DECISIONS)
    p.add_argument("--evidence", help="the operator's words")
    p.set_defaults(func=cmd_defect_decide)
    p = defect.add_parser("close", help="close a decided defect, with what fixed it or why it is closed")
    p.add_argument("id", help="the defect ID, D<n>")
    p.add_argument("--evidence", help="what fixed the defect, or why it is closed")
    p.set_defaults(func=cmd_defect_close)
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    project = Project.locate(args.root)
    try:
        return args.func(project, args)
    except SddError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
