"""Tests for skill/sdd/scripts/sdd.py (stdlib only: python3 -m unittest)."""

import concurrent.futures
import contextlib
import datetime as dt
import hashlib
import http.client
import importlib.util
import io
import json
import os
import re
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import textwrap
import time
import types
import unittest
from pathlib import Path
from unittest import mock

sys.dont_write_bytecode = True  # keep skill/ free of __pycache__
SCRIPT = Path(__file__).resolve().parents[1] / "skill" / "sdd" / "scripts" / "sdd.py"
sys.path.insert(0, str(SCRIPT.parent))
_spec = importlib.util.spec_from_file_location("sdd", SCRIPT)
sdd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sdd)


VALID_REQS = """\
### REQ-DUR-001 Parse hours and minutes
When the user passes a duration string such as "1h30m", the parser shall
return the total number of minutes.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | the string "1h30m" | parse is called | it returns 90 |
| N1 | validation | the string "abc" | parse is called | it raises ValueError · nothing is returned |

- N/A state: the parser is a pure function without state
- N/A dependency: the parser calls no other component or service
"""

VALID_TASKS = """\
- Test command: `python3 -m unittest`

## Tasks
- [ ] T1 REQ-DUR-001.S1 Parse "1h30m"
  - test:
  - red:
  - green:
- [ ] T2 REQ-DUR-001.N1 Reject "abc"
  - test:
  - red:
  - green:
"""

DONE_TASKS = """\
- Test command: `python3 -m unittest`

## Tasks
- [x] T1 REQ-DUR-001.S1 Parse "1h30m"
  - test: tests/test_dur.py::test_REQ_DUR_001_S1
  - red: AssertionError: None != 90
  - green: 1 passed
- [x] T2 REQ-DUR-001.N1 Reject "abc"
  - test: tests/test_dur.py::test_REQ_DUR_001_N1
  - red: AssertionError: ValueError not raised
  - green: 1 passed
"""

TOPIC_NAMES = ("why", "outcome", "users", "today", "scope", "priority", "must-never", "unknowns", "stakeholders")


def topics_table(*rows):
    """A Topics table body: the header, its separator and one line per (topic, answer, source) row."""
    return ("| Topic | Answer | Source |\n| --- | --- | --- |\n"
            + "".join("| " + " | ".join(row) + " |\n" for row in rows))


COVERED_ROWS = tuple((name, f"the {name} answer", "product owner") for name in TOPIC_NAMES)
COVERED_TOPICS = topics_table(*COVERED_ROWS)  # since REQ-PRP-001, a feature draft covers the core topics


def amend(repo, cid, log=True):
    """Simulate an amendment: a new scenario + its task, logged under ## Amendments."""
    path = repo.spec(cid)
    path.write_text(path.read_text().replace(
        "| N1 | validation | the string \"abc\" | parse is called | it raises ValueError · nothing is returned |",
        "| N1 | validation | the string \"abc\" | parse is called | it raises ValueError · nothing is returned |\n"
        "| N2 | validation | an empty string | parse is called | it raises ValueError · nothing is returned |", 1))
    tasks = repo.holding(cid, "Tasks")
    text = tasks.read_text()
    if "## Verification" in text:
        text = text.replace("## Verification", "- [ ] T9 REQ-DUR-001.N2 Reject empty\n  - test:\n  - red:\n"
                            "  - green:\n\n## Verification", 1)
    else:
        text = text.rstrip("\n") + "\n- [ ] T9 REQ-DUR-001.N2 Reject empty\n  - test:\n  - red:\n  - green:\n"
    tasks.write_text(text)
    if log:
        main = repo.holding(cid, "Amendments")
        main.write_text(main.read_text().replace(
            "## Amendments\n", "## Amendments\n- A1 2026-10-07: empty strings were not covered → added N2 and T9\n", 1))


class Repo:
    """A temporary repository driven through sdd.main()."""

    def __init__(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.cover_topics = True  # `new` writes COVERED_TOPICS into the change it creates

    def close(self):
        self._tmp.cleanup()

    def run(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = sdd.main(["--root", str(self.root), *args])
            except SystemExit as exc:  # argparse errors
                code = exc.code
        output = out.getvalue() + err.getvalue()
        created = re.search(r"^active change: (\S+)$", output, re.M) if args[:1] == ("new",) else None
        if code == 0 and created and self.cover_topics:
            self.set_topics(created.group(1), COVERED_TOPICS)
        return code, output

    def main_file(self, change_id):
        folder = self.change_dir(change_id)
        return folder / "proposal.md" if (folder / "proposal.md").exists() else folder / "spec.md"

    def set_topics(self, change_id, body):
        """Replace the Topics section's body in the change's main file; None removes the section."""
        path = self.main_file(change_id)
        text = path.read_text()
        pattern = re.compile(r"^## Topics\n.*?(?=^## |\Z)", re.S | re.M)
        assert pattern.search(text), f"section Topics missing in {path.name}"
        new = "" if body is None else "## Topics\n" + body + "\n"
        path.write_text(pattern.sub(lambda m: new, text, count=1))

    def ok(self, *args):
        code, output = self.run(*args)
        assert code == 0, f"{args} failed ({code}):\n{output}"
        return output

    def change_dir(self, change_id):
        for base in ("changes", "archive"):
            path = self.root / "specs" / base / change_id
            if path.exists():
                return path
        raise AssertionError(f"no change {change_id}")

    def spec(self, change_id):
        return self.change_dir(change_id) / "spec.md"

    def whole(self, change_id):
        """The text of every file of the change, joined: for reads that don't care which file holds a line."""
        folder = self.change_dir(change_id)
        return "\n".join((folder / f).read_text() for f in ("proposal.md", "spec.md", "clarifications.md",
                          "design.md", "tasks.md", "verification.md") if (folder / f).exists())

    def holding(self, change_id, name):
        """The change file holding the `## name` section: one of the uniform files, or the earlier spec.md."""
        folder = self.change_dir(change_id)
        for file in ("proposal.md", "spec.md", "clarifications.md", "design.md", "tasks.md", "verification.md"):
            path = folder / file
            if path.exists() and re.search(rf"^## {re.escape(name)}\n", path.read_text(), re.M):
                return path
        raise AssertionError(f"section {name} missing in {change_id}")

    def set_section(self, change_id, name, body):
        """Replace the body of a `## name` section in the change file that holds it."""
        path = self.holding(change_id, name)
        text = path.read_text()
        pattern = re.compile(rf"(^## {re.escape(name)}\n)(.*?)(?=^## |\Z)", re.S | re.M)
        text = pattern.sub(lambda m: m.group(1) + body + "\n", text, count=1)
        path.write_text(text)

    def fill(self, change_id, reqs=VALID_REQS, gaps="- None\n", design_and_tasks=VALID_TASKS,
             verdict="PASS"):
        self.set_section(change_id, "Requirements", reqs)
        self.set_section(change_id, "Known gaps", gaps)
        if verdict:  # since REQ-APR-001, verified needs the Verifier's PASS verdict
            self.set_section(change_id, "Verification", f"Verdict: {verdict}\n")
        # The Design notes body (design.md), then the Tasks section and what follows it (tasks.md).
        design, _, rest = design_and_tasks.partition("## Tasks\n")
        self.set_section(change_id, "Design notes", design)
        tasks = self.holding(change_id, "Tasks")
        text = tasks.read_text()
        start = re.search(r"^## Tasks\n", text, re.M).start()
        tasks.write_text(text[:start] + "## Tasks\n" + rest + ("\n" if rest and not rest.endswith("\n") else ""))

    def write(self, rel, content):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
        return path


class Base(unittest.TestCase):
    def setUp(self):
        self.repo = Repo()
        self.addCleanup(self.repo.close)

    def init(self, level="internal", declined=True):
        self.repo.ok("init", "--assurance", level)
        if declined:  # since REQ-APR-004, approve constitution refuses the template's empty Vision
            constitution_sections(self.repo.root / "specs/constitution.md", Vision="declined", Domain="declined")

    def new(self, slug="parse-duration", *extra):
        self.repo.ok("new", slug, "--title", "Parse durations", "--capability", "duration=DUR", *extra)
        return sorted(p.name for p in (self.repo.root / "specs" / "changes").iterdir()
                      if p.is_dir())[-1]


# ---------------------------------------------------------------- init

class InitTests(Base):
    def test_init_creates_skeleton(self):
        self.init()
        specs = self.repo.root / "specs"
        for rel in ("constitution.md", "capabilities", "changes", "archive", ".sdd/active"):
            self.assertTrue((specs / rel).exists(), rel)
        self.assertIn("assurance: internal", (specs / "constitution.md").read_text())

    def test_init_twice_fails_without_force(self):
        self.init()
        code, out = self.repo.run("init", "--assurance", "internal")
        self.assertEqual(code, 1)
        self.assertIn("already initialized", out)

    def test_init_force_keeps_single_agents_block(self):
        self.init()
        self.repo.ok("init", "--assurance", "internal", "--force")
        agents = (self.repo.root / "AGENTS.md").read_text()
        self.assertEqual(agents.count("<!-- sdd:begin -->"), 1)

    def test_init_preserves_existing_agents_and_claude_files(self):
        self.repo.write("AGENTS.md", "# House rules\nBe nice.\n")
        self.repo.write("CLAUDE.md", "# Claude notes\n")
        self.init()
        agents = (self.repo.root / "AGENTS.md").read_text()
        claude = (self.repo.root / "CLAUDE.md").read_text()
        self.assertIn("Be nice.", agents)
        self.assertIn("<!-- sdd:begin -->", agents)
        self.assertIn("# Claude notes", claude)
        self.assertEqual(claude.count("@AGENTS.md"), 1)

    def test_init_rejects_unknown_assurance(self):
        code, _ = self.repo.run("init", "--assurance", "sloppy")
        self.assertNotEqual(code, 0)
        self.assertFalse((self.repo.root / "specs").exists())


# ---------------------------------------------------------------- new

class NewTests(Base):
    def test_new_creates_numbered_change_and_sets_active(self):
        self.init()
        cid = self.new()
        self.assertEqual(cid, "0001-parse-duration")
        text = self.repo.whole(cid)
        self.assertIn("status: draft", text)
        self.assertIn("assurance: internal", text)
        self.assertIn("capabilities: duration=DUR", text)
        active = (self.repo.root / "specs/.sdd/active").read_text().strip()
        self.assertEqual(active, cid)

    def test_new_requires_init(self):
        code, out = self.repo.run("new", "x", "--title", "X")
        self.assertEqual(code, 1)
        self.assertIn("sdd init", out)

    def test_new_rejects_bad_slug(self):
        self.init()
        code, out = self.repo.run("new", "Bad Slug!", "--title", "X")
        self.assertEqual(code, 1)
        self.assertIn("slug", out)

    def test_new_rejects_sizes_not_available_yet(self):
        self.init()
        code, out = self.repo.run("new", "big", "--title", "Big", "--size", "full")
        self.assertEqual(code, 1)
        self.assertIn("not available", out)

    def test_new_may_raise_but_not_lower_assurance(self):
        self.init("internal")
        self.repo.ok("new", "pay", "--title", "Pay", "--assurance", "critical")
        code, out = self.repo.run("new", "demo", "--title", "Demo", "--assurance", "prototype")
        self.assertEqual(code, 1)
        self.assertIn("waiver", out)

    def test_new_numbers_after_archived_changes(self):
        self.init()
        (self.repo.root / "specs/archive/0007-old").mkdir(parents=True)
        self.assertEqual(self.new("next-thing"), "0008-next-thing")

    def test_new_rejects_prefix_taken_by_other_capability(self):
        self.init()
        self.repo.write("specs/capabilities/timing/spec.md",
                        "---\ncapability: timing\nprefix: DUR\n---\n\n## Requirements\n")
        code, out = self.repo.run("new", "x", "--title", "X", "--capability", "duration=DUR")
        self.assertEqual(code, 1)
        self.assertIn("DUR", out)

    def test_new_rejects_malformed_capability(self):
        self.init()
        code, out = self.repo.run("new", "x", "--title", "X", "--capability", "duration")
        self.assertEqual(code, 1)
        self.assertIn("name=PREFIX", out)


# ---------------------------------------------------------------- check

class CheckTests(Base):
    def setUp(self):
        super().setUp()
        self.init()
        self.cid = self.new()

    def check(self, *extra):
        return self.repo.run("check", *extra)

    def test_valid_internal_spec_passes(self):
        self.repo.fill(self.cid)
        code, out = self.check()
        self.assertEqual(code, 0, out)

    def test_html_comments_are_ignored(self):
        # The untouched template only has guidance in comments: no requirements yet.
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("no requirements", out)
        self.assertNotIn("REQ-CHK-001", out)

    def test_missing_required_category_fails(self):
        reqs = VALID_REQS.replace("- N/A dependency: the parser calls no other component or service\n", "")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("dependency", out)

    def test_na_with_too_short_reason_fails(self):
        reqs = VALID_REQS.replace("the parser calls no other component or service", "not needed")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("reason", out)

    def test_unknown_category_fails(self):
        reqs = VALID_REQS.replace("| N1 | validation |", "| N1 | weird |")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("weird", out)

    def test_requirement_without_happy_path_fails(self):
        reqs = VALID_REQS.replace("| S1 | happy |", "| S1 | validation |")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("happy", out)

    def test_duplicate_requirement_fails(self):
        dup = VALID_REQS + "\n" + VALID_REQS.replace("Parse hours and minutes", "Again")
        self.repo.fill(self.cid, reqs=dup)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("duplicate", out.lower())

    def test_undeclared_prefix_fails(self):
        self.repo.fill(self.cid, reqs=VALID_REQS.replace("REQ-DUR-001", "REQ-ZZZ-001"),
                       design_and_tasks=VALID_TASKS.replace("REQ-DUR-001", "REQ-ZZZ-001"))
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("ZZZ", out)

    def test_scenario_without_task_fails(self):
        tasks = VALID_TASKS.split("- [ ] T2")[0]
        self.repo.fill(self.cid, design_and_tasks=tasks)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("REQ-DUR-001.N1", out)

    def test_orphan_task_fails(self):
        tasks = VALID_TASKS + "- [ ] T3 REQ-DUR-001.N9 Ghost\n  - test:\n  - red:\n  - green:\n"
        self.repo.fill(self.cid, design_and_tasks=tasks)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("N9", out)

    def test_task_without_any_scenario_reference_fails(self):
        tasks = VALID_TASKS + "- [ ] T3 Tidy up\n"
        self.repo.fill(self.cid, design_and_tasks=tasks)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("T3", out)

    def test_ticked_task_without_red_evidence_fails(self):
        tasks = DONE_TASKS.replace("  - red: AssertionError: None != 90\n", "  - red:\n")
        self.repo.fill(self.cid, design_and_tasks=tasks)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("red", out)

    def test_open_question_is_reported(self):
        reqs = VALID_REQS.replace("total number of minutes.",
                                  "total number of minutes. [NEEDS CLARIFICATION: seconds too?]")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("1 open question", out)

    def test_single_assertion_negative_then_warns(self):
        reqs = VALID_REQS.replace("it raises ValueError · nothing is returned", "it raises ValueError")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("side effects", out)

    def test_missing_shall_warns(self):
        reqs = VALID_REQS.replace("the parser shall\nreturn", "the parser\nreturns")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("shall", out)

    def test_size_cap_boundary(self):
        self.repo.fill(self.cid)
        path = self.repo.holding(self.cid, "Design notes")
        base = path.read_text()
        lines = sdd.counted_lines(sdd.change_text(self.repo.main_file(self.cid)))

        def padded(n):  # pad the design, which stays subject to the size cap
            return base.replace("## Design notes\n", "## Design notes\n" + "\n" * n, 1)

        path.write_text(padded(200 - lines))
        self.assertEqual(sdd.counted_lines(sdd.change_text(self.repo.main_file(self.cid))), 200)
        code, out = self.check()
        self.assertNotIn("size cap", out)
        path.write_text(padded(201 - lines))
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("size cap", out)

    def test_size_cap_excludes_task_checklist_and_completed_evidence(self):
        self.repo.fill(self.cid)
        before = sdd.counted_lines(self.repo.whole(self.cid))
        evidence = "\n".join("  - detail: recorded assertion output" for _ in range(300))
        self.repo.set_section(self.cid, "Tasks", DONE_TASKS.split("## Tasks\n", 1)[1] + evidence)
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertEqual(sdd.counted_lines(self.repo.whole(self.cid)), before)
        self.assertNotIn("size cap", out)

    def test_size_cap_counts_sections_following_tasks(self):
        text = "## Tasks\n" + VALID_TASKS.split("## Tasks\n", 1)[1] + "## Design notes\n- counted\n"
        self.assertEqual(sdd.counted_lines(text), 2)

    def test_task_exclusion_keeps_plan_coverage_validation(self):
        self.repo.fill(self.cid)
        self.repo.set_section(self.cid, "Tasks", "- [ ] T1 REQ-DUR-001.S1 Happy path\n  - test:\n  - red:\n  - green:\n")
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertIn("REQ-DUR-001.N1: no task plans this scenario", out)

    def test_new_requirement_colliding_with_capability_fails(self):
        self.repo.write("specs/capabilities/duration/spec.md",
                        "---\ncapability: duration\nprefix: DUR\n---\n\n## Requirements\n\n"
                        "### REQ-DUR-001 Existing\nThe parser shall exist.\n")
        self.repo.fill(self.cid)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("already exists", out)

    def test_modified_requirement_must_exist(self):
        reqs = VALID_REQS.replace("### REQ-DUR-001 ", "### REQ-DUR-001 [MODIFIED] ")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("does not exist", out)

    def test_verify_stage_requires_tests_naming_each_scenario(self):
        self.repo.fill(self.cid, design_and_tasks=DONE_TASKS)
        self.repo.write("tests/test_dur.py", "def test_REQ_DUR_001_S1():\n    pass\n")
        code, out = self.check("--stage", "verify")
        self.assertEqual(code, 1)
        self.assertIn("REQ-DUR-001.N1", out)

    def test_verify_stage_passes_with_tests_in_any_naming_style(self):
        self.repo.fill(self.cid, design_and_tasks=DONE_TASKS)
        self.repo.write("tests/test_dur.py", "def test_req_dur_001_s1():\n    pass\n")
        self.repo.write("web/dur.test.js", "it('REQ-DUR-001.N1 rejects abc', () => {})\n")
        code, out = self.check("--stage", "verify")
        self.assertEqual(code, 0, out)

    def test_verify_stage_does_not_count_mentions_inside_specs(self):
        self.repo.fill(self.cid, design_and_tasks=DONE_TASKS)
        code, out = self.check("--stage", "verify")
        self.assertEqual(code, 1)
        self.assertIn("no test", out)

    def test_verify_stage_requires_all_tasks_ticked(self):
        self.repo.fill(self.cid)
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        code, out = self.check("--stage", "verify")
        self.assertEqual(code, 1)
        self.assertIn("not done", out)


class AssuranceLevelTests(Base):
    def test_prototype_needs_only_happy_path_and_known_gaps(self):
        self.init("prototype")
        cid = self.new()
        reqs = VALID_REQS.split("| N1 |")[0].rstrip() + "\n"
        tasks = VALID_TASKS.split("- [ ] T2")[0]
        self.repo.fill(cid, reqs=reqs, gaps="- Invalid strings are not rejected\n",
                       design_and_tasks=tasks)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)

    def test_prototype_requires_known_gaps_list(self):
        self.init("prototype")
        cid = self.new()
        reqs = VALID_REQS.split("| N1 |")[0].rstrip() + "\n"
        tasks = VALID_TASKS.split("- [ ] T2")[0]
        self.repo.fill(cid, reqs=reqs, gaps="", design_and_tasks=tasks)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("Known gaps", out)

    def test_production_requires_boundary_and_access(self):
        self.init("production")
        cid = self.new()
        self.repo.fill(cid)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("boundary", out)
        self.assertIn("access", out)

    def test_raised_change_level_applies(self):
        self.init("internal")
        self.repo.ok("new", "pay", "--title", "Pay", "--capability", "duration=DUR",
                     "--assurance", "critical")
        cid = "0001-pay"
        self.repo.fill(cid)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("concurrency", out)


# ---------------------------------------------------------------- approve / advance

class LifecycleTests(Base):
    def setUp(self):
        super().setUp()
        self.init()
        self.cid = self.new()

    def status_of(self):
        return re.search(r"^status: (\S+)", self.repo.whole(self.cid), re.M).group(1)

    def test_approve_plan_moves_to_planned_and_records_evidence(self):
        self.repo.fill(self.cid)
        self.repo.ok("approve", "plan", "--evidence", "Operator in chat: 'approve'")
        self.assertEqual(self.status_of(), "planned")
        self.assertIn("Operator in chat: 'approve'", self.repo.whole(self.cid))

    def test_approve_plan_refuses_when_check_fails(self):
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertEqual(self.status_of(), "draft")

    def test_approve_plan_refuses_with_open_questions(self):
        reqs = VALID_REQS.replace("minutes.", "minutes. [NEEDS CLARIFICATION: seconds?]")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("open question", out)
        self.assertEqual(self.status_of(), "draft")

    def test_approve_requires_nonempty_evidence(self):
        self.repo.fill(self.cid)
        code, out = self.repo.run("approve", "plan", "--evidence", "   ")
        self.assertEqual(code, 1)
        self.assertIn("evidence", out)
        self.assertEqual(self.status_of(), "draft")

    def test_approve_plan_twice_fails(self):
        self.repo.fill(self.cid)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("planned", out)

    def test_approve_evidence_with_pipe_does_not_break_table(self):
        self.repo.fill(self.cid)
        self.repo.ok("approve", "plan", "--evidence", "a | b")
        self.assertEqual(self.status_of(), "planned")
        self.assertIn("a \\| b", self.repo.whole(self.cid))

    def test_approve_constitution(self):
        self.repo.ok("approve", "constitution", "--evidence", "Operator: looks good")
        text = (self.repo.root / "specs/constitution.md").read_text()
        self.assertIn("approved: yes", text)
        self.assertIn("Operator: looks good", text)

    def test_approve_amend_keeps_status(self):
        self.repo.fill(self.cid)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        amend(self.repo, self.cid)
        self.repo.ok("approve", "amend", "--evidence", "Operator: accept new rule")
        self.assertEqual(self.status_of(), "implementing")

    def test_advance_illegal_transition_fails(self):
        code, out = self.repo.run("advance", "implementing")
        self.assertEqual(code, 1)
        self.assertIn("draft", out)
        self.assertEqual(self.status_of(), "draft")

    def test_advance_to_verified_requires_clean_verify_check(self):
        self.repo.fill(self.cid, design_and_tasks=DONE_TASKS)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 1)
        self.assertEqual(self.status_of(), "verifying")
        self.repo.write("tests/test_dur.py", "test_REQ_DUR_001_S1 test_REQ_DUR_001_N1")
        self.repo.ok("advance", "verified")
        self.assertEqual(self.status_of(), "verified")

    def test_verifying_can_return_to_implementing(self):
        self.repo.fill(self.cid)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.ok("advance", "implementing")
        self.assertEqual(self.status_of(), "implementing")

    def test_abandon_clears_active(self):
        self.repo.ok("advance", "abandoned")
        self.assertEqual((self.repo.root / "specs/.sdd/active").read_text().strip(), "")


# ---------------------------------------------------------------- archive

class ArchiveTests(Base):
    def setUp(self):
        super().setUp()
        self.init()

    def verified_change(self, slug, reqs, tasks, tests):
        cid = self.new(slug)
        self.repo.fill(cid, reqs=reqs, design_and_tasks=tasks)
        self.repo.write(f"tests/test_{slug}.py", tests)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.ok("advance", "verified")
        return cid

    def test_archive_requires_verified(self):
        cid = self.new()
        code, out = self.repo.run("archive")
        self.assertEqual(code, 1)
        self.assertIn("verified", out)
        self.assertTrue((self.repo.root / "specs/changes" / cid).exists())

    def test_archive_creates_capability_and_moves_change(self):
        cid = self.verified_change("first", VALID_REQS, DONE_TASKS,
                                   "REQ_DUR_001_S1 REQ_DUR_001_N1")
        out = self.repo.ok("archive")
        cap = (self.repo.root / "specs/capabilities/duration/spec.md").read_text()
        self.assertIn("prefix: DUR", cap)
        self.assertIn("### REQ-DUR-001 Parse hours and minutes", cap)
        self.assertFalse((self.repo.root / "specs/changes" / cid).exists())
        archived = self.repo.root / "specs/archive" / cid / "proposal.md"
        self.assertIn("status: archived", archived.read_text())
        self.assertEqual((self.repo.root / "specs/.sdd/active").read_text().strip(), "")
        self.assertIn("REQ-DUR-001", out)

    def test_archive_applies_modified_and_removed(self):
        self.verified_change("first", VALID_REQS, DONE_TASKS, "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("archive")
        second = VALID_REQS.replace("REQ-DUR-001", "REQ-DUR-002").replace(
            "Parse hours and minutes", "Parse seconds")
        self.verified_change("seconds", second, DONE_TASKS.replace("REQ-DUR-001", "REQ-DUR-002"),
                             "REQ_DUR_002_S1 REQ_DUR_002_N1")
        self.repo.ok("archive")

        modified = VALID_REQS.replace("### REQ-DUR-001 Parse hours and minutes",
                                      "### REQ-DUR-001 [MODIFIED] Parse hours, minutes and days")
        removed = "### REQ-DUR-002 [REMOVED] Parse seconds\nReason: seconds are out of scope now.\n"
        self.verified_change("days", modified + "\n" + removed, DONE_TASKS,
                             "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("archive")
        cap = (self.repo.root / "specs/capabilities/duration/spec.md").read_text()
        self.assertIn("### REQ-DUR-001 Parse hours, minutes and days", cap)
        self.assertNotIn("[MODIFIED]", cap)
        self.assertNotIn("### REQ-DUR-002", cap)
        self.assertIn("removed REQ-DUR-002", cap)  # the history keeps the trace
        self.assertEqual(cap.count("### REQ-DUR-001"), 1)

    def test_removed_requirement_needs_reason(self):
        self.verified_change("first", VALID_REQS, DONE_TASKS, "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("archive")
        cid = self.new("drop")
        self.repo.fill(cid, reqs="### REQ-DUR-001 [REMOVED] Parse hours and minutes\n",
                       design_and_tasks="- Test command: `true`\n\n## Tasks\n")
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("Reason", out)


# ---------------------------------------------------------------- next-req / status / use

class InfoTests(Base):
    def test_next_req_scans_changes_and_capabilities(self):
        self.init()
        self.repo.write("specs/capabilities/duration/spec.md",
                        "---\ncapability: duration\nprefix: DUR\n---\n### REQ-DUR-004 X\n")
        cid = self.new()
        self.repo.fill(cid, reqs=VALID_REQS.replace("REQ-DUR-001", "REQ-DUR-009"))
        out = self.repo.ok("next-req", "DUR")
        self.assertEqual(out.strip(), "REQ-DUR-010")

    def test_next_req_unknown_prefix_starts_at_001(self):
        self.init()
        self.assertEqual(self.repo.ok("next-req", "NEW").strip(), "REQ-NEW-001")

    def test_next_req_rejects_bad_prefix(self):
        self.init()
        code, out = self.repo.run("next-req", "lower")
        self.assertEqual(code, 1)

    def test_status_uninitialized(self):
        code, out = self.repo.run("status")
        self.assertEqual(code, 1)
        self.assertIn("sdd init", out)

    def test_status_without_active_change_suggests_quick(self):
        self.init()
        out = self.repo.ok("status")
        self.assertIn("sdd quick", out)

    def test_status_json_reports_counts_and_next_step(self):
        self.init()
        cid = self.new()
        self.repo.fill(cid)
        data = json.loads(self.repo.ok("status", "--json"))
        self.assertEqual(data["change"]["id"], cid)
        self.assertEqual(data["change"]["requirements"], 1)
        self.assertEqual(data["change"]["scenarios"], {"happy": 1, "negative": 1, "boundary": 0})
        self.assertEqual(data["change"]["tasks"], {"done": 0, "total": 2})
        self.assertIn("approve", data["next"])

    def test_use_switches_active_change(self):
        self.init()
        first = self.new("one")
        self.new("two")
        self.repo.ok("use", first)
        self.assertEqual((self.repo.root / "specs/.sdd/active").read_text().strip(), first)

    def test_use_unknown_change_fails(self):
        self.init()
        code, out = self.repo.run("use", "9999-nope")
        self.assertEqual(code, 1)


# ---------------------------------------------------------------- fixes from the first dogfood run

IF_THEN_REQ = """\
### REQ-DUR-002 Reject invalid durations
If the string is not a valid duration, then the parser shall raise ValueError.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| N1 | validation | the string "abc" | parse is called | it raises ValueError · nothing is returned |
"""


class DogfoodFixTests(Base):
    def setUp(self):
        super().setUp()
        self.init()
        self.cid = self.new()

    def status_of(self):
        return re.search(r"^status: (\S+)", self.repo.whole(self.cid), re.M).group(1)

    def to_verifying(self, tasks=DONE_TASKS):
        self.repo.fill(self.cid, design_and_tasks=tasks)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")

    # B1: a failed archive must leave everything as it was.
    def test_archive_with_existing_destination_changes_nothing(self):
        self.to_verifying()
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("advance", "verified")
        (self.repo.root / "specs/archive" / self.cid).mkdir(parents=True)
        code, out = self.repo.run("archive")
        self.assertEqual(code, 1)
        self.assertIn("already exists", out)
        self.assertEqual(self.status_of(), "verified")
        self.assertFalse((self.repo.root / "specs/capabilities/duration/spec.md").exists())

    # B2: 'blocked' must not be a way around the plan gate.
    def test_blocked_draft_cannot_jump_to_implementing(self):
        self.repo.ok("advance", "blocked")
        code, out = self.repo.run("advance", "implementing")
        self.assertEqual(code, 1)
        self.assertIn("draft", out)
        self.repo.ok("advance", "draft")
        self.assertEqual(self.status_of(), "draft")

    def test_blocked_returns_to_the_status_it_came_from(self):
        self.repo.fill(self.cid)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "blocked")
        code, _ = self.repo.run("advance", "verifying")
        self.assertEqual(code, 1)
        self.repo.ok("advance", "implementing")
        self.assertEqual(self.status_of(), "implementing")

    # B3a: only test files count as proof.
    def test_verify_ignores_mentions_outside_test_files(self):
        self.to_verifying()
        self.repo.write("README.md", "TODO: REQ-DUR-001.S1 REQ-DUR-001.N1")
        self.repo.write("durations.py", "# REQ_DUR_001_S1 REQ_DUR_001_N1\n")
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 1)
        self.assertIn("no test", out)

    def test_verify_ignores_test_like_files_inside_specs(self):
        self.to_verifying()
        self.repo.write("specs/tests/test_fake.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 1)
        self.assertIn("no test", out)

    def test_verify_accepts_common_test_file_layouts(self):
        self.to_verifying()
        self.repo.write("src/__tests__/dur.js", "it('REQ-DUR-001.S1', () => {})")
        self.repo.write("pkg/dur_test.go", "func TestREQ_DUR_001_N1(t *testing.T) {}")
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 0, out)

    # B3b: red evidence must show a failure.
    def test_red_evidence_must_show_a_failure(self):
        tasks = DONE_TASKS.replace("red: AssertionError: None != 90", "red: 1 passed")
        self.repo.fill(self.cid, design_and_tasks=tasks)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("does not show a failure", out)

    def test_pre_existing_behavior_is_accepted_and_reported(self):
        tasks = DONE_TASKS.replace("red: AssertionError: None != 90",
                                   "red: pre-existing — parse_duration already handled this")
        self.repo.fill(self.cid, design_and_tasks=tasks)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertIn("pre-existing", out)

    def test_pre_existing_needs_a_reason(self):
        tasks = DONE_TASKS.replace("red: AssertionError: None != 90", "red: pre-existing")
        self.repo.fill(self.cid, design_and_tasks=tasks)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("reason", out)

    # B4: a status past draft needs a recorded plan approval.
    def test_status_past_draft_requires_plan_approval_record(self):
        self.repo.fill(self.cid, design_and_tasks=DONE_TASKS)
        path = self.repo.main_file(self.cid)
        path.write_text(path.read_text().replace("status: draft", "status: verifying"))
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 1)
        self.assertIn("no plan approval", out)
        self.assertEqual(self.status_of(), "verifying")

    # B5: approving the constitution again is labelled as such.
    def test_constitution_reapproval_is_labelled(self):
        self.repo.ok("approve", "constitution", "--evidence", "first")
        c = self.repo.root / "specs/constitution.md"  # since REQ-APR-002, re-approval needs a change
        c.write_text(c.read_text().replace("## Approvals", "10. A new rule.\n\n## Approvals", 1))
        out = self.repo.ok("approve", "constitution", "--evidence", "second")
        self.assertIn("re-approval", out)
        text = (self.repo.root / "specs/constitution.md").read_text()
        self.assertIn("| constitution (re-approval) |", text)

    # F1: an If…then requirement is all failure behavior.
    def test_if_then_requirement_needs_no_happy_path(self):
        reqs = VALID_REQS.replace(
            "| N1 | validation | the string \"abc\" | parse is called | it raises ValueError · nothing is returned |\n", ""
        ).replace("- N/A state:", "- N/A validation: covered by REQ-DUR-002\n- N/A state:") + "\n" + IF_THEN_REQ
        tasks = VALID_TASKS.replace("REQ-DUR-001.N1", "REQ-DUR-002.N1")
        self.repo.fill(self.cid, reqs=reqs, design_and_tasks=tasks)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)

    def test_if_then_requirement_needs_a_failure_scenario(self):
        bad = IF_THEN_REQ.replace("| N1 | validation |", "| S1 | happy |")
        self.repo.fill(self.cid, reqs=VALID_REQS + "\n" + bad)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("If…then", out)

    def test_na_covered_by_unknown_requirement_fails(self):
        reqs = VALID_REQS.replace("the parser calls no other component or service",
                                  "covered by REQ-DUR-077")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("REQ-DUR-077", out)

    # F8: the size cap counts the spec, not the Verifier's report or approvals.
    def test_size_cap_excludes_verification_and_approvals(self):
        self.repo.fill(self.cid)
        self.repo.set_section(self.cid, "Verification", "| row |\n" * 300)
        code, out = self.repo.run("check")
        self.assertNotIn("size cap", out)

    # F11: tightened side-effect heuristic: a comma is not a second assertion.
    def test_comma_is_not_a_second_assertion(self):
        reqs = VALID_REQS.replace("it raises ValueError · nothing is returned",
                                  "it raises ValueError, as expected")
        self.repo.fill(self.cid, reqs=reqs)
        code, out = self.repo.run("check")
        self.assertIn("side effects", out)


class ArchiveCarryOverTests(Base):
    # F9: known gaps and history reach the living spec.
    def test_archive_carries_known_gaps_and_history(self):
        self.init()
        cid = self.new()
        self.repo.fill(cid, gaps="- Non-UTF-8 files crash the command\n", design_and_tasks=DONE_TASKS)
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("approve", "plan", "--evidence", "ok")
        for status in ("implementing", "verifying", "verified"):
            self.repo.ok("advance", status)
        self.repo.ok("archive")
        cap = (self.repo.root / "specs/capabilities/duration/spec.md").read_text()
        self.assertIn(f"- Non-UTF-8 files crash the command ({cid})", cap)
        self.assertRegex(cap, rf"- {cid} — Parse durations \(\d{{4}}-\d\d-\d\d\): added REQ-DUR-001")
        self.assertLess(cap.index("## Known gaps"), cap.index("## Requirements"))
        self.assertLess(cap.index("## Change history"), cap.index("### REQ-DUR-001"))

    def test_none_is_not_carried_as_a_gap(self):
        self.init()
        cid = self.new()
        self.repo.fill(cid, design_and_tasks=DONE_TASKS)
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("approve", "plan", "--evidence", "ok")
        for status in ("implementing", "verifying", "verified"):
            self.repo.ok("advance", status)
        self.repo.ok("archive")
        cap = (self.repo.root / "specs/capabilities/duration/spec.md").read_text()
        self.assertNotIn("- None (", cap)

    # F11: status shows the living spec.
    def test_status_lists_living_spec(self):
        self.init()
        self.repo.write("specs/capabilities/duration/spec.md",
                        "---\ncapability: duration\nprefix: DUR\n---\n## Requirements\n"
                        "### REQ-DUR-001 A\n### REQ-DUR-002 B\n")
        out = self.repo.ok("status")
        self.assertIn("duration (DUR, 2 requirements)", out)


class ArchiveGapRoutingTests(Base):
    # Change 0004: archive carries each known gap only to the capability it concerns.
    CLI_REQS = VALID_REQS.replace("DUR", "CLI").replace("Parse hours and minutes", "Print hours and minutes")
    REMOVED_APR = "### REQ-APR-001 [REMOVED] Approvals are recorded\nReason: approvals are replaced.\n"
    LIVING_APR = (
        "---\ncapability: approvals\nprefix: APR\n---\n\n# Capability: approvals\n\n"
        "## Known gaps\n\n## Change history\n\n## Requirements\n\n"
        + VALID_REQS.replace("DUR", "APR").replace("Parse hours and minutes", "Approvals are recorded"))
    CLI_TASKS = """\
- [x] T3 REQ-CLI-001.S1 Print "1h30m"
  - test: tests/test_gaps.py::test_REQ_CLI_001_S1
  - red: AssertionError: None != 90
  - green: 1 passed
- [x] T4 REQ-CLI-001.N1 Reject "abc"
  - test: tests/test_gaps.py::test_REQ_CLI_001_N1
  - red: AssertionError: ValueError not raised
  - green: 1 passed
"""
    TESTS = "REQ_DUR_001_S1 REQ_DUR_001_N1 REQ_CLI_001_S1 REQ_CLI_001_N1"

    def archive_with(self, gap, approvals=False, removed=False, second="cli=CLI"):
        """Archive a verified duration + `second` change carrying `gap`; returns what the archive wrote."""
        self.init()
        prefix = second.split("=")[1]
        caps = ["--capability", "duration=DUR", "--capability", second]
        apr_path = self.repo.root / "specs/capabilities/approvals/spec.md"
        if approvals or removed:
            caps += ["--capability", "approvals=APR"]
            self.repo.write("specs/capabilities/approvals/spec.md", self.LIVING_APR)
        self.repo.ok("new", "gaps", "--title", "Gaps", *caps)
        cid = sorted(p.name for p in (self.repo.root / "specs" / "changes").iterdir() if p.is_dir())[-1]
        reqs = (VALID_REQS + "\n" + self.CLI_REQS.replace("CLI", prefix)
                + ("\n" + self.REMOVED_APR if removed else ""))
        self.repo.fill(cid, reqs=reqs, gaps=gap + "\n",
                       design_and_tasks=DONE_TASKS + self.CLI_TASKS.replace("CLI", prefix))
        self.repo.write("tests/test_gaps.py", self.TESTS.replace("CLI", prefix))
        self.repo.ok("approve", "plan", "--evidence", "ok")
        for status in ("implementing", "verifying", "verified"):
            self.repo.ok("advance", status)
        apr_before = apr_path.read_text() if apr_path.exists() else None
        self.repo.ok("archive")

        def read(name):
            path = self.repo.root / "specs/capabilities" / name / "spec.md"
            return path.read_text() if path.exists() else None
        return types.SimpleNamespace(
            cid=cid, dur=read("duration"), cli=read("cli"), apr=read("approvals"), apr_before=apr_before,
            folders=sorted(p.name for p in (self.repo.root / "specs/capabilities").iterdir() if p.is_dir()))

    def known_gaps(self, text):
        return re.search(r"^## Known gaps\n(.*?)(?=^## )", text, re.S | re.M).group(1).splitlines()

    def assertGap(self, text, line):
        self.assertIn(line, self.known_gaps(text))

    def assertNoLineWith(self, text, fragment):
        self.assertEqual([l for l in text.splitlines() if fragment in l], [])

    def assertOnce(self, text, line):
        self.assertEqual(text.splitlines().count(line), 1)

    # ---- REQ-ARC-001
    def test_REQ_ARC_001_S1_gap_naming_an_id_goes_to_that_capability_only(self):
        r = self.archive_with("- REQ-DUR-001.N1 is tested on Linux only")
        self.assertGap(r.dur, f"- REQ-DUR-001.N1 is tested on Linux only ({r.cid})")
        self.assertNoLineWith(r.cli, "tested on Linux only")

    def test_REQ_ARC_001_N3_touched_and_untouched_ids_go_to_the_touched_capability(self):
        r = self.archive_with("- REQ-DUR-001 waits for REQ-APR-001", approvals=True)
        self.assertGap(r.dur, f"- REQ-DUR-001 waits for REQ-APR-001 ({r.cid})")
        self.assertNoLineWith(r.cli, "waits for")
        self.assertEqual(r.apr, r.apr_before)

    def test_REQ_ARC_001_N1_gap_naming_only_an_untouched_id_goes_everywhere(self):
        r = self.archive_with("- REQ-APR-001 is not rechecked", approvals=True)
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- REQ-APR-001 is not rechecked ({r.cid})")
        self.assertEqual(r.apr, r.apr_before)

    def test_REQ_ARC_001_N2_gap_naming_an_unknown_prefix_goes_everywhere(self):
        r = self.archive_with("- REQ-ZZZ-001 is out of reach")
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- REQ-ZZZ-001 is out of reach ({r.cid})")
        self.assertEqual(r.folders, ["cli", "duration"])

    def test_REQ_ARC_001_N4_bare_and_lowercase_prefixes_do_not_route(self):
        r = self.archive_with("- DUR, CLI-001 and req-dur-001 are slow")
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- DUR, CLI-001 and req-dur-001 are slow ({r.cid})")

    def test_REQ_ARC_001_S2_gap_naming_nothing_goes_to_every_touched_capability(self):
        r = self.archive_with("- Output is not localized")
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- Output is not localized ({r.cid})")

    def test_REQ_ARC_001_B1_repeated_ids_of_two_capabilities_give_each_one_line(self):
        gap = "- REQ-DUR-001 and REQ-DUR-001.S1 depend on REQ-CLI-001"
        r = self.archive_with(gap)
        for text in (r.dur, r.cli):
            self.assertOnce(text, f"{gap} ({r.cid})")

    def test_REQ_ARC_001_B2_capability_touched_only_by_a_removal_gets_its_gap(self):
        r = self.archive_with("- REQ-APR-001 is gone", removed=True)
        self.assertGap(r.apr, f"- REQ-APR-001 is gone ({r.cid})")
        self.assertNoLineWith(r.dur, "is gone")
        self.assertNoLineWith(r.cli, "is gone")

    # ---- REQ-ARC-002
    def test_REQ_ARC_002_S1_tag_sends_the_gap_to_that_capability_with_the_tag_removed(self):
        r = self.archive_with("- Output is not localized (cli)")
        self.assertGap(r.cli, f"- Output is not localized ({r.cid})")
        self.assertNoLineWith(r.dur, "not localized")

    def test_REQ_ARC_002_N1_tag_naming_an_untouched_capability_is_kept_as_text(self):
        r = self.archive_with("- Output is not localized (approvals)", approvals=True)
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- Output is not localized (approvals) ({r.cid})")
        self.assertEqual(r.apr, r.apr_before)

    def test_REQ_ARC_002_N2_tag_list_with_one_untouched_name_is_kept_as_text(self):
        r = self.archive_with("- Output is not localized (cli, approvals)", approvals=True)
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- Output is not localized (cli, approvals) ({r.cid})")
        self.assertEqual(r.apr, r.apr_before)

    def test_REQ_ARC_002_N3_tag_at_the_start_of_the_gap_is_not_a_tag(self):
        r = self.archive_with("- (cli) Output is not localized")
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- (cli) Output is not localized ({r.cid})")

    def test_REQ_ARC_002_N4_capitalised_name_is_not_a_tag(self):
        r = self.archive_with("- Output is not localized (CLI)")
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- Output is not localized (CLI) ({r.cid})")

    def test_REQ_ARC_002_N5_gap_that_is_only_a_tag_is_not_a_tag(self):
        r = self.archive_with("- (cli)")
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- (cli) ({r.cid})")

    def test_REQ_ARC_002_N6_unrecognised_tag_still_routes_by_the_touched_id(self):
        r = self.archive_with("- REQ-DUR-001 is slow (approvals)", approvals=True)
        self.assertGap(r.dur, f"- REQ-DUR-001 is slow (approvals) ({r.cid})")
        self.assertNoLineWith(r.cli, "is slow")
        self.assertEqual(r.apr, r.apr_before)

    def test_REQ_ARC_002_S2_tag_wins_over_a_named_requirement_id(self):
        r = self.archive_with("- REQ-DUR-001 errors are printed by the cli layer (cli)")
        self.assertGap(r.cli, f"- REQ-DUR-001 errors are printed by the cli layer ({r.cid})")
        self.assertNoLineWith(r.dur, "printed by the cli layer")

    def test_REQ_ARC_002_S3_tag_before_a_period_is_removed_and_the_period_kept(self):
        r = self.archive_with("- Output is not localized (cli).")
        self.assertGap(r.cli, f"- Output is not localized. ({r.cid})")
        self.assertNoLineWith(r.dur, "not localized")

    def test_REQ_ARC_002_B1_two_name_tag_sends_the_gap_to_both_with_the_tag_removed(self):
        r = self.archive_with("- Units are English only (duration, cli)")
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- Units are English only ({r.cid})")
            self.assertNoLineWith(text, "(duration, cli)")

    def test_REQ_ARC_002_B2_tag_without_spaces_and_a_repeated_name_gives_each_one_line(self):
        r = self.archive_with("- Units are English only (duration,cli,cli)")
        for text in (r.dur, r.cli):
            self.assertOnce(text, f"- Units are English only ({r.cid})")

    def test_REQ_ARC_002_B3_tag_naming_a_capability_touched_only_by_a_removal(self):
        r = self.archive_with("- Its replacement is pending (approvals)", removed=True)
        self.assertGap(r.apr, f"- Its replacement is pending ({r.cid})")
        self.assertNoLineWith(r.dur, "replacement is pending")
        self.assertNoLineWith(r.cli, "replacement is pending")

    def test_REQ_ARC_002_N7_tag_shaped_name_mid_line_is_not_a_tag(self):
        r = self.archive_with("- Output (cli) is not localized")
        for text in (r.dur, r.cli):
            self.assertGap(text, f"- Output (cli) is not localized ({r.cid})")
            self.assertNotIn(f"- Output ({r.cid})", text.splitlines())

    # ---- amendment A1
    def test_REQ_ARC_001_B3_one_capability_under_two_prefixes_gets_each_line_once(self):
        r = self.archive_with("- Output is not localized", second="duration=DU2")
        self.assertOnce(r.dur, f"- Output is not localized ({r.cid})")
        self.assertEqual([l for l in r.dur.splitlines() if l.startswith(f"- {r.cid} — ")], [
            f"- {r.cid} — Gaps ({sdd.today()}): added REQ-DUR-001, added REQ-DU2-001"])
        self.assertEqual(r.folders, ["duration"])

    # ---- amendment A2
    def test_REQ_ARC_001_B4_gap_naming_one_of_two_prefixes_of_a_capability_lands_once(self):
        r = self.archive_with("- REQ-DUR-001 is slow", second="duration=DU2")
        self.assertOnce(r.dur, f"- REQ-DUR-001 is slow ({r.cid})")
        self.assertEqual(r.folders, ["duration"])

    # ---- amendment A3
    def test_REQ_ARC_001_B5_gaps_naming_each_of_two_prefixes_land_once_each(self):
        r = self.archive_with("- REQ-DUR-001 is slow\n- REQ-DU2-001 is slow", second="duration=DU2")
        self.assertOnce(r.dur, f"- REQ-DUR-001 is slow ({r.cid})")
        self.assertOnce(r.dur, f"- REQ-DU2-001 is slow ({r.cid})")
        self.assertEqual(r.folders, ["duration"])


# ---------------------------------------------------------------- v1 increment 1: amend

class AmendTests(Base):
    def setUp(self):
        super().setUp()
        self.init()
        self.cid = self.new()
        self.repo.fill(self.cid)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")

    def test_approval_locks_the_spec(self):
        self.assertRegex(self.repo.whole(self.cid), r"(?m)^spec_hash: [0-9a-f]{12}$")
        self.repo.ok("check")

    def test_spec_edit_after_approval_fails_check(self):
        amend(self.repo, self.cid)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("changed since it was approved", out)

    def test_known_gaps_edit_is_also_locked(self):
        self.repo.set_section(self.cid, "Known gaps", "- Huge numbers overflow\n")
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("changed since it was approved", out)

    def test_task_and_design_edits_are_not_locked(self):
        design = self.repo.holding(self.cid, "Design notes")
        design.write_text(design.read_text().replace("- Test command:", "- Approach: regex\n- Test command:", 1))
        tasks = self.repo.holding(self.cid, "Tasks")
        tasks.write_text(tasks.read_text().rstrip("\n") + "\n- [ ] T7 REQ-DUR-001.S1 Extra check\n")
        self.repo.ok("check")

    def test_approved_amendment_unlocks_and_relocks(self):
        amend(self.repo, self.cid)
        out = self.repo.ok("approve", "amend", "--evidence", "Operator: yes, cover empty strings")
        self.assertIn("amendment", out)
        self.repo.ok("check")
        self.assertIn("Operator: yes, cover empty strings", self.repo.whole(self.cid))

    def test_amend_requires_a_spec_change(self):
        code, out = self.repo.run("approve", "amend", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("nothing to amend", out)

    def test_amend_requires_a_log_entry(self):
        amend(self.repo, self.cid, log=False)
        code, out = self.repo.run("approve", "amend", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("## Amendments", out)

    def test_second_amendment_needs_a_second_log_entry(self):
        amend(self.repo, self.cid)
        self.repo.ok("approve", "amend", "--evidence", "first")
        self.repo.set_section(self.cid, "Known gaps", "- Huge numbers overflow\n")
        code, out = self.repo.run("approve", "amend", "--evidence", "second")
        self.assertEqual(code, 1)
        self.assertIn("## Amendments", out)

    def test_amend_refuses_an_amended_spec_that_fails_check(self):
        amend(self.repo, self.cid)
        path = self.repo.holding(self.cid, "Tasks")
        path.write_text(path.read_text().replace("- [ ] T9 REQ-DUR-001.N2 Reject empty", "- [ ] T9 Reject empty", 1))
        code, out = self.repo.run("approve", "amend", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("REQ-DUR-001.N2", out)
        self.assertEqual(self.repo.whole(self.cid).count("| amend |"), 0)
        code, out = self.repo.run("check")  # still locked: nothing was accepted
        self.assertIn("changed since it was approved", out)

    def test_changes_approved_before_locking_are_not_flagged(self):
        path = self.repo.main_file(self.cid)
        path.write_text(re.sub(r"(?m)^spec_hash: .*\n", "", path.read_text()))
        amend(self.repo, self.cid)
        self.repo.ok("check")


# ---------------------------------------------------------------- v1 increment 1: bug

DEFECT = """\
- Symptom: "1h 30m" returns 60 instead of 90
- Reproduce: parse_duration("1h 30m")
- Current behavior: returns 60
- Expected behavior: returns 90; spaces between parts are allowed
- Violates: REQ-DUR-001
- Root cause:
"""

MODIFIED_WITH_REGRESSION = VALID_REQS.replace(
    "### REQ-DUR-001 Parse hours and minutes", "### REQ-DUR-001 [MODIFIED] Parse hours and minutes"
).replace(
    "| N1 | validation |",
    "| R1 | happy | the string \"1h 30m\" | parse is called | it returns 90 |\n| N1 | validation |")

REGRESSION_TASKS = VALID_TASKS + "- [ ] T3 REQ-DUR-001.R1 Spaces between parts\n  - test:\n  - red:\n  - green:\n"


class BugTests(Base):
    def setUp(self):
        super().setUp()
        self.init()
        self.repo.write("specs/capabilities/duration/spec.md",
                        "---\ncapability: duration\nprefix: DUR\n---\n\n## Requirements\n\n" + VALID_REQS)
        self.repo.ok("new", "fix-spaces", "--title", "Spaces in durations", "--type", "defect",
                     "--capability", "duration=DUR")
        self.cid = "0001-fix-spaces"

    def fill_defect(self, defect=DEFECT, reqs=MODIFIED_WITH_REGRESSION, tasks=REGRESSION_TASKS):
        self.repo.set_section(self.cid, "Defect", defect)
        self.repo.fill(self.cid, reqs=reqs, design_and_tasks=tasks)

    def test_defect_change_has_a_defect_section(self):
        text = self.repo.whole(self.cid)
        self.assertIn("type: defect", text)
        for field in ("Symptom", "Reproduce", "Current behavior", "Expected behavior", "Violates", "Root cause"):
            self.assertIn(f"- {field}:", text)

    def test_feature_change_has_no_defect_section(self):
        self.repo.ok("new", "feature", "--title", "F", "--capability", "duration=DUR")
        self.assertNotIn("## Defect", self.repo.whole("0002-feature"))

    def test_valid_code_defect_passes(self):
        self.fill_defect()
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)

    def test_defect_fields_are_required(self):
        self.fill_defect(defect=DEFECT.replace("- Current behavior: returns 60", "- Current behavior:"))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("Current behavior", out)

    def test_defect_needs_a_regression_scenario(self):
        self.fill_defect(reqs=MODIFIED_WITH_REGRESSION.replace("| R1 |", "| S2 |"),
                         tasks=REGRESSION_TASKS.replace("REQ-DUR-001.R1", "REQ-DUR-001.S2"))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("needs a regression scenario", out)

    def test_violated_requirement_must_exist(self):
        self.fill_defect(defect=DEFECT.replace("Violates: REQ-DUR-001", "Violates: REQ-DUR-042"))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("REQ-DUR-042", out)

    def test_violated_requirement_must_be_restated_with_the_regression(self):
        second = (VALID_REQS.replace("REQ-DUR-001", "REQ-DUR-002")
                  .replace("| N1 | validation |",
                           "| R1 | happy | the string \"1h 30m\" | parse is called | it returns 90 |\n| N1 | validation |"))
        tasks = VALID_TASKS.replace("REQ-DUR-001", "REQ-DUR-002") + \
            "- [ ] T3 REQ-DUR-002.R1 Spaces\n  - test:\n  - red:\n  - green:\n"
        self.fill_defect(reqs=second, tasks=tasks)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("[MODIFIED]", out)

    def test_spec_gap_defect_with_new_requirement_passes(self):
        gap = DEFECT.replace("Violates: REQ-DUR-001", "Violates: spec gap — nothing says what spaces do")
        new_req = (VALID_REQS.replace("REQ-DUR-001", "REQ-DUR-002").replace("Parse hours and minutes", "Spaces")
                   .replace("| N1 | validation |",
                            "| R1 | happy | the string \"1h 30m\" | parse is called | it returns 90 |\n| N1 | validation |"))
        tasks = VALID_TASKS.replace("REQ-DUR-001", "REQ-DUR-002") + \
            "- [ ] T3 REQ-DUR-002.R1 Spaces\n  - test:\n  - red:\n  - green:\n"
        self.fill_defect(defect=gap, reqs=new_req, tasks=tasks)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)

    def test_violates_must_be_a_requirement_or_spec_gap(self):
        self.fill_defect(defect=DEFECT.replace("Violates: REQ-DUR-001", "Violates: the parser"))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("spec gap", out)

    def test_root_cause_is_required_before_verified(self):
        self.fill_defect(tasks=REGRESSION_TASKS.replace("- [ ]", "- [x]").replace(
            "  - test:\n  - red:\n  - green:\n",
            "  - test: tests/test_dur.py::t\n  - red: AssertionError: 60 != 90\n  - green: 1 passed\n"))
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1 REQ_DUR_001_R1")
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 1)
        self.assertIn("Root cause", out)
        self.repo.set_section(self.cid, "Defect", DEFECT.replace("- Root cause:", "- Root cause: the regex ignored spaces"))
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 0, out)


# ---------------------------------------------------------------- v1 increment 2: standard size

STD_TASKS = """\
- [ ] T1 REQ-DUR-001.S1 Parse "1h30m"
  - test:
  - red:
  - green:
- [ ] T2 REQ-DUR-001.N1 Reject "abc"
  - test:
  - red:
  - green:
"""
STD_DONE_TASKS = DONE_TASKS.split("## Tasks\n", 1)[1]


def set_file_section(path, name, body):
    text = path.read_text()
    pattern = re.compile(rf"(^## {re.escape(name)}\n)(.*?)(?=^## |\Z)", re.S | re.M)
    assert pattern.search(text), f"section {name} missing in {path.name}"
    path.write_text(pattern.sub(lambda m: m.group(1) + body + "\n", text, count=1))


class StandardTests(Base):
    def setUp(self):
        super().setUp()
        self.init()
        self.repo.ok("new", "durations", "--title", "Parse durations", "--size", "standard",
                     "--capability", "duration=DUR")
        self.cid = "0001-durations"
        self.dir = self.repo.root / "specs/changes" / self.cid

    def f(self, name):
        return self.dir / name

    def status_of(self):
        return re.search(r"^status: (\S+)", self.f("proposal.md").read_text(), re.M).group(1)

    def spec(self, reqs=VALID_REQS, gaps="- None\n", critic=True):
        set_file_section(self.f("spec.md"), "Requirements", reqs)
        set_file_section(self.f("spec.md"), "Known gaps", gaps)
        if critic:  # since increment 3, standard changes at internal+ need a Critic round
            set_file_section(self.f("clarifications.md"), "Clarifications", ROUND_DONE)

    def design(self, command="`python3 -m unittest`"):
        set_file_section(self.f("design.md"), "Approach", "- A regex over the string\n")
        set_file_section(self.f("design.md"), "Test strategy", f"- Unit tests\n- Test command: {command}\n")

    def tasks(self, body=STD_TASKS):
        set_file_section(self.f("tasks.md"), "Tasks", body)

    def to_designed(self):
        self.spec()
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec ok")
        self.design()
        self.repo.ok("advance", "designed")

    def to_verifying(self, tests=True):
        self.to_designed()
        self.tasks(STD_DONE_TASKS)
        self.repo.ok("approve", "plan", "--evidence", "Operator: plan ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        if tests:
            self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        # since REQ-APR-001, the results gate needs the Verifier's PASS verdict
        set_file_section(self.f("verification.md"), "Verification", "Verdict: PASS\n")

    # layout
    def test_new_standard_creates_a_change_folder(self):
        for name in ("proposal.md", "spec.md", "design.md", "tasks.md", "verification.md"):
            self.assertTrue(self.f(name).exists(), name)
        self.assertFalse(self.f("spec-delta.md").exists())  # REQ-CHG-001: spec.md at every size
        text = self.f("proposal.md").read_text()
        self.assertIn("size: standard", text)
        self.assertIn("status: draft", text)
        self.assertEqual((self.repo.root / "specs/.sdd/active").read_text().strip(), self.cid)

    def test_full_size_is_still_not_available(self):
        code, out = self.repo.run("new", "big", "--title", "Big", "--size", "full")
        self.assertEqual(code, 1)
        self.assertIn("not available", out)

    def test_defect_section_goes_into_the_proposal(self):
        self.repo.ok("new", "fix", "--title", "Fix", "--size", "standard", "--type", "defect")
        self.assertIn("## Defect", (self.repo.root / "specs/changes/0002-fix/proposal.md").read_text())

    # check across files
    def test_check_reads_the_change_across_files(self):
        self.spec()
        self.design()
        self.tasks()
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertIn("REQ-DUR-001", out)

    def test_check_finds_coverage_gaps_in_spec_delta(self):
        self.spec(reqs=VALID_REQS.replace("- N/A dependency: the parser calls no other component or service\n", ""))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("dependency", out)

    def test_standard_size_cap_is_400_lines(self):
        self.spec()
        filler = "".join(f"- note {i}\n" for i in range(310))  # 310: the Topics table takes 12 lines
        set_file_section(self.f("design.md"), "Approach", filler)
        code, out = self.repo.run("check")
        self.assertNotIn("size cap", out)
        set_file_section(self.f("design.md"), "Approach", filler + "".join(f"- more {i}\n" for i in range(80)))
        code, out = self.repo.run("check")
        self.assertIn("size cap", out)
        self.assertIn("400", out)

    def test_standard_size_cap_excludes_task_file(self):
        self.spec()
        self.design()
        self.tasks()
        _, before = self.repo.run("status", "--json")
        self.tasks(STD_TASKS + "  - detail: recorded assertion output\n" * 450)
        code, out = self.repo.run("check", "--stage", "plan")
        self.assertEqual(code, 0, out)
        self.assertNotIn("size cap", out)
        _, after = self.repo.run("status", "--json")
        self.assertEqual(json.loads(after)["change"]["lines"],
                         json.loads(before)["change"]["lines"])

    # gate 1: spec
    def test_spec_gate_locks_the_spec(self):
        self.spec()
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec ok")
        self.assertEqual(self.status_of(), "spec-approved")
        self.assertRegex(self.f("proposal.md").read_text(), r"(?m)^spec_hash: [0-9a-f]{12}$")
        set_file_section(self.f("spec.md"), "Known gaps", "- Overflow\n")
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("changed since it was approved", out)

    def test_spec_gate_does_not_need_tasks_or_design(self):
        self.spec()
        self.repo.ok("approve", "spec", "--evidence", "ok")

    def test_spec_gate_refuses_check_errors(self):
        code, out = self.repo.run("approve", "spec", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertEqual(self.status_of(), "draft")

    def test_spec_gate_refuses_open_questions(self):
        self.spec(reqs=VALID_REQS.replace("minutes.", "minutes. [NEEDS CLARIFICATION: seconds?]"))
        code, out = self.repo.run("approve", "spec", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("open question", out)

    def test_spec_gate_is_for_standard_only(self):
        self.repo.ok("new", "small", "--title", "Small", "--capability", "duration=DUR")
        self.repo.fill("0002-small")
        code, out = self.repo.run("approve", "spec", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("approve plan", out)

    def test_clarifying_is_a_draft_step_before_the_spec_gate(self):
        self.spec()
        self.repo.ok("advance", "clarifying")
        self.assertEqual(self.status_of(), "clarifying")
        self.repo.ok("approve", "spec", "--evidence", "ok")
        self.assertEqual(self.status_of(), "spec-approved")

    # design
    def test_design_and_tasks_stay_editable_after_the_spec_gate(self):
        self.spec()
        self.repo.ok("approve", "spec", "--evidence", "ok")
        self.design()
        self.tasks()
        self.repo.ok("check")

    def test_designed_requires_a_test_command(self):
        self.spec()
        self.repo.ok("approve", "spec", "--evidence", "ok")
        self.design(command="")
        code, out = self.repo.run("advance", "designed")
        self.assertEqual(code, 1)
        self.assertIn("Test command", out)
        self.assertEqual(self.status_of(), "spec-approved")

    # gate 2: plan
    def test_plan_gate_comes_after_design(self):
        self.spec()
        self.repo.ok("approve", "spec", "--evidence", "ok")
        self.design()
        self.tasks()
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("designed", out)

    def test_plan_gate_after_design(self):
        self.to_designed()
        self.tasks()
        self.repo.ok("approve", "plan", "--evidence", "Operator: plan ok")
        self.assertEqual(self.status_of(), "planned")

    def test_plan_gate_refuses_a_spec_changed_since_its_gate(self):
        self.to_designed()
        self.tasks()
        set_file_section(self.f("spec.md"), "Known gaps", "- Overflow\n")
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("changed since it was approved", out)

    def test_amend_works_while_designing(self):
        self.to_designed()
        set_file_section(self.f("spec.md"), "Known gaps", "- Overflow\n")
        set_file_section(self.f("proposal.md"), "Amendments", "- A1 2026-10-08: overflow found → known gap\n")
        self.repo.ok("approve", "amend", "--evidence", "Operator: accept the gap")
        self.assertEqual(self.status_of(), "designed")
        self.repo.ok("check")

    # gate 3: results
    def test_verified_needs_the_results_gate(self):
        self.to_verifying()
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 1)
        self.assertIn("approve results", out)
        self.repo.ok("approve", "results", "--evidence", "Operator: verification accepted")
        self.assertEqual(self.status_of(), "verified")

    def test_results_gate_refuses_a_failing_verify_check(self):
        self.to_verifying(tests=False)
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("no test", out)
        self.assertEqual(self.status_of(), "verifying")

    def test_results_gate_is_for_standard_only(self):
        self.repo.ok("new", "small", "--title", "Small", "--capability", "duration=DUR")
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("advance verified", out)

    # integrity
    def test_each_passed_gate_needs_its_approval_record(self):
        self.spec()
        self.design()
        self.tasks()
        path = self.f("proposal.md")
        path.write_text(path.read_text().replace("status: draft", "status: planned"))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("no spec approval", out)
        self.assertIn("no plan approval", out)

    def test_cannot_skip_the_spec_gate_by_advancing(self):
        self.spec()
        code, out = self.repo.run("advance", "designed")
        self.assertEqual(code, 1)
        self.assertIn("approve spec", out)

    # archive and status
    def test_archive_merges_and_moves_the_folder(self):
        self.to_verifying()
        self.repo.ok("approve", "results", "--evidence", "ok")
        self.repo.ok("archive")
        cap = (self.repo.root / "specs/capabilities/duration/spec.md").read_text()
        self.assertIn("### REQ-DUR-001 Parse hours and minutes", cap)
        archived = self.repo.root / "specs/archive" / self.cid
        self.assertTrue((archived / "proposal.md").exists())
        self.assertTrue((archived / "tasks.md").exists())
        self.assertFalse(self.dir.exists())

    def test_status_reports_standard_changes(self):
        self.spec()
        data = json.loads(self.repo.ok("status", "--json"))
        self.assertEqual(data["change"]["size"], "standard")
        self.assertEqual(data["change"]["cap"], 400)
        self.assertIn("approve", data["next"])
        self.assertEqual(data["in_flight"][0]["id"], self.cid)

    def test_next_step_after_each_gate(self):
        self.spec()
        self.repo.ok("approve", "spec", "--evidence", "ok")
        self.assertIn("design", json.loads(self.repo.ok("status", "--json"))["next"])
        self.design()
        self.repo.ok("advance", "designed")
        self.assertIn("tasks", json.loads(self.repo.ok("status", "--json"))["next"])


# ---------------------------------------------------------------- v1 increment 3: clarify + Spec Critic

ROUND_DONE = """\
### Round 1 — 2026-10-08 · Critic: same session

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-DUR-001 | issues | F1, F2 |

- F1 [coverage] REQ-DUR-001: no scenario for an empty string → fixed: N2 added
- F2 [ambiguity] REQ-DUR-001: is "90" minutes? → Q1
- Q1 Should "90" (no unit) count as minutes? A) yes B) no, reject — recommended: B
  - Answer: B — reject (operator, 2026-10-08)
"""


class ClarifyMiniTests(Base):
    def setUp(self):
        super().setUp()
        self.init()
        self.cid = self.new()
        self.repo.fill(self.cid)

    def clar(self, body):
        self.repo.set_section(self.cid, "Clarifications", body)

    def test_mini_spec_has_a_clarifications_section(self):
        self.assertIn("## Clarifications", self.repo.whole(self.cid))

    def test_round_command_lists_every_requirement(self):
        out = self.repo.ok("round")
        self.assertIn("Round 1", out)
        text = self.repo.whole(self.cid)
        self.assertRegex(text, r"### Round 1 — \d{4}-\d\d-\d\d · Critic: same session")
        self.assertIn("| REQ-DUR-001 | ? |", text)

    def test_round_numbers_increment_and_fresh_is_recorded(self):
        self.repo.ok("round")
        self.repo.ok("round", "--fresh")
        self.assertRegex(self.repo.whole(self.cid), r"### Round 2 — .* · Critic: fresh session")

    def test_round_needs_requirements(self):
        self.repo.set_section(self.cid, "Requirements", "")
        code, out = self.repo.run("round")
        self.assertEqual(code, 1)
        self.assertIn("requirements", out)

    def test_round_only_before_the_gate(self):
        self.repo.ok("approve", "plan", "--evidence", "ok")
        code, out = self.repo.run("round")
        self.assertEqual(code, 1)
        self.assertIn("amend", out)

    def test_complete_round_passes_check(self):
        self.clar(ROUND_DONE)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)

    def test_unaudited_requirement_fails_check(self):
        self.repo.ok("round")
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("verdict", out)

    def test_open_finding_fails_check(self):
        self.clar(ROUND_DONE.replace(" → fixed: N2 added", ""))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("F1", out)

    def test_rejected_finding_needs_a_reason(self):
        self.clar(ROUND_DONE.replace("→ fixed: N2 added", "→ rejected:"))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("F1", out)

    def test_finding_waiting_on_an_unanswered_question_is_open(self):
        self.clar(ROUND_DONE.replace("  - Answer: B — reject (operator, 2026-10-08)\n", "  - Answer: pending\n"))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("F2", out)
        self.assertIn("1 open question", out)

    def test_unknown_finding_type_fails(self):
        self.clar(ROUND_DONE.replace("[ambiguity]", "[vibes]"))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1)
        self.assertIn("vibes", out)

    def _extra_questions(self, last, first=2, answer_last=True):
        out = ""
        for i in range(first, last + 1):
            ans = "A (operator)" if (i < last or answer_last) else "pending"
            out += f"- Q{i} Question {i}? A) x B) y — recommended: A\n  - Answer: {ans}\n"
        return out

    def test_REQ_ORC_012_S1_six_answered_questions_pass(self):
        self.clar(ROUND_DONE + self._extra_questions(6))
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertNotIn("questions:", out)
        self.assertNotIn("at most", out)

    def test_REQ_ORC_012_N1_sixth_unanswered_question_is_only_open(self):
        self.clar(ROUND_DONE + self._extra_questions(6, answer_last=False))
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertIn("1 open question", out)
        self.assertNotIn("questions:", out)
        self.assertNotIn("at most", out)

    def test_REQ_ORC_012_B1_twenty_answered_questions_pass(self):
        self.clar(ROUND_DONE + self._extra_questions(20))
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertNotIn("questions:", out)
        self.assertNotIn("at most", out)

    def test_REQ_ORC_012_S2_round_command_names_no_question_limit(self):
        code, out = self.repo.run("round")
        self.assertEqual(code, 0, out)
        self.assertTrue(out.strip().endswith("then findings and the substantive questions"), out)
        self.assertNotIn("at most", out)
        text = self.repo.whole(self.cid)
        self.assertIn("Questions (substantive only, any number)", text)
        self.assertNotIn("at most", text[text.index("### Round 1"):])

    def test_clarifications_are_not_locked_or_counted(self):
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.clar(ROUND_DONE + "\n" * 300)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertNotIn("size cap", out)

    def test_internal_mini_plan_gate_needs_no_round(self):
        self.repo.ok("approve", "plan", "--evidence", "ok")


class ClarifyGateTests(Base):
    def standard(self, level="internal"):
        self.init(level)
        self.repo.ok("new", "durations", "--title", "Parse durations", "--size", "standard",
                     "--capability", "duration=DUR")
        self.dir = self.repo.root / "specs/changes/0001-durations"
        set_file_section(self.dir / "spec.md", "Requirements", VALID_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")

    def test_standard_folder_has_clarifications_file(self):
        self.standard()
        self.assertIn("## Clarifications", (self.dir / "clarifications.md").read_text())

    def test_standard_spec_gate_requires_a_critic_round(self):
        self.standard()
        code, out = self.repo.run("approve", "spec", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("Critic round", out)
        self.assertIn("sdd clarify", out)

    def test_standard_spec_gate_passes_after_a_complete_round(self):
        self.standard()
        set_file_section(self.dir / "clarifications.md", "Clarifications", ROUND_DONE)
        self.repo.ok("approve", "spec", "--evidence", "ok")

    def test_round_moves_a_standard_draft_to_clarifying(self):
        self.standard()
        self.repo.ok("round")
        self.assertIn("status: clarifying", (self.dir / "proposal.md").read_text())
        self.assertIn("| REQ-DUR-001 | ? |", (self.dir / "clarifications.md").read_text())

    def test_requirement_added_after_the_round_needs_a_new_round(self):
        self.standard()
        set_file_section(self.dir / "clarifications.md", "Clarifications", ROUND_DONE)
        second = VALID_REQS.replace("REQ-DUR-001", "REQ-DUR-002").replace("Parse hours and minutes", "Seconds")
        set_file_section(self.dir / "spec.md", "Requirements", VALID_REQS + "\n" + second)
        code, out = self.repo.run("approve", "spec", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("REQ-DUR-002", out)
        self.assertIn("latest Critic round", out)

    def test_prototype_standard_needs_no_round(self):
        self.standard("prototype")
        set_file_section(self.dir / "spec.md", "Requirements",
                         VALID_REQS.split("| N1 |")[0].rstrip() + "\n")
        set_file_section(self.dir / "spec.md", "Known gaps", "- Invalid strings not rejected\n")
        self.repo.ok("approve", "spec", "--evidence", "ok")

    def test_production_mini_plan_gate_requires_a_round(self):
        self.init("production")
        cid = self.new()
        reqs = VALID_REQS.replace("- N/A state:", "- N/A boundary: the parser accepts any length of input\n"
                                  "- N/A access: the parser is a local pure function\n- N/A state:")
        self.repo.fill(cid, reqs=reqs)
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 1)
        self.assertIn("Critic round", out)
        self.repo.set_section(cid, "Clarifications", ROUND_DONE.replace("same session", "fresh session"))
        self.repo.ok("approve", "plan", "--evidence", "ok")

    def test_same_session_round_at_production_warns(self):
        self.init("production")
        cid = self.new()
        self.repo.fill(cid)
        self.repo.set_section(cid, "Clarifications", ROUND_DONE)
        code, out = self.repo.run("check")
        self.assertIn("fresh session", out)

    def test_status_suggests_clarify_before_the_spec_gate(self):
        self.standard()
        data = json.loads(self.repo.ok("status", "--json"))
        self.assertIn("sdd clarify", data["next"])
        set_file_section(self.dir / "clarifications.md", "Clarifications", ROUND_DONE)
        data = json.loads(self.repo.ok("status", "--json"))
        self.assertIn("approve", data["next"])


# ---------------------------------------------------------------- change 0001-approval-integrity (REQ-APR-*)

def fingerprint_in(text):
    match = re.search(r"(?m)^fingerprint: ([0-9a-f]{12})$", text)
    return match.group(1) if match else None


def last_approval_row(text):
    rows = [l for l in text.split("## Approvals", 1)[1].splitlines()
            if l.startswith("| ") and not l.startswith("| Gate") and not l.startswith("| ---")]
    return rows[-1] if rows else ""


class VerdictStandardTests(Base):
    """REQ-APR-001: the standard results gate reads the Verifier's verdict."""

    def setUp(self):
        super().setUp()
        self.init()
        self.repo.ok("new", "durations", "--title", "Parse durations", "--size", "standard",
                     "--capability", "duration=DUR")
        self.dir = self.repo.root / "specs/changes/0001-durations"
        set_file_section(self.dir / "spec.md", "Requirements", VALID_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        set_file_section(self.dir / "clarifications.md", "Clarifications", ROUND_DONE)
        self.repo.ok("approve", "spec", "--evidence", "ok")
        set_file_section(self.dir / "design.md", "Test strategy", "- Test command: `python3 -m unittest`\n")
        self.repo.ok("advance", "designed")
        set_file_section(self.dir / "tasks.md", "Tasks", STD_DONE_TASKS)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")

    def verification(self, body):
        set_file_section(self.dir / "verification.md", "Verification", body)

    def status_of(self):
        return re.search(r"^status: (\S+)", (self.dir / "proposal.md").read_text(), re.M).group(1)

    def results_rows(self):
        return (self.dir / "proposal.md").read_text().count("| results |")

    def accepted(self):
        out = self.repo.ok("approve", "results", "--evidence", "ok")
        self.assertEqual(self.status_of(), "verified")
        self.assertEqual(self.results_rows(), 1)
        return out

    def refused(self, *expected):
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 1, out)
        for text in expected:
            self.assertIn(text, out)
        self.assertEqual(self.status_of(), "verifying")
        self.assertEqual(self.results_rows(), 0)
        return out

    def test_REQ_APR_001_S1_pass_verdict_accepted(self):
        self.verification("- Tests: 2 passed\n\nVerdict: PASS\n")
        self.accepted()

    def test_REQ_APR_001_R1_gaps_verdict_refused(self):
        self.verification("- Tests: 2 passed\n\nVerdict: GAPS — F1 open: weak test for N1\n")
        self.refused("GAPS — F1 open")

    def test_REQ_APR_001_N1_no_verdict_refused(self):
        self.verification("- Tests: 2 passed\n")
        self.refused("no verdict")

    def test_REQ_APR_001_N2_unknown_verdict_refused(self):
        self.verification("Verdict: maybe\n")
        self.refused("PASS", "GAPS", "maybe")

    def test_REQ_APR_001_B1_lowercase_with_trailing_text_accepted(self):
        self.verification("Verdict: pass — 0 findings\n")
        self.accepted()

    def test_REQ_APR_001_B2_emphasised_later_gaps_refused(self):
        self.verification("Verdict: PASS\n\n**Verdict:** GAPS — F3\n")
        self.refused("GAPS")

    def test_REQ_APR_001_B3_verdict_in_code_block_ignored(self):
        self.verification("Verdict: PASS\n\n```\nVerdict: GAPS\n```\n")
        self.accepted()

    def test_REQ_APR_001_B4_numbered_dot_gaps_after_pass_refused(self):
        self.verification("Verdict: PASS\n\n1. Verdict: GAPS — F4\n")
        self.refused("GAPS — F4")

    def test_REQ_APR_001_B5_numbered_paren_gaps_after_pass_refused(self):
        self.verification("Verdict: PASS\n\n1) Verdict: GAPS — F4\n")
        self.refused("GAPS — F4")

    def test_REQ_APR_001_B6_table_row_is_not_a_verdict(self):
        self.verification("Verdict: GAPS — F1\n\n| Verdict | PASS |\n| --- | --- |\n")
        self.refused("GAPS — F1")

    def test_REQ_APR_001_B7_mid_line_mention_is_not_a_verdict(self):
        self.verification("Verdict: GAPS — F1\n\nThe final Verdict: PASS was expected\n")
        self.refused("GAPS — F1")

    def test_REQ_APR_001_B8_commented_verdict_is_not_a_verdict(self):
        self.verification("Verdict: GAPS — F1\n\n<!-- reviewer draft\nVerdict: PASS\nend of draft -->\n")
        self.refused("GAPS — F1")

    def test_REQ_APR_001_N3_latest_gaps_after_pass_refused(self):
        self.verification("Verdict: PASS\n\nVerdict: GAPS — F2\n")
        self.refused("GAPS — F2")

    def test_REQ_APR_001_S2_latest_pass_after_gaps_accepted(self):
        self.verification("Verdict: GAPS\n\nVerdict: PASS\n")
        self.accepted()

    def test_REQ_APR_001_N6_passed_is_an_unknown_verdict(self):
        self.verification("- Tests: 2 passed\n\nVerdict: PASSED\n")
        self.refused("PASS", "GAPS", "PASSED")

    def test_REQ_APR_001_N4_missing_verification_file_refused(self):
        (self.dir / "verification.md").unlink()
        self.refused("no verdict")


class VerdictMiniTests(Base):
    """REQ-APR-001: the mini verified step reads the Verifier's verdict."""

    def setUp(self):
        super().setUp()
        self.init()
        self.cid = self.new()
        self.repo.fill(self.cid, design_and_tasks=DONE_TASKS)
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")

    def status_of(self):
        return re.search(r"^status: (\S+)", self.repo.whole(self.cid), re.M).group(1)

    def refused(self, verification, expected):
        self.repo.set_section(self.cid, "Verification", verification)
        before = self.repo.whole(self.cid)
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 1, out)
        self.assertIn(expected, out)
        self.assertEqual(self.status_of(), "verifying")
        self.assertEqual(self.repo.whole(self.cid), before)

    def test_REQ_APR_001_S3_mini_pass_accepted(self):
        self.repo.set_section(self.cid, "Verification", "Verdict: PASS\n")
        self.repo.ok("advance", "verified")
        self.assertEqual(self.status_of(), "verified")

    def test_REQ_APR_001_R2_mini_gaps_refused(self):
        self.refused("Verdict: GAPS — weak N1\n", "GAPS")

    def test_REQ_APR_001_N5_mini_no_verdict_refused(self):
        self.refused("- Tests: 2 passed\n", "no verdict")


class ConstitutionTests(Base):
    """Shared helpers for REQ-APR-002 and REQ-APR-003."""

    def setUp(self):
        super().setUp()
        self.init()
        self.c = self.repo.root / "specs/constitution.md"

    def approve(self):
        return self.repo.ok("approve", "constitution", "--evidence", "Operator: ok")

    def edit(self, old, new):
        text = self.c.read_text()
        assert old in text, old
        self.c.write_text(text.replace(old, new, 1))

    def add_rule(self):
        self.edit("## Approvals", "10. Anything goes.\n\n## Approvals")

    def status(self):
        return self.repo.ok("status")

    def status_json(self):
        return json.loads(self.repo.ok("status", "--json"))

    def as_earlier_version(self, level="internal"):
        """A constitution approved before fingerprints existed."""
        self.edit("approved: no", "approved: yes")
        if level != "internal":
            self.edit("assurance: internal", f"assurance: {level}")
        self.edit("| --- | --- | --- |", "| --- | --- | --- |\n| constitution | 2026-10-01 | old approval |")

    def mini_ready(self, slug="demo"):
        self.repo.ok("new", slug, "--title", "Demo", "--capability", "duration=DUR")
        cid = sorted(p.name for p in (self.repo.root / "specs/changes").iterdir() if p.is_dir())[-1]
        self.repo.fill(cid)
        return cid

    def assurance_of(self, cid):
        return re.search(r"^assurance: (\S+)", self.repo.whole(cid), re.M).group(1)


class ConstitutionFingerprintTests(ConstitutionTests):
    """REQ-APR-002: constitution changes after approval are detected."""

    def test_REQ_APR_002_S1_approval_records_fingerprint(self):
        self.approve()
        text = self.c.read_text()
        fp = fingerprint_in(text)
        self.assertIsNotNone(fp)
        self.assertIn("approved_level: internal", text)
        self.assertTrue(last_approval_row(text).endswith(f"· fingerprint {fp} · level internal |"))
        self.assertNotIn("changed since approval", self.status())

    def test_REQ_APR_002_R1_status_reports_change(self):
        self.approve()
        self.add_rule()
        out = self.status()
        self.assertIn("changed since approval", out)
        self.assertIn("sdd approve", out)
        data = self.status_json()
        self.assertTrue(data["constitution_changed"])
        self.assertTrue(data["constitution_approved"])

    def test_REQ_APR_002_N1_plan_gate_refused_while_changed(self):
        self.approve()
        cid = self.mini_ready()
        self.add_rule()
        before = self.repo.whole(cid)
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 1, out)
        self.assertIn("changed since approval", out)
        self.assertEqual(self.repo.whole(cid), before)

    def test_REQ_APR_002_N5_check_fails_while_changed(self):
        self.approve()
        self.mini_ready()
        self.add_rule()
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        self.assertIn("changed since approval", out)

    def test_REQ_APR_002_N6_advance_verified_refused_while_changed(self):
        self.approve()
        cid = self.mini_ready()
        self.repo.fill(cid, design_and_tasks=DONE_TASKS)
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.set_section(cid, "Verification", "Verdict: PASS\n")
        self.add_rule()
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 1, out)
        self.assertIn("changed since approval", out)
        self.assertIn("status: verifying", self.repo.whole(cid))

    def test_REQ_APR_002_S2_reapproval_clears_change(self):
        self.approve()
        self.add_rule()
        self.approve()
        text = self.c.read_text()
        row = last_approval_row(text)
        self.assertIn("| constitution (re-approval) |", row)
        self.assertIn(f"· fingerprint {fingerprint_in(text)} ·", row)
        self.assertNotIn("changed since approval", self.status())

    def test_REQ_APR_002_N2_unchanged_reapproval_refused(self):
        self.approve()
        before = self.c.read_text()
        code, out = self.repo.run("approve", "constitution", "--evidence", "again")
        self.assertEqual(code, 1, out)
        self.assertIn("nothing changed since approval", out)
        self.assertEqual(self.c.read_text(), before)

    def test_REQ_APR_002_N3_edited_fingerprint_reported(self):
        self.approve()
        self.edit(f"fingerprint: {fingerprint_in(self.c.read_text())}", "fingerprint: 000000000000")
        before = self.c.read_text()
        self.assertIn("changed since approval", self.status())
        self.assertEqual(self.c.read_text(), before)

    def test_REQ_APR_002_N7_deleted_fingerprint_reported(self):
        self.approve()
        self.edit(f"fingerprint: {fingerprint_in(self.c.read_text())}\n", "")
        before = self.c.read_text()
        self.assertIn("changed since approval", self.status())
        self.assertEqual(self.c.read_text(), before)

    def test_REQ_APR_002_N8_broken_front_matter_reported(self):
        self.approve()
        lines = self.c.read_text().splitlines(keepends=True)
        self.c.write_text("".join(l for i, l in enumerate(lines) if not (l == "---\n" and i < 8)))
        before = self.c.read_text()
        self.assertIn("changed since approval", self.status())
        self.assertEqual(self.c.read_text(), before)

    def test_REQ_APR_002_B1_blank_lines_and_comments_ignored(self):
        self.approve()
        self.edit("## Approvals", "\n\n<!-- a reviewer's note -->\n\n## Approvals")
        before = self.c.read_text()
        self.assertNotIn("changed since approval", self.status())
        self.assertEqual(self.c.read_text(), before)

    def test_REQ_APR_002_B2_extra_whitespace_ignored(self):
        self.approve()
        self.edit("No production code", "No  production   code")
        before = self.c.read_text()
        self.assertNotIn("changed since approval", self.status())
        self.assertEqual(self.c.read_text(), before)

    def test_REQ_APR_002_B4_rewrapped_rule_is_a_change(self):
        self.approve()
        self.edit("No production code without", "No production code\nwithout")
        before = self.c.read_text()
        self.assertIn("changed since approval", self.status())
        self.assertEqual(self.c.read_text(), before)

    def test_REQ_APR_002_B3_hand_added_row_ignored(self):
        self.approve()
        self.edit("| --- | --- | --- |", "| --- | --- | --- |\n| constitution | 2026-10-12 | hand-written |")
        before = self.c.read_text()
        self.assertNotIn("changed since approval", self.status())
        self.assertEqual(self.c.read_text(), before)

    def test_REQ_APR_002_N4_earlier_version_not_flagged(self):
        self.as_earlier_version()
        self.add_rule()
        before = self.c.read_text()
        self.assertNotIn("changed since approval", self.status())
        self.assertEqual(self.c.read_text(), before)

    def test_REQ_APR_002_S3_earlier_version_gets_fingerprint(self):
        self.as_earlier_version()
        self.approve()
        text = self.c.read_text()
        self.assertIsNotNone(fingerprint_in(text))
        self.assertIn(f"· fingerprint {fingerprint_in(text)} ·", last_approval_row(text))
        self.assertNotIn("changed since approval", self.status())

    def test_REQ_APR_002_N9_quoted_older_note_is_ignored(self):
        self.approve()
        self.edit("assurance: internal", "assurance: production")
        self.repo.ok("approve", "constitution", "--evidence",
                     "Operator: raise it (previous note: · fingerprint 0123456789ab · level prototype)")
        self.assertNotIn("changed since approval", self.status())
        self.assertEqual(self.status_json()["assurance"], "production")
        self.repo.ok("new", "demo", "--title", "Demo")
        self.assertEqual(self.assurance_of("0001-demo"), "production")

    def test_REQ_APR_002_N10_newest_fingerprinted_row_is_the_reference(self):
        self.approve()
        self.edit(f"fingerprint: {fingerprint_in(self.c.read_text())}\n", "")
        self.c.write_text(self.c.read_text().rstrip("\n") + "\n| constitution | 2026-10-12 | hand-written |\n")
        before = self.c.read_text()
        self.assertIn("changed since approval", self.status())
        self.assertEqual(self.c.read_text(), before)

    def test_REQ_APR_002_S5_front_matter_fingerprint_is_the_fallback(self):
        self.approve()
        text = self.c.read_text()
        self.c.write_text("\n".join(l for l in text.splitlines() if "· fingerprint " not in l) + "\n")
        self.edit("assurance: internal", "assurance: prototype")
        out = self.status()
        self.assertIn("changed since approval", out)
        self.assertIn("internal (prototype pending approval)", out)
        self.repo.ok("new", "demo", "--title", "Demo")
        self.assertEqual(self.assurance_of("0001-demo"), "internal")

    def test_REQ_APR_002_S4_never_approved_blocks_nothing(self):
        cid = self.mini_ready()
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.assertIn("status: planned", self.repo.whole(cid))


class ApprovedLevelTests(ConstitutionTests):
    """REQ-APR-003: the approved assurance level stays in force."""

    def test_REQ_APR_003_S1_approved_level_applies(self):
        self.approve()
        self.repo.ok("new", "demo", "--title", "Demo")
        self.assertEqual(self.assurance_of("0001-demo"), "internal")

    def test_REQ_APR_003_R1_lowered_level_not_in_force(self):
        self.approve()
        self.edit("assurance: internal", "assurance: prototype")
        self.repo.ok("new", "demo", "--title", "Demo")
        self.assertEqual(self.assurance_of("0001-demo"), "internal")
        self.assertIn("internal (prototype pending approval)", self.status())
        data = self.status_json()
        self.assertEqual(data["assurance"], "internal")
        self.assertEqual(data["assurance_pending"], "prototype")

    def test_REQ_APR_003_N3_explicit_lower_level_refused_while_pending(self):
        self.approve()
        self.edit("assurance: internal", "assurance: prototype")
        code, out = self.repo.run("new", "demo", "--title", "Demo", "--assurance", "prototype")
        self.assertEqual(code, 1, out)
        self.assertIn("lower than the project level 'internal'", out)
        self.assertFalse((self.repo.root / "specs/changes/0001-demo").exists())

    def test_REQ_APR_003_S2_reapproval_records_lowering(self):
        self.approve()
        self.edit("assurance: internal", "assurance: prototype")
        self.approve()
        self.assertTrue(last_approval_row(self.c.read_text())
                        .endswith("· assurance lowered internal → prototype |"))
        self.repo.ok("new", "demo", "--title", "Demo")
        self.assertEqual(self.assurance_of("0001-demo"), "prototype")

    def test_REQ_APR_003_N1_invalid_or_missing_level_refused(self):
        self.approve()
        for broken in ("assurance: sloppy\n", ""):
            with self.subTest(broken=broken or "(deleted)"):
                text = self.c.read_text()
                self.c.write_text(re.sub(r"(?m)^assurance: .*\n", broken, text, count=1))
                before = self.c.read_text()
                code, out = self.repo.run("approve", "constitution", "--evidence", "ok")
                self.assertEqual(code, 1, out)
                for level in ("prototype", "internal", "production", "critical"):
                    self.assertIn(level, out)
                self.assertEqual(self.c.read_text(), before)
                data = self.status_json()
                self.assertEqual(data["assurance"], "internal")
                self.c.write_text(text)

    def test_REQ_APR_003_B1_raised_level_not_in_force(self):
        self.approve()
        self.edit("assurance: internal", "assurance: production")
        self.repo.ok("new", "demo", "--title", "Demo")
        self.assertEqual(self.assurance_of("0001-demo"), "internal")
        self.assertIn("internal (production pending approval)", self.status())

    def test_REQ_APR_003_B2_raised_level_approved_without_note(self):
        self.approve()
        self.edit("assurance: internal", "assurance: production")
        self.approve()
        self.assertNotIn("lowered", last_approval_row(self.c.read_text()))
        self.repo.ok("new", "demo", "--title", "Demo")
        self.assertEqual(self.assurance_of("0001-demo"), "production")

    def test_REQ_APR_003_B3_unchanged_level_approved_without_note(self):
        self.approve()
        self.add_rule()
        self.approve()
        self.assertNotIn("lowered", last_approval_row(self.c.read_text()))

    def test_REQ_APR_003_N2_earlier_version_uses_front_matter_level(self):
        self.as_earlier_version()
        self.edit("assurance: internal", "assurance: prototype")
        before = self.c.read_text()
        self.repo.ok("new", "demo", "--title", "Demo")
        self.assertEqual(self.assurance_of("0001-demo"), "prototype")
        self.assertEqual(self.c.read_text(), before)

    def assert_four_levels(self, out):
        self.assertIn("prodution", out)
        for level in ("prototype", "internal", "production", "critical"):
            self.assertIn(level, out)

    def test_REQ_APR_003_N4_invalid_level_refused_by_new(self):
        self.edit("assurance: internal", "assurance: prodution")
        code, out = self.repo.run("new", "demo", "--title", "Demo")
        self.assertEqual(code, 1, out)
        self.assert_four_levels(out)
        self.assertFalse((self.repo.root / "specs/changes/0001-demo").exists())

    def test_REQ_APR_003_N5_invalid_level_refused_by_status(self):
        self.edit("assurance: internal", "assurance: prodution")
        code, out = self.repo.run("status")
        self.assertEqual(code, 1, out)
        self.assert_four_levels(out)

    def test_REQ_APR_003_N6_invalid_level_refused_by_check(self):
        self.as_earlier_version()
        self.mini_ready()
        self.edit("assurance: internal", "assurance: prodution")
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        self.assert_four_levels(out)

    def test_REQ_APR_003_N7_missing_level_refused_by_new(self):
        text = self.c.read_text()
        self.assertIn("approved: no", text)
        self.c.write_text(re.sub(r"^assurance: .*\n", "", text, count=1, flags=re.M))
        code, out = self.repo.run("new", "demo", "--title", "Demo")
        self.assertEqual(code, 1, out)
        self.assertIn("(missing)", out)
        for level in ("prototype", "internal", "production", "critical"):
            self.assertIn(level, out)
        self.assertFalse((self.repo.root / "specs/changes/0001-demo").exists())

    def test_REQ_APR_003_S4_earlier_version_first_approval_records_level(self):
        self.as_earlier_version()
        self.edit("assurance: internal", "assurance: prototype")
        self.approve()
        text = self.c.read_text()
        self.assertIsNotNone(fingerprint_in(text))
        self.assertIn("approved_level: prototype", text)
        self.assertNotIn("lowered", last_approval_row(text))


# ---------------------------------------------------------------- change 0002-subagent-fanout (ORC, EVD)

def snapshot(root):
    """Every file under root with its bytes: 'no file is changed' compares two snapshots."""
    return {str(p.relative_to(root)): p.read_bytes() for p in sorted(Path(root).rglob("*")) if p.is_file()}


def tier_tasks(*tiers):
    """A design line plus one task per entry; an entry is a tier value, a list of values, or None."""
    lines = ["- Test command: `python3 -m unittest`", "", "## Tasks"]
    for n, tier in enumerate(tiers, 1):
        ref = "REQ-DUR-001.S1" if n != 2 else "REQ-DUR-001.N1"
        lines.append(f"- [ ] T{n} {ref} Task {n}")
        for value in ([] if tier is None else [tier] if isinstance(tier, str) else tier):
            lines.append(f"  - tier: {value}")
        lines += ["  - test:", "  - red:", "  - green:"]
    if len(tiers) < 2:  # every scenario needs a task
        lines += ["- [ ] T9 REQ-DUR-001.N1 Reject", "  - tier: light", "  - test:", "  - red:", "  - green:"]
    return "\n".join(lines) + "\n"


class TierTests(Base):
    """REQ-ORC-001: tasks carry a model tier."""

    def setUp(self):
        super().setUp()
        self.init()
        self.cid = self.new()

    def plan(self, *tiers):
        self.repo.fill(self.cid, design_and_tasks=tier_tasks(*tiers))
        return snapshot(self.repo.root)

    def check(self):
        return self.repo.run("check")

    def test_REQ_ORC_001_S1_three_tiers_pass_and_status_counts_them(self):
        self.plan("light", "mid", "strong")
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertNotIn("tier", out.lower())
        self.assertIn("tiers: 1 light, 1 mid, 1 strong", self.repo.ok("status"))
        data = json.loads(self.repo.ok("status", "--json"))
        self.assertEqual(data["change"]["tiers"], {"light": 1, "mid": 1, "strong": 1})

    def test_REQ_ORC_001_S2_escalation_counts_as_the_higher_tier(self):
        self.plan("light → mid", "light")
        code, out = self.check()
        self.assertEqual(code, 0, out)
        data = json.loads(self.repo.ok("status", "--json"))
        self.assertEqual(data["change"]["tiers"], {"light": 1, "mid": 1})

    def test_REQ_ORC_001_S3_chain_counts_as_its_last_tier(self):
        self.plan("light → mid → strong", "light")
        code, out = self.check()
        self.assertEqual(code, 0, out)
        data = json.loads(self.repo.ok("status", "--json"))
        self.assertEqual(data["change"]["tiers"], {"light": 1, "strong": 1})

    def assert_refused(self, *needles):
        before = snapshot(self.repo.root)
        code, out = self.check()
        self.assertEqual(code, 1, out)
        errors = out.split("errors", 1)[1].split("coverage:")[0] if "errors" in out else ""
        for needle in needles:
            self.assertIn(needle, errors)
        self.assertEqual(snapshot(self.repo.root), before)
        return errors

    def test_REQ_ORC_001_N1_unknown_tier_refused(self):
        self.plan("cheap", "light")
        self.assert_refused("T1", "light, mid, strong")

    def test_REQ_ORC_001_N3_capitalised_tier_refused(self):
        self.plan("Light", "light")
        self.assert_refused("T1", "light, mid, strong")

    def test_REQ_ORC_001_N2_downward_escalation_refused(self):
        self.plan("strong → light", "light")
        self.assert_refused("T1", "each step must go up exactly one tier")

    def test_REQ_ORC_001_N5_two_tier_jump_refused(self):
        self.plan("light → strong", "light")
        self.assert_refused("T1", "each step must go up exactly one tier")

    def test_REQ_ORC_001_B1_same_tier_escalation_refused(self):
        self.plan("mid → mid", "light")
        self.assert_refused("T1", "each step must go up exactly one tier")

    def test_REQ_ORC_001_N6_ascii_arrow_refused(self):
        self.plan("light -> mid", "light")
        self.assert_refused("T1", 'an escalation is written with "→"')

    def test_REQ_ORC_001_N4_two_tier_lines_refused(self):
        self.plan(["light", "mid"], "light")
        self.assert_refused("T1 has more than one tier")

    def test_REQ_ORC_001_B2_missing_tier_warns(self):
        before = self.plan(None, "light")
        code, out = self.check()
        self.assertEqual(code, 0, out)
        warnings = out.split("warnings", 1)[1] if "warnings" in out else ""
        self.assertIn("T1: no tier", warnings)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ORC_001_B3_status_counts_untiered_tasks(self):
        before = self.plan("light", None)
        self.assertIn("tiers: 1 light, 1 untiered", self.repo.ok("status"))
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ORC_001_B4_no_tiers_line_without_tasks(self):
        self.repo.fill(self.cid, design_and_tasks="- Test command: `python3 -m unittest`\n\n## Tasks\n")
        self.assertNotIn("tiers", self.repo.ok("status"))
        self.assertNotIn("tiers", json.loads(self.repo.ok("status", "--json"))["change"])


PROD_REQS = VALID_REQS.replace("- N/A state:", "- N/A boundary: the parser accepts any length of input\n"
                               "- N/A access: the parser is a local pure function\n- N/A state:")


def round_headed(runner, number=1):
    return ROUND_DONE.replace("### Round 1 — 2026-10-08 · Critic: same session",
                              f"### Round {number} — 2026-10-08 · Critic: {runner}")


class CriticRunnerTests(Base):
    """REQ-ORC-002: Critic rounds record a subagent runner."""

    def standard(self, level="production"):
        self.init(level)
        self.repo.ok("new", "durations", "--title", "Parse durations", "--size", "standard",
                     "--capability", "duration=DUR")
        self.dir = self.repo.root / "specs/changes/0001-durations"
        set_file_section(self.dir / "spec.md", "Requirements", PROD_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")

    def clarifications(self):
        return (self.dir / "clarifications.md").read_text()

    def test_REQ_ORC_002_S1_round_subagent_heads_the_round(self):
        self.standard()
        code, out = self.repo.run("round", "--subagent", "strong")
        self.assertEqual(code, 0, out)
        self.assertIn("· Critic: subagent (strong)", self.clarifications())
        self.assertIn("status: clarifying", (self.dir / "proposal.md").read_text())

    def assert_round_refused(self, code_expected, args, needles):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("round", *args)
        self.assertEqual(code, code_expected, out)
        for needle in needles:
            self.assertIn(needle, out)
        self.assertNotIn("### Round", self.clarifications())
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ORC_002_N1_unknown_subagent_tier_is_a_usage_error(self):
        self.standard()
        self.assert_round_refused(2, ["--subagent", "cheap"], ["'light', 'mid', 'strong'"])

    def test_REQ_ORC_002_N2_subagent_with_fresh_is_a_usage_error(self):
        self.standard()
        self.assert_round_refused(2, ["--subagent", "strong", "--fresh"],
                                  ["--subagent", "--fresh", "not allowed with"])

    def test_REQ_ORC_002_N3_round_after_spec_gate_points_to_amend(self):
        self.standard()
        set_file_section(self.dir / "clarifications.md", "Clarifications",
                         round_headed("fresh session"))
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec ok")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("round", "--subagent", "strong")
        self.assertEqual(code, 1, out)
        self.assertIn("sdd amend", out)
        self.assertNotIn("### Round 2", self.clarifications())
        self.assertEqual(snapshot(self.repo.root), before)

    def runner_warnings(self, clarifications, level="production"):
        """The check's warnings about the Critic's runner, with the files unchanged."""
        self.standard(level)
        set_file_section(self.dir / "clarifications.md", "Clarifications", clarifications)
        before = snapshot(self.repo.root)
        _, out = self.repo.run("check")
        self.assertEqual(snapshot(self.repo.root), before)
        warnings = out.split("warnings", 1)[1].split("coverage:")[0] if "warnings (" in out else ""
        return [w for w in warnings.splitlines() if "Round" in w]

    def test_REQ_ORC_002_S2_strong_subagent_round_is_independent(self):
        self.assertEqual(self.runner_warnings(round_headed("subagent (strong)")), [])

    def assert_not_independent(self, runner):
        warnings = self.runner_warnings(round_headed(runner))
        self.assertEqual(len(warnings), 1, warnings)
        self.assertIn("runner", warnings[0])
        self.assertIn("is not independent", warnings[0])

    def test_REQ_ORC_002_N4_hand_written_invalid_tier_not_independent(self):
        self.assert_not_independent("subagent (cheap)")

    def test_REQ_ORC_002_B2_subagent_without_tier_not_independent(self):
        self.assert_not_independent("subagent")

    def test_REQ_ORC_002_B3_mid_subagent_not_independent_at_production(self):
        self.assert_not_independent("subagent (mid)")

    def test_REQ_ORC_002_B1_later_same_session_round_warns(self):
        rounds = round_headed("subagent (strong)") + "\n" + round_headed("same session", 2)
        warnings = self.runner_warnings(rounds)
        self.assertEqual(len(warnings), 1, warnings)
        self.assertIn("Round 2 ran in the same session", warnings[0])

    def test_REQ_ORC_002_B4_no_runner_warning_below_production(self):
        self.assertEqual(self.runner_warnings(round_headed("subagent (light)"), level="internal"), [])


VERIFIER_WARNING = "the Verifier should run in a fresh session or a strong subagent"


class VerifierRunnerTests(Base):
    """REQ-ORC-003: the Verifier's runner is recorded."""

    def verifying(self, verification, level="production"):
        """A mini change in verifying whose Verification section is `verification`."""
        self.init(level)
        cid = self.new()
        self.repo.fill(cid, reqs=PROD_REQS, design_and_tasks=DONE_TASKS)
        self.repo.set_section(cid, "Clarifications", round_headed("fresh session"))
        self.repo.ok("approve", "plan", "--evidence", "Operator: plan ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.set_section(cid, "Verification", verification + "\nVerdict: PASS\n")
        return cid

    def verify_check(self, *args):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", *args)
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out

    def test_REQ_ORC_003_N1_same_session_verifier_warns(self):
        self.verifying("- Date: 2026-10-14 · Verifier: same session (production)")
        code, out = self.verify_check("--stage", "verify")
        self.assertIn(VERIFIER_WARNING, out)
        self.assertEqual(code, 0, out)

    def test_REQ_ORC_003_N2_missing_verifier_line_warns(self):
        self.verifying("- Date: 2026-10-14 · ran the suite")
        _, out = self.verify_check("--stage", "verify")
        self.assertIn(VERIFIER_WARNING, out)

    def assert_no_verifier_warning(self, *check_args):
        code, out = self.verify_check(*check_args)
        self.assertNotIn("Verifier", out)
        return code, out

    def test_REQ_ORC_003_S1_strong_subagent_verifier(self):
        self.verifying("- Date: 2026-10-14 · Verifier: subagent (strong)")
        self.assert_no_verifier_warning("--stage", "verify")

    def test_REQ_ORC_003_S2_fresh_session_verifier(self):
        self.verifying("- Date: 2026-10-14 · Verifier: fresh session (production)")
        self.assert_no_verifier_warning("--stage", "verify")

    def test_REQ_ORC_003_B4_verifier_line_in_any_case(self):
        self.verifying("- Date: 2026-10-14 · verifier: Fresh Session")
        self.assert_no_verifier_warning("--stage", "verify")

    def test_REQ_ORC_003_N3_invalid_tier_verifier_warns(self):
        self.verifying("- Date: 2026-10-14 · Verifier: subagent (cheap)")
        _, out = self.verify_check("--stage", "verify")
        self.assertIn(VERIFIER_WARNING, out)

    def test_REQ_ORC_003_N5_mid_subagent_verifier_warns(self):
        self.verifying("- Date: 2026-10-14 · Verifier: subagent (mid)")
        _, out = self.verify_check("--stage", "verify")
        self.assertIn(VERIFIER_WARNING, out)

    def test_REQ_ORC_003_N4_no_verifier_warning_in_draft(self):
        self.init("production")
        cid = self.new()
        self.repo.fill(cid, reqs=PROD_REQS, design_and_tasks=VALID_TASKS, verdict=None)
        self.assert_no_verifier_warning()

    def test_REQ_ORC_003_B1_no_verifier_warning_below_production(self):
        self.verifying("- Date: 2026-10-14 · Verifier: same session (internal)", level="internal")
        self.assert_no_verifier_warning("--stage", "verify")

    def test_REQ_ORC_003_B2_latest_verifier_line_counts(self):
        self.verifying("- Date: 2026-10-12 · Verifier: fresh session (production)\n"
                       "- Date: 2026-10-14 · Verifier: same session (production)")
        _, out = self.verify_check("--stage", "verify")
        self.assertIn(VERIFIER_WARNING, out)

    def test_REQ_ORC_003_B3_verifier_line_in_comment_ignored(self):
        self.verifying("- Date: 2026-10-14 · Verifier: same session (production)\n"
                       "<!-- Verifier: subagent (strong) -->")
        _, out = self.verify_check("--stage", "verify")
        self.assertIn(VERIFIER_WARNING, out)

    def test_REQ_ORC_003_B3_verifier_line_in_fenced_code_ignored(self):
        self.verifying("- Date: 2026-10-14 · Verifier: same session (production)\n"
                       "```\nVerifier: subagent (strong)\n```")
        _, out = self.verify_check("--stage", "verify")
        self.assertIn(VERIFIER_WARNING, out)


MUTATION_OK = """\
- M1 REQ-DUR-001.N1 src/dur.py
  - find: `return 0`
  - replace: `return 1`
"""


class MutationsCheckTests(Base):
    """REQ-EVD-002: the change lists its planned mutations."""

    def setUp(self):
        super().setUp()
        self.init()
        self.cid = self.new()

    def mutations(self, body):
        self.repo.fill(self.cid, design_and_tasks=VALID_TASKS + "\n## Mutations\n" + body)

    def assert_mutation_error(self, body, *needles):
        self.mutations(body)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        errors = out.split("errors", 1)[1].split("coverage:")[0] if "errors (" in out else ""
        line = next((l for l in errors.splitlines() if "M1" in l), "")
        for needle in needles:
            self.assertIn(needle, line, errors)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_EVD_002_N1_missing_replace_is_an_error(self):
        self.assert_mutation_error(MUTATION_OK.replace("  - replace: `return 1`\n", ""), "M1", "replace")

    def assert_no_mutation_error(self, body):
        self.mutations(body)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertNotIn("M1", out)

    def test_REQ_EVD_002_S1_complete_entry_accepted(self):
        self.assert_no_mutation_error(MUTATION_OK)

    def test_REQ_EVD_002_B3_empty_replace_accepted(self):
        self.assert_no_mutation_error(MUTATION_OK.replace("`return 1`", "``"))

    def test_REQ_EVD_002_N3_missing_file_is_an_error(self):
        self.assert_mutation_error(MUTATION_OK.replace(" src/dur.py", ""), "M1", "file")

    def test_REQ_EVD_002_N7_find_without_backticks_is_an_error(self):
        self.assert_mutation_error(MUTATION_OK.replace("`return 0`", "return 0"), "M1", "find")

    def test_REQ_EVD_002_N2_scenario_outside_the_change_is_an_error(self):
        self.assert_mutation_error(MUTATION_OK.replace("REQ-DUR-001.N1", "REQ-DUR-001.N9"),
                                   "M1", "REQ-DUR-001.N9")

    def test_REQ_EVD_002_N4_duplicate_id_is_an_error(self):
        self.assert_mutation_error(MUTATION_OK + MUTATION_OK.replace("return 1", "return 2"),
                                   "M1", "duplicate")

    def test_REQ_EVD_002_N5_path_leaving_the_project_is_an_error(self):
        self.assert_mutation_error(MUTATION_OK.replace("src/dur.py", "../x.py"), "M1", "../x.py")

    def test_REQ_EVD_002_N6_absolute_path_is_an_error(self):
        self.assert_mutation_error(MUTATION_OK.replace("src/dur.py", "/src/dur.py"), "M1", "/src/dur.py")

    def test_REQ_EVD_002_B2_replace_equal_to_find_is_an_error(self):
        self.assert_mutation_error(MUTATION_OK.replace("`return 1`", "`return 0`"), "M1", "changes nothing")

    def test_REQ_EVD_002_B1_no_mutations_section_no_error(self):
        self.repo.fill(self.cid)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertNotIn("M1", out)

    def test_REQ_EVD_002_B4_mutations_not_counted_toward_the_size_cap(self):
        self.repo.ok("new", "durations", "--title", "Parse durations", "--size", "standard",
                     "--capability", "duration=DUR")
        tasks = self.repo.root / "specs/changes/0002-durations/tasks.md"
        before = json.loads(self.repo.ok("status", "--json"))["change"]["lines"]
        entries = "".join(MUTATION_OK.replace("M1", f"M{n}") for n in range(1, 11))  # 30 lines
        tasks.write_text(tasks.read_text() + "\n## Mutations\n" + entries)
        state = snapshot(self.repo.root)
        self.assertEqual(json.loads(self.repo.ok("status", "--json"))["change"]["lines"], before)
        self.assertEqual(snapshot(self.repo.root), state)



# A test runner for the git fixtures: test NAME passes when src/dur.py contains NAME.
CHECKER = """import sys
from pathlib import Path
source = Path("src/dur.py")
sys.exit(0 if source.exists() and sys.argv[1] in source.read_text() else 1)
"""
GIT = ["git", "-c", "user.name=sdd-test", "-c", "user.email=test@example.invalid"]


def git(root, *args):
    return subprocess.run([*GIT, *args], cwd=root, capture_output=True, text=True, check=True).stdout


def tree_state(root):
    """git status plus every file outside .git: 'the working tree is unchanged' compares two."""
    files = {str(p.relative_to(root)): p.read_bytes() for p in sorted(Path(root).rglob("*"))
             if p.is_file() and ".git" not in p.relative_to(root).parts}
    return git(root, "status", "--porcelain"), files


class GitFixture(Base):
    """A project in a git repository: base commit, then working-tree edits."""

    TEST_ONE = f"{shlex.quote(sys.executable)} -B tests/check.py {{name}}"

    def setUp(self):
        super().setUp()
        self.scratch = Path(tempfile.mkdtemp(prefix="sdd-test-scratch-"))
        self.addCleanup(lambda: __import__("shutil").rmtree(self.scratch, ignore_errors=True))
        patcher = mock.patch.object(tempfile, "tempdir", str(self.scratch))
        patcher.start()
        self.addCleanup(patcher.stop)
        env = mock.patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": str(self.repo.root.parent)})
        env.start()
        self.addCleanup(env.stop)
        self.init()
        self.cid = self.new()

    def project(self, tasks, base="", now=None, test_one=None, git_repo=True, mutations=None):
        """tasks: (ticked, test_line, red) triples. src/dur.py holds `base` at the base commit
        and `now` in the working tree. Returns the base revision."""
        lines = ["- Test command: `python3 -m unittest`"]
        if test_one is not False:
            lines.append(f"- Test one: `{test_one or self.TEST_ONE}`")
        lines += ["", "## Tasks"]
        for n, (ticked, test_line, red, *ref) in enumerate(tasks, 1):
            ref = ref[0] if ref else "REQ-DUR-001.S1" if n == 1 else "REQ-DUR-001.N1"
            lines += [f"- [{'x' if ticked else ' '}] T{n} {ref} Task {n}", "  - tier: light",
                      f"  - test: {test_line}", f"  - red: {red}", "  - green: 1 passed"]
        if mutations is not None:
            lines += ["", "## Mutations", mutations]
        self.repo.fill(self.cid, design_and_tasks="\n".join(lines) + "\n")
        self.repo.write("tests/check.py", CHECKER)
        self.repo.write("src/dur.py", base)
        rev = None
        if git_repo:
            git(self.repo.root, "init", "-q")
            git(self.repo.root, "add", "-A")
            git(self.repo.root, "commit", "-qm", "base")
            rev = git(self.repo.root, "rev-parse", "HEAD").strip()
        self.repo.write("src/dur.py", base if now is None else now)
        return rev

    def run_tool(self, *args):
        """Run sdd with the tree state captured before and after; scratch must end empty."""
        before = tree_state(self.repo.root) if (self.repo.root / ".git").exists() else None
        code, out = self.repo.run(*args)
        if before is not None:
            self.assertEqual(tree_state(self.repo.root), before, "the working tree changed")
        self.assertEqual(os.listdir(self.scratch), [], "a scratch copy was left")
        return code, out


RED = "AssertionError: rule missing"
PRE = "pre-existing — the rule was already there"


class ReplayTests(GitFixture):
    """REQ-EVD-001: replay the tests against the base revision."""

    def test_REQ_EVD_001_S1_red_task_confirmed(self):
        rev = self.project([(True, "tests/check.py::rule_a", RED)], base="", now="rule_a")
        code, out = self.run_tool("replay", "--base", rev)
        self.assertEqual(code, 0, out)
        self.assertIn("T1 confirmed", out)

    def test_REQ_EVD_001_N1_red_claimed_but_passes_at_base(self):
        rev = self.project([(True, "tests/check.py::rule_a", RED)], base="rule_a", now="rule_a")
        code, out = self.run_tool("replay", "--base", rev)
        self.assertEqual(code, 1, out)
        self.assertIn("T1 mismatch: red claimed, but the test passes at the base", out)

    def test_REQ_EVD_001_N3_test_fails_now(self):
        rev = self.project([(True, "tests/check.py::rule_a", RED)], base="", now="")
        code, out = self.run_tool("replay", "--base", rev)
        self.assertEqual(code, 1, out)
        self.assertIn("T1 mismatch: the test fails now", out)

    def test_REQ_EVD_001_S2_pre_existing_task_confirmed(self):
        rev = self.project([(True, "tests/check.py::rule_a", PRE)], base="rule_a", now="rule_a")
        code, out = self.run_tool("replay", "--base", rev)
        self.assertEqual(code, 0, out)
        self.assertIn("T1 confirmed", out)

    def test_REQ_EVD_001_N2_pre_existing_claimed_but_fails_at_base(self):
        rev = self.project([(True, "tests/check.py::rule_a", PRE)], base="", now="rule_a")
        code, out = self.run_tool("replay", "--base", rev)
        self.assertEqual(code, 1, out)
        self.assertIn("T1 mismatch: pre-existing claimed, but the test fails at the base", out)

    def refused_before_any_test(self, *args):
        with mock.patch.object(sdd, "run_test", wraps=sdd.run_test) as runner:
            code, out = self.run_tool(*args)
        self.assertEqual(code, 1, out)
        self.assertEqual(runner.call_count, 0, out)
        return out

    def test_REQ_EVD_001_N4_no_test_one_line(self):
        rev = self.project([(True, "tests/check.py::rule_a", RED)], now="rule_a", test_one=False)
        self.assertIn('"Test one:"', self.refused_before_any_test("replay", "--base", rev))

    def test_REQ_EVD_001_N5_unknown_base_revision(self):
        self.project([(True, "tests/check.py::rule_a", RED)], now="rule_a")
        out = self.refused_before_any_test("replay", "--base", "nosuchrev")
        self.assertIn("nosuchrev", out)
        self.assertNotIn("Traceback", out)

    def test_REQ_EVD_001_N6_not_a_git_repository(self):
        self.project([(True, "tests/check.py::rule_a", RED)], now="rule_a", git_repo=False)
        before = snapshot(self.repo.root)
        out = self.refused_before_any_test("replay", "--base", "HEAD")
        self.assertIn("replay needs a git repository", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_EVD_001_N7_missing_runner_fails_every_task(self):
        rev = self.project([(True, "tests/check.py::rule_a", RED), (True, "tests/check.py::rule_b", RED)],
                           now="rule_a rule_b", test_one="no-such-runner {test}")
        code, out = self.run_tool("replay", "--base", rev)
        self.assertEqual(code, 1, out)
        self.assertIn("T1 mismatch: the test fails now", out)
        self.assertIn("T2 mismatch: the test fails now", out)

    def mismatch_without_running(self, test_line, reason, test_one=None):
        rev = self.project([(True, test_line, RED)], now="rule_a", test_one=test_one)
        with mock.patch.object(sdd, "run_test", wraps=sdd.run_test) as runner:
            code, out = self.run_tool("replay", "--base", rev)
        self.assertEqual(code, 1, out)
        self.assertIn(f"T1 mismatch: {reason}", out)
        self.assertEqual(runner.call_count, 0, out)

    def test_REQ_EVD_001_N8_ticked_task_without_test_line(self):
        self.mismatch_without_running("", "no test to run")

    def test_REQ_EVD_001_N9_test_line_without_separator(self):
        self.mismatch_without_running("tests/t_x.py", 'the test line has no "::"',
                                      test_one="runner {file} {name}")

    def test_REQ_EVD_001_N10_replay_without_base_is_a_usage_error(self):
        self.project([(True, "tests/check.py::rule_a", RED)], now="rule_a")
        with mock.patch.object(sdd, "run_test", wraps=sdd.run_test) as runner:
            code, out = self.run_tool("replay")
        self.assertEqual(code, 2, out)
        self.assertIn("--base", out)
        self.assertEqual(runner.call_count, 0, out)

    def test_REQ_EVD_001_B1_unticked_task_skipped(self):
        rev = self.project([(True, "tests/check.py::rule_a", RED), (False, "tests/check.py::rule_b", "")],
                           now="rule_a")
        with mock.patch.object(sdd, "run_test", wraps=sdd.run_test) as runner:
            code, out = self.run_tool("replay", "--base", rev)
        self.assertEqual(code, 0, out)
        self.assertIn("T2 skipped", out)
        self.assertEqual(runner.call_count, 2, out)  # T1 at the base and now; T2 never

    def test_REQ_EVD_001_B2_nothing_ticked(self):
        rev = self.project([(False, "tests/check.py::rule_a", "")], now="rule_a")
        code, out = self.run_tool("replay", "--base", rev)
        self.assertEqual(code, 0, out)
        self.assertIn("nothing to replay", out)

    def test_REQ_EVD_001_B3_file_and_name_substituted_and_printed(self):
        rev = self.project([(True, "tests/t_x.py::Cases.test_a", RED)], now="rule_a",
                           test_one="runner {file} {name}")
        _, out = self.run_tool("replay", "--base", rev)
        self.assertIn("runner tests/t_x.py Cases.test_a", out)

    def test_REQ_EVD_001_B4_untracked_fixture_laid_over_base(self):
        self.repo.write("tests/fixture_check.py", CHECKER.replace('"src/dur.py"', '"tests/fixtures/f.json"'))
        rev = self.project([(True, "tests/fixture_check.py::rule_a", PRE)],
                           test_one=f"{shlex.quote(sys.executable)} -B {{file}} {{name}}")
        self.repo.write("tests/fixtures/f.json", '{"rule": "rule_a"}')  # untracked, not ignored
        code, out = self.run_tool("replay", "--base", rev)
        self.assertEqual(code, 0, out)
        self.assertIn("T1 confirmed", out)

    def replay_recording(self, rev):
        """Run replay; return (code, out, [(test name, ran at the base?)])."""
        calls = []
        real = sdd.run_test

        def record(argv, cwd):
            calls.append((argv[-1], Path(cwd).resolve() != self.repo.root.resolve()))
            return real(argv, cwd)
        with mock.patch.object(sdd, "run_test", side_effect=record):
            code, out = self.run_tool("replay", "--base", rev)
        return code, out, calls

    def test_REQ_EVD_001_S3_pre_existing_after_earlier_task(self):
        rev = self.project([(True, "tests/check.py::rule_a", RED),
                            (True, "tests/check.py::rule_b", "pre-existing (after T1) — T1's code already does it")],
                           now="rule_a rule_b")
        code, out, calls = self.replay_recording(rev)
        self.assertEqual(code, 0, out)
        self.assertIn("T2 confirmed now (depends on T1)", out)
        self.assertNotIn(("rule_b", True), calls)

    def test_REQ_EVD_001_N11_dependent_task_fails_now(self):
        rev = self.project([(True, "tests/check.py::rule_a", RED),
                            (True, "tests/check.py::rule_b", "AssertionError (after T1): warning shown")],
                           now="rule_a")
        code, out, _ = self.replay_recording(rev)
        self.assertEqual(code, 1, out)
        self.assertIn("T2 mismatch: the test fails now", out)

    def test_REQ_EVD_001_B5_later_task_is_not_a_dependency(self):
        rev = self.project([(True, "tests/check.py::rule_a", "pre-existing (after T2) — see T2"),
                            (True, "tests/check.py::rule_b", RED)],
                           now="rule_a rule_b")
        code, out, calls = self.replay_recording(rev)
        self.assertEqual(code, 1, out)
        self.assertIn("T1 mismatch: pre-existing claimed, but the test fails at the base", out)
        self.assertIn(("rule_a", True), calls)

    def test_REQ_EVD_001_B6_task_id_without_marker_is_not_a_dependency(self):
        rev = self.project([(True, "tests/check.py::rule_a", RED),
                            (True, "tests/check.py::rule_b", "AssertionError: 'T1 skipped' not found")],
                           base="rule_b", now="rule_a rule_b")
        code, out, calls = self.replay_recording(rev)
        self.assertEqual(code, 1, out)
        self.assertIn("T2 mismatch: red claimed, but the test passes at the base", out)
        self.assertIn(("rule_b", True), calls)

    def test_REQ_EVD_001_S4_red_after_earlier_task(self):
        rev = self.project([(True, "tests/check.py::rule_a", RED),
                            (True, "tests/check.py::rule_b", "AssertionError (after T1): warning shown")],
                           base="rule_b", now="rule_a rule_b")
        code, out, calls = self.replay_recording(rev)
        self.assertEqual(code, 0, out)
        self.assertIn("T2 confirmed now (depends on T1)", out)
        self.assertNotIn(("rule_b", True), calls)



def mutation(find="rule_a", replace="rule_x", scenario="REQ-DUR-001.S1", file="src/dur.py", mid="M1"):
    return f"- {mid} {scenario} {file}\n  - find: `{find}`\n  - replace: `{replace}`\n"


class MutateTests(GitFixture):
    """REQ-EVD-003: run the planned mutations."""

    def test_REQ_EVD_003_S1_mutation_caught(self):
        self.project([(True, "tests/check.py::rule_a", RED)], now="rule_a", mutations=mutation())
        code, out = self.run_tool("mutate")
        self.assertEqual(code, 0, out)
        self.assertIn("M1 caught", out)

    def test_REQ_EVD_003_N1_mutation_survived(self):
        self.project([(True, "tests/check.py::rule_a", RED)], now="rule_a",
                     mutations=mutation(replace="rule_a and more"))
        code, out = self.run_tool("mutate")
        self.assertEqual(code, 1, out)
        self.assertIn("M1 survived", out)

    def test_REQ_EVD_003_N2_test_fails_without_the_mutation(self):
        self.project([(True, "tests/check.py::rule_b", RED)], now="rule_a", mutations=mutation())
        code, out = self.run_tool("mutate")
        self.assertEqual(code, 1, out)
        self.assertIn("M1 invalid: the test fails without the mutation", out)

    def invalid_without_running(self, reason, now="rule_a", tasks=None, **mutation_args):
        self.project(tasks or [(True, "tests/check.py::rule_a", RED)], now=now,
                     mutations=mutation(**mutation_args))
        with mock.patch.object(sdd, "run_test", wraps=sdd.run_test) as runner:
            code, out = self.run_tool("mutate")
        self.assertEqual(code, 1, out)
        self.assertIn(f"M1 invalid: {reason}", out)
        self.assertEqual(runner.call_count, 0, out)

    def test_REQ_EVD_003_N3_find_text_not_in_file(self):
        self.invalid_without_running("the find text is not in the file", find="rule_z")

    def test_REQ_EVD_003_N4_find_text_found_twice(self):
        self.invalid_without_running("the find text occurs 2 times", now="rule_a\nrule_a\n")

    def test_REQ_EVD_003_N5_no_test_one_line(self):
        self.project([(True, "tests/check.py::rule_a", RED)], now="rule_a", test_one=False,
                     mutations=mutation())
        with mock.patch.object(sdd, "run_test", wraps=sdd.run_test) as runner:
            code, out = self.run_tool("mutate")
        self.assertEqual(code, 1, out)
        self.assertIn('"Test one:"', out)
        self.assertEqual(runner.call_count, 0, out)

    def test_REQ_EVD_003_N6_file_does_not_exist(self):
        self.invalid_without_running("the file doesn't exist", file="src/gone.py")

    def test_REQ_EVD_003_N7_task_without_test_line(self):
        self.invalid_without_running("no test to run", tasks=[(True, "", RED)])

    def test_REQ_EVD_003_N9_scenario_no_task_plans(self):
        self.invalid_without_running("no test to run", scenario="REQ-DUR-001.N1",
                                     tasks=[(True, "tests/check.py::rule_a", RED)])

    def test_REQ_EVD_003_N8_not_a_git_repository(self):
        self.project([(True, "tests/check.py::rule_a", RED)], now="rule_a", git_repo=False,
                     mutations=mutation())
        before = snapshot(self.repo.root)
        with mock.patch.object(sdd, "run_test", wraps=sdd.run_test) as runner:
            code, out = self.run_tool("mutate")
        self.assertEqual(code, 1, out)
        self.assertIn("mutate needs a git repository", out)
        self.assertEqual(runner.call_count, 0, out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_EVD_003_B1_no_mutations_section(self):
        self.project([(True, "tests/check.py::rule_a", RED)], now="rule_a")
        code, out = self.run_tool("mutate")
        self.assertEqual(code, 0, out)
        self.assertIn("no mutations are planned", out)

    def test_REQ_EVD_003_B2_one_caught_one_survived(self):
        self.project([(True, "tests/check.py::rule_a", RED)], now="rule_a",
                     mutations=mutation() + mutation(replace="rule_a and more", mid="M2"))
        code, out = self.run_tool("mutate")
        self.assertEqual(code, 1, out)
        self.assertIn("M1 caught", out)
        self.assertIn("M2 survived", out)

    def test_REQ_EVD_003_B3_leading_spaces_kept(self):
        self.project([(True, "tests/check.py::x_marker", RED)], now="    x_marker\nx_mark\n",
                     mutations=mutation(find="    x_mark", replace="    y_mark"))
        code, out = self.run_tool("mutate")
        self.assertEqual(code, 0, out)
        self.assertIn("M1 caught", out)

    def test_REQ_EVD_003_B4_scenario_planned_by_two_tasks(self):
        self.project([(True, "tests/check.py::rule_a", RED),
                      (True, "tests/check.py::rule_b", RED, "REQ-DUR-001.S1")],
                     now="rule_a rule_b", mutations=mutation())
        code, out = self.run_tool("mutate")
        self.assertEqual(code, 0, out)
        self.assertIn("M1 caught", out)


# ---------------------------------------------------------------- change 0003: analyze

ANL_REQS = """\
### REQ-ANL-001 Analyze reports findings
When the operator runs analyze, the tool shall print a report.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a clean change | analyze runs | it prints the report |
| N1 | validation | a broken change | analyze runs | it prints the error · nothing is written |

- N/A boundary: the report has no size limit to probe
- N/A access: the tool runs locally with no users
- N/A state: the tool keeps no state between runs
- N/A dependency: the tool calls no other component or service
"""

ANL_ROUND = """\
### Round 1 — 2026-10-08 · Critic: fresh session

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-ANL-001 | ok | |
"""

ANL_DESIGN = """\
## Approach
- The report is built from check's findings (REQ-ANL-001)

## Components and interfaces
- **analyze** (REQ-ANL-001): prints the report

## Test strategy
- Unit tests
- Test command: `python3 -m unittest`
- Test component: `python3 -m unittest tests.test_sdd -k REQ_{prefix}_`

## Failure modes
- FM1 the change is broken → REQ-ANL-001.N1
"""

ANL_TASKS = """\
- [ ] T1 REQ-ANL-001.S1 Print the report
  - tier: mid
  - test:
  - red:
  - green:
- [ ] T2 REQ-ANL-001.N1 Print the error
  - tier: mid
  - test:
  - red:
  - green:
"""


class DesignedBase(Base):
    """A standard change 0003-x at designed, built through the real gates."""

    cid = "0003-x"

    def designed(self, level="production", design=ANL_DESIGN, reqs=ANL_REQS, tasks=ANL_TASKS, round_=ANL_ROUND,
                 living=None):
        self.spec_approved(level, reqs=reqs, round_=round_, living=living)
        (self.dir / "design.md").write_text(design)
        self.repo.ok("advance", "designed")
        set_file_section(self.dir / "tasks.md", "Tasks", tasks)

    def spec_approved(self, level="production", reqs=ANL_REQS, round_=ANL_ROUND, living=None):
        """The standard change 0003-x with its spec approved, before design."""
        self.init(level)
        if living:  # a living spec for the analyze capability, written before the spec gate
            self.repo.write("specs/capabilities/analyze/spec.md", living)
        for earlier in ("0001-first", "0002-second"):  # so the new change is numbered 0003
            (self.repo.root / "specs/archive" / earlier).mkdir(parents=True)
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard",
                     "--capability", "analyze=ANL")
        self.dir = self.repo.root / "specs/changes" / self.cid
        set_file_section(self.dir / "spec.md", "Requirements", reqs)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        set_file_section(self.dir / "clarifications.md", "Clarifications", round_)
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec ok")

    def two_requirements(self, design=None):
        """A designed change with REQ-ANL-001 and REQ-ANL-002, a task per scenario, and the design given."""
        reqs = ANL_REQS + (
            "\n### REQ-ANL-002 The design traces to the requirements\n"
            "When a standard change is designed, analyze shall check the design trace.\n\n"
            "| ID | Category | Given | When | Then |\n| --- | --- | --- | --- | --- |\n"
            "| S1 | happy | a designed change naming both requirements | analyze runs | no trace finding is printed |\n"
            "| N1 | validation | a designed change naming one requirement | analyze runs | a warning is printed"
            " · nothing is written |\n\n"
            "- N/A boundary: the trace has no size limit to probe\n"
            "- N/A access: the trace runs locally with no users\n"
            "- N/A state: the trace keeps no state between runs\n"
            "- N/A dependency: the trace calls no other component or service\n")
        if design is None:
            design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                        "- **analyze** (REQ-ANL-001): prints the report\n"
                                        "- **trace** (REQ-ANL-002): checks the design names each requirement")
        tasks = ANL_TASKS + "".join(f"- [ ] T{n} REQ-ANL-002.{sid} Check the trace\n"
                                    "  - tier: mid\n  - test:\n  - red:\n  - green:\n"
                                    for n, sid in ((3, "S1"), (4, "N1")))
        round_ = ANL_ROUND + "| REQ-ANL-002 | ok | |\n"
        self.designed(design=design, reqs=reqs, tasks=tasks, round_=round_)

    def living_orchestration(self):
        """The living spec the design says the tests use: REQ-ORC-001 (S1, N1, N4) and REQ-ORC-002 (S1)."""
        def req(number, title, ids):
            rows = "".join(f"| {i} | {'happy' if i.startswith('S') else 'validation'} | a given | a when | a then |\n"
                           for i in ids)
            return (f"### REQ-ORC-{number:03d} {title}\nWhen asked, the tool shall answer.\n\n"
                    f"| ID | Category | Given | When | Then |\n| --- | --- | --- | --- | --- |\n{rows}\n")
        self.repo.write("specs/capabilities/orchestration/spec.md",
                        "---\ncapability: orchestration\nprefix: ORC\n---\n\n## Requirements\n\n"
                        + req(1, "Orchestration answers", ["S1", "N1", "N4"])
                        + req(2, "Orchestration lists", ["S1"]))


class AnalyzeTests(DesignedBase):
    """REQ-ANL-001: sdd.py analyze prints check's plan report with the cross-artifact findings."""

    def test_REQ_ANL_001_S1_analyze_prints_header_scenarios_and_result(self):
        self.designed()
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertTrue(out.startswith("analyze 0003-x (assurance: production)\n"), out)
        lines = out.rstrip("\n").splitlines()
        self.assertEqual(lines[-2], "scenarios: 1 happy, 1 negative, 0 boundary", out)
        self.assertEqual(lines[-1], "result: OK", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_S3_change_option_analyzes_another_change(self):
        self.designed()
        self.repo.ok("new", "other", "--title", "Other", "--capability", "other=OTH")
        self.repo.ok("use", "0003-x")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze", "--change", "0004-other")
        self.assertTrue(out.startswith("analyze 0004-other (assurance: production)\n"), out)
        self.assertEqual((self.repo.root / "specs/.sdd/active").read_text().strip(), "0003-x")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_S2_json_merges_trace_warning_into_checks_keys(self):
        self.two_requirements(design=ANL_DESIGN)  # REQ-ANL-002 is never named
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze", "--json")
        self.assertEqual(code, 0, out)
        data = json.loads(out)
        _, check_out = self.repo.run("check", "--stage", "plan", "--json")
        self.assertEqual(sorted(data), sorted(json.loads(check_out)))
        self.assertIs(data["ok"], True)
        self.assertEqual(data["stage"], "plan")
        self.assertEqual(data["errors"], [])
        self.assertIn("REQ-ANL-002 is not named in design.md: trace each component to its requirements",
                      data["warnings"])
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_N1_unknown_change_refused(self):
        self.designed()
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze", "--change", "9999-none")
        self.assertEqual(code, 1, out)
        self.assertIn("error: no change '9999-none' in specs/changes/", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_N3_uninitialized_repository_refused(self):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 1, out)
        self.assertIn("error: this repository is not initialized: run `sdd init` first", out)
        self.assertFalse((self.repo.root / "specs").exists())
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_N4_no_active_change_refused(self):
        self.designed()
        (self.repo.root / "specs/.sdd/active").write_text("\n")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 1, out)
        self.assertIn("error: no active change: start one with `sdd quick", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_N2_unknown_option_is_usage_error(self):
        self.designed()
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze", "--bogus")
        self.assertEqual(code, 2, out)
        self.assertIn("error: unrecognized arguments: --bogus", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_N5_scenario_without_task_fails_like_check(self):
        only_negative = ("- [ ] T1 REQ-ANL-001.N1 Print the error\n"
                         "  - tier: mid\n  - test:\n  - red:\n  - green:\n")
        self.designed(tasks=only_negative)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 1, out)
        finding = "  - REQ-ANL-001.S1: no task plans this scenario"
        self.assertIn(finding, out.splitlines())
        self.assertEqual(out.splitlines()[-1], "result: FAIL")
        _, check_out = self.repo.run("check", "--stage", "plan")
        self.assertIn(finding, check_out.splitlines())
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_B1_draft_without_tasks_fails_analyze(self):
        self.init("production")
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard", "--capability", "analyze=ANL")
        change = self.repo.root / "specs/changes/0001-x"
        set_file_section(change / "spec.md", "Requirements", ANL_REQS)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 1, out)
        self.assertIn("  - no tasks yet: add one '- [ ] T1 REQ-...S1 ...' task per scenario", out.splitlines())
        self.assertEqual(out.splitlines()[-1], "result: FAIL")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_N6_json_with_trace_error_is_not_ok(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **extra** (REQ-ANL-009): a component for a requirement nobody wrote")
        self.designed(design=design)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze", "--json")
        self.assertEqual(code, 1, out)
        data = json.loads(out)
        self.assertIs(data["ok"], False)
        self.assertIn("design.md names REQ-ANL-009, which doesn't exist (in this change or the living spec)",
                      data["errors"])
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_B2_mini_change_has_no_design_finding(self):
        self.init("production")
        self.repo.ok("new", "x", "--title", "Analyze", "--capability", "analyze=ANL")
        spec = self.repo.root / "specs/changes/0001-x/spec.md"
        set_file_section(spec, "Requirements", ANL_REQS)
        set_file_section(spec, "Known gaps", "- None\n")
        set_file_section(spec.parent / "tasks.md", "Tasks", ANL_TASKS)
        (spec.parent / "design.md").unlink()  # the scenario's Given: a mini draft with no design.md
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertNotIn("design.md", out)
        self.assertEqual(out.splitlines()[-1], "result: OK")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_001_B3_mini_change_past_the_plan_gate_has_no_design_finding(self):
        self.init("production")
        self.repo.ok("new", "x", "--title", "Analyze", "--capability", "analyze=ANL")
        spec = self.repo.root / "specs/changes/0001-x/spec.md"
        set_file_section(spec, "Requirements", ANL_REQS)
        set_file_section(spec, "Known gaps", "- None\n")
        set_file_section(spec.parent / "clarifications.md", "Clarifications", ANL_ROUND)  # production needs a Critic round, even for mini
        set_file_section(spec.parent / "tasks.md", "Tasks", ANL_TASKS)
        (spec.parent / "design.md").unlink()  # the scenario's Given: no design.md
        self.repo.ok("approve", "plan", "--evidence", "Operator: plan ok")
        self.assertEqual(sdd.read_front_matter((spec.parent / "proposal.md").read_text()).get("status"), "planned")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertNotIn("design.md", out)
        self.assertNotIn("no failure modes", out)
        self.assertEqual(out.splitlines()[-1], "result: OK")
        self.assertEqual(snapshot(self.repo.root), before)


class DesignTraceTests(DesignedBase):
    """REQ-ANL-002: the design traces to the requirements."""

    MISSING = "design.md names REQ-ANL-009, which doesn't exist (in this change or the living spec)"

    def test_REQ_ANL_002_N1_design_naming_nonexistent_requirement_is_error(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **extra** (REQ-ANL-009): a component for a requirement nobody wrote")
        self.designed(design=design)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 1, out)
        self.assertIn(f"  - {self.MISSING}", out.splitlines())
        self.assertEqual(out.splitlines()[-1], "result: FAIL")
        self.assertEqual(snapshot(self.repo.root), before)

    NOT_NAMED = "REQ-ANL-002 is not named in design.md: trace each component to its requirements"

    def test_REQ_ANL_002_S1_design_naming_every_requirement_raises_no_finding(self):
        self.two_requirements()
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertNotIn("design.md names", out)
        self.assertNotIn("not named in the design", out)
        self.assertEqual(out.splitlines()[-1], "result: OK")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_002_N2_requirement_the_design_never_names_is_a_warning(self):
        self.two_requirements(design=ANL_DESIGN)  # names REQ-ANL-001 only
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertIn(f"  - {self.NOT_NAMED}", out.splitlines())
        self.assertIn("warnings (1):", out.splitlines())
        self.assertEqual(out.splitlines()[-1], "result: OK")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_002_N3_no_trace_finding_before_designed(self):
        self.init("production")
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard", "--capability", "analyze=ANL")
        self.dir = self.repo.root / "specs/changes/0001-x"
        set_file_section(self.dir / "spec.md", "Requirements", ANL_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        set_file_section(self.dir / "clarifications.md", "Clarifications", ANL_ROUND)
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec ok")
        (self.dir / "design.md").write_text("## Approach\n- a component with no requirement named\n")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertTrue(out.startswith("analyze 0001-x (assurance: production)\n"), out)
        self.assertNotIn("names REQ-", out)
        self.assertNotIn("is not named in design.md", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_002_N4_blocked_change_counts_at_the_status_it_was_blocked_from(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **extra** (REQ-ANL-009): a component for a requirement nobody wrote")
        self.designed(design=design)
        _, designed_out = self.repo.run("analyze")
        self.repo.ok("advance", "blocked")
        self.assertIn("blocked_from: designed", "".join(f.read_text() for f in self.dir.glob("*.md")))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 1, out)
        self.assertIn(f"  - {self.MISSING}", out.splitlines())
        self.assertIn(f"  - {self.MISSING}", designed_out.splitlines())
        self.assertEqual(out.splitlines()[-1], "result: FAIL")
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_ANL_002_N5_abandoned_change_gets_no_trace_finding(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **extra** (REQ-ANL-009): a component for a requirement nobody wrote")
        self.designed(design=design)
        self.repo.ok("advance", "abandoned")  # abandoning clears the active change, so name it
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze", "--change", "0003-x")
        self.assertTrue(out.startswith("analyze 0003-x (assurance: production)\n"), out)
        self.assertNotIn("design.md names", out)
        self.assertNotIn("is not named in design.md", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_002_B1_removed_requirement_is_not_warned_about(self):
        living = ("---\ncapability: analyze\nprefix: ANL\n---\n# analyze\n\n"
                  "### REQ-ANL-003 Old rule\nWhen the old rule applies, the tool shall do the old thing.\n\n"
                  "- N/A validation: the rule takes no input\n")
        removed = "### REQ-ANL-003 [REMOVED] Old rule\nReason: replaced by the new rule.\n"
        self.designed(reqs=ANL_REQS + "\n" + removed, living=living)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertNotIn("REQ-ANL-003", out)
        self.assertEqual(out.splitlines()[-1], "result: OK")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_002_B2_living_spec_requirement_is_known(self):
        self.living_orchestration()
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **router** (REQ-ORC-001): reuses the orchestration answers")
        self.designed(design=design)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertNotIn("REQ-ORC-001", out)
        self.assertNotIn("design.md names", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_002_B3_mention_inside_html_comment_does_not_count(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "<!-- the trace component serves REQ-ANL-002 -->")
        self.two_requirements(design=design)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertIn(f"  - {self.NOT_NAMED}", out.splitlines())
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_002_B6_mention_inside_fenced_code_block_does_not_count(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "```\nan example naming REQ-ANL-009\n```")
        self.designed(design=design)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertNotIn("REQ-ANL-009", out)
        self.assertEqual(out.splitlines()[-1], "result: OK")
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_ANL_002_B4_underscore_form_does_not_count(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **trace** (test_REQ_ANL_002_S1): checks each requirement")
        self.two_requirements(design=design)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertIn(f"  - {self.NOT_NAMED}", out.splitlines())
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_002_B5_scenario_reference_names_its_requirement(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **trace** (REQ-ANL-002.S1): checks each requirement")
        self.two_requirements(design=design)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 0, out)
        self.assertNotIn("REQ-ANL-002 is not named", out)
        self.assertNotIn("design.md names", out)
        self.assertEqual(out.splitlines()[-1], "result: OK")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_002_B7_one_error_per_distinct_id(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **extra** (REQ-ANL-009): a component for a requirement nobody wrote\n"
                                    "- **extra2** (REQ-ANL-009.N1): the same requirement, by scenario")
        self.designed(design=design)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 1, out)
        self.assertIn("errors (1):", out.splitlines())
        self.assertEqual([line for line in out.splitlines() if "REQ-ANL-009" in line],
                         [f"  - {self.MISSING}"])
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_002_N6_failure_mode_outcome_naming_missing_requirement_is_one_error(self):
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ANL-009.N1"))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(code, 1, out)
        self.assertIn("errors (1):", out.splitlines())
        self.assertEqual([line for line in out.splitlines() if "REQ-ANL-009" in line],
                         [f"  - {self.MISSING}"])
        self.assertNotIn("Failure modes:", out)
        self.assertEqual(snapshot(self.repo.root), before)


def fm_design(*bullets):
    """ANL_DESIGN with its ## Failure modes section holding the given lines."""
    head = ANL_DESIGN.split("## Failure modes\n")[0]
    return head + "## Failure modes\n" + "".join(line + "\n" for line in bullets)


class FailureModeTests(DesignedBase):
    """REQ-ANL-003: every failure mode in design.md has an outcome."""

    def analyze_unchanged(self):
        """Run analyze, asserting it changes no file; returns (code, output lines)."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out.splitlines()

    def test_REQ_ANL_003_N1_failure_mode_without_arrow_has_no_outcome(self):
        self.designed(design=fm_design("- FM1 the queue is full"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("  - Failure modes: FM1 has no outcome (end the line with → <scenarios> "
                      "or → N/A: <reason>)", lines)
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_003_S1_well_formed_entries_with_na_raise_no_finding(self):
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ANL-001.N1",
                                       "- FM2 no cache is added → N/A: the design adds no cache"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_003_S4_colon_separator_raises_no_finding(self):
        self.designed(design=fm_design("- FM1: the queue is full → REQ-ANL-001.N1"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_003_N6_bullet_that_is_neither_entry_nor_none_line(self):
        self.designed(design=fm_design("- the queue may fill up"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn('  - Failure modes: "the queue may fill up" is neither a failure-mode entry '
                      'nor a None line', lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_003_S2_lone_none_line_with_reason_is_accepted(self):
        self.designed(design=fm_design("- None — the design adds no new component"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")


    def test_REQ_ANL_003_N4_none_line_needs_three_word_reason(self):
        self.designed(design=fm_design("- None — none"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("  - Failure modes: the None line needs a reason of at least 3 words", lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_003_N15_bare_none_line_needs_a_reason(self):
        self.designed(design=fm_design("- None"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("  - Failure modes: the None line needs a reason of at least 3 words", lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_003_N7_none_line_next_to_an_entry(self):
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ANL-001.N1",
                                       "- None — the design adds nothing else"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual(lines.count("  - Failure modes: a None line can't sit next to entries"), 1, lines)
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_003_N13_second_none_line_is_refused(self):
        self.designed(design=fm_design("- None — the design adds nothing",
                                       "- None — the design adds nothing"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual(lines.count("  - Failure modes: a None line can't sit next to entries"), 1, lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_003_N3_na_outcome_needs_three_word_reason(self):
        self.designed(design=fm_design("- FM1 the queue is full → N/A: later"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("  - Failure modes: FM1's N/A needs a real reason (at least 3 words)", lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_003_B3_na_reason_of_three_words_is_accepted(self):
        self.designed(design=fm_design("- FM1 the queue is full → N/A: no queue added"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_003_N8_outcome_neither_references_nor_na(self):
        self.designed(design=fm_design(
            "- FM1 the queue is full → REQ-ANL-001.N1 (the producer is refused)"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        errors = [line for line in lines if "Failure modes" in line]
        self.assertEqual(len(errors), 1, lines)
        self.assertIn("  - Failure modes: FM1's outcome is neither scenario references nor N/A", errors[0])
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_003_N14_na_without_separator_is_refused(self):
        self.designed(design=fm_design("- FM1 the queue is full → N/A the design adds nothing"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        errors = [line for line in lines if "Failure modes" in line]
        self.assertEqual(len(errors), 1, lines)
        self.assertIn("  - Failure modes: FM1's outcome is neither scenario references nor N/A", errors[0])
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_003_N10_wrapped_entry_has_no_outcome(self):
        self.designed(design=fm_design("- FM1 the queue is full", "  → REQ-ANL-001.N1"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        errors = [line for line in lines if "Failure modes" in line]
        self.assertEqual(len(errors), 1, lines)
        self.assertIn("  - Failure modes: FM1 has no outcome (end the line with → <scenarios> or → N/A: <reason>)",
                      errors[0])
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_003_N5_repeated_fm_number(self):
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ANL-001.N1",
                                       "- FM1 the disk is full → REQ-ANL-001.N1"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line],
                         ["  - Failure modes: FM1 is repeated"], lines)
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_003_N11_fm1_and_fm01_are_the_same_number(self):
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ANL-001.N1",
                                       "- FM01 the disk is full → REQ-ANL-001.N1"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line],
                         ["  - Failure modes: FM1 is repeated"], lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_003_N2_missing_scenario_reference_needs_an_amendment(self):
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ANL-001.N9"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if "REQ-ANL-001.N9" in line],
                         ["  - Failure modes: FM1 names REQ-ANL-001.N9, which doesn't exist: a failure mode "
                          "the spec doesn't cover needs an amendment (sdd amend)"], lines)
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_003_B1_several_scenario_references_on_one_entry(self):
        reqs = ANL_REQS.replace("| N1 | validation | a broken change | analyze runs | it prints the error · nothing is written |",
                                "| N1 | validation | a broken change | analyze runs | it prints the error · nothing is written |\n"
                                "| N2 | validation | a second broken change | analyze runs | it prints a second error |")
        tasks = ANL_TASKS + ("- [ ] T3 REQ-ANL-001.N2 Print the second error\n"
                             "  - tier: mid\n  - test:\n  - red:\n  - green:\n")
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ANL-001.N1, REQ-ANL-001.N2"),
                      reqs=reqs, tasks=tasks)
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_003_S3_living_spec_scenario_counts(self):
        self.living_orchestration()  # REQ-ORC-001.N1 exists only in the living spec
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ORC-001.N1"))
        self.assertNotIn("REQ-ORC", (self.dir / "spec.md").read_text())
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line or "REQ-ORC" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_003_N12_scenario_dropped_by_modified_restatement_does_not_count(self):
        self.living_orchestration()  # REQ-ORC-001 has S1, N1 and N4 in the living spec
        living = (self.repo.root / "specs/capabilities/orchestration/spec.md").read_text()
        self.assertIn("| N4 |", living.split("### REQ-ORC-002")[0])
        restated = (
            "\n### REQ-ORC-001 [MODIFIED] Orchestration answers\n"
            "When asked, the tool shall answer.\n\n"
            "| ID | Category | Given | When | Then |\n| --- | --- | --- | --- | --- |\n"
            "| S1 | happy | a given | a when | a then |\n"
            "| N1 | validation | a given | a when | a then · nothing is written |\n\n"
            "- N/A boundary: the answer has no size limit to probe\n"
            "- N/A access: the tool runs locally with no users\n"
            "- N/A state: the tool keeps no state between runs\n"
            "- N/A dependency: the tool calls no other component or service\n")
        tasks = ANL_TASKS + "".join(
            f"- [ ] T{n} REQ-ORC-001.{sid} Answer\n  - tier: mid\n  - test:\n  - red:\n  - green:\n"
            for n, sid in ((3, "S1"), (4, "N1")))
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ORC-001.N4"),
                      reqs=ANL_REQS + restated, tasks=tasks, round_=ANL_ROUND + "| REQ-ORC-001 | ok | |\n")
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if line.startswith("  - ")],
                         ["  - Failure modes: FM1 names REQ-ORC-001.N4, which doesn't exist: a failure mode "
                          "the spec doesn't cover needs an amendment (sdd amend)"], lines)
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_003_B2_scenario_of_removed_requirement_does_not_count(self):
        self.living_orchestration()  # REQ-ORC-002 has S1 in the living spec
        removed = "### REQ-ORC-002 [REMOVED] Orchestration lists\nReason: lists are gone.\n"
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ORC-002.S1"),
                      reqs=ANL_REQS + "\n" + removed)
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line],
                         ["  - Failure modes: FM1 names REQ-ORC-002.S1, which doesn't exist: a failure mode "
                          "the spec doesn't cover needs an amendment (sdd amend)"], lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_003_B4_prose_ignored_and_indented_sub_bullet_checked(self):
        self.designed(design=fm_design("The queue notes follow.",
                                       "- FM1 the queue is full → REQ-ANL-001.N1",
                                       "  - see the queue notes"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line],
                         ['  - Failure modes: "see the queue notes" is neither a failure-mode entry nor a None line'],
                         lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_003_B5_entry_inside_fenced_code_block_is_ignored(self):
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ANL-001.N1",
                                       "```", "- FM2 the disk is full", "```"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_003_B6_entry_inside_html_comment_is_ignored(self):
        self.designed(design=fm_design("<!--", "- FM2 the disk is full", "-->",
                                       "- FM1 the queue is full → REQ-ANL-001.N1"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "Failure modes" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_003_N9_no_failure_mode_finding_before_designed(self):
        self.init("production")
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard", "--capability", "analyze=ANL")
        self.dir = self.repo.root / "specs/changes/0001-x"
        set_file_section(self.dir / "spec.md", "Requirements", ANL_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        set_file_section(self.dir / "clarifications.md", "Clarifications", ANL_ROUND)
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec ok")
        (self.dir / "design.md").write_text(fm_design("- the queue may fill up"))
        code, lines = self.analyze_unchanged()
        self.assertTrue(lines[0].startswith("analyze 0001-x (assurance: production)"), lines)
        self.assertEqual([line for line in lines if "Failure modes" in line], [], lines)

    # REQ-ANL-004: a production design lists its failure modes

    NO_FAILURE_MODES = ('design.md has no failure modes: list each as "- FM<n> <what fails> → <scenario>", '
                        'or write "- None — <reason>"')

    def test_REQ_ANL_004_N1_production_design_without_failure_modes_section_is_error(self):
        self.designed(design=ANL_DESIGN.split("## Failure modes\n")[0])
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("errors (1):", lines)
        self.assertIn(f"  - {self.NO_FAILURE_MODES}", lines)
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_004_S1_one_failure_mode_entry_satisfies_presence_rule(self):
        self.designed(design=fm_design("- FM1 the queue is full → REQ-ANL-001.N1"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "no failure modes" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_004_S2_none_line_satisfies_presence_rule(self):
        self.designed(design=fm_design("- None — the design adds no new component"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "no failure modes" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_004_N3_section_with_only_a_malformed_bullet_still_lacks_an_entry(self):
        self.designed(design=fm_design("- the queue may fill up"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("errors (2):", lines)
        self.assertEqual([line for line in lines if line.startswith("  - ")],
                         ['  - Failure modes: "the queue may fill up" is neither a failure-mode entry '
                          'nor a None line',
                          f"  - {self.NO_FAILURE_MODES}"], lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_004_B3_bullet_starting_with_none_but_not_a_none_line_is_no_entry(self):
        self.designed(design=fm_design("- Nonetheless the queue may fill up"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("errors (2):", lines)
        self.assertEqual([line for line in lines if line.startswith("  - ")],
                         ['  - Failure modes: "Nonetheless the queue may fill up" is neither a '
                          'failure-mode entry nor a None line',
                          f"  - {self.NO_FAILURE_MODES}"], lines)
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_004_B2_section_with_no_bullet_lacks_an_entry(self):
        self.designed(design=fm_design())
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if "no failure modes" in line],
                         [f"  - {self.NO_FAILURE_MODES}"], lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_004_B4_entry_inside_a_comment_does_not_count(self):
        self.designed(design=fm_design("<!--", "- FM1 the queue is full → REQ-ANL-001.N1", "-->"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if "no failure modes" in line],
                         [f"  - {self.NO_FAILURE_MODES}"], lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_004_B1_below_production_missing_section_is_a_warning(self):
        self.designed(level="internal", design=ANL_DESIGN.split("## Failure modes\n")[0])
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "no failure modes" in line],
                         [f"  - {self.NO_FAILURE_MODES}"], lines)
        self.assertIn(f"warnings (1):", lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_004_N2_no_presence_finding_before_designed(self):
        self.init("production")
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard", "--capability", "analyze=ANL")
        self.dir = self.repo.root / "specs/changes/0001-x"
        set_file_section(self.dir / "spec.md", "Requirements", ANL_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        set_file_section(self.dir / "clarifications.md", "Clarifications", ANL_ROUND)
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec ok")
        (self.dir / "design.md").write_text("## Approach\n- a component, no failure modes section yet\n")
        code, lines = self.analyze_unchanged()
        self.assertTrue(lines[0].startswith("analyze 0001-x (assurance: production)"), lines)
        self.assertEqual([line for line in lines if "no failure modes" in line], [], lines)

    def test_REQ_ANL_003_N16_failure_mode_with_no_text_before_its_arrow_is_refused(self):
        self.designed(design=fm_design("- FM1 → REQ-ANL-001.N1"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("errors (1):", lines)
        self.assertEqual([line for line in lines if line.startswith("  - ")],
                         ["  - Failure modes: FM1 has no text before its arrow"], lines)
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_003_N17_none_line_with_no_separator_is_refused(self):
        self.designed(design=fm_design("- None the design adds nothing"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("errors (1):", lines)
        self.assertEqual([line for line in lines if line.startswith("  - ")],
                         ['  - Failure modes: the None line needs ":" or "—" before its reason'], lines)
        self.assertEqual(lines[-1], "result: FAIL")


def contract_design(interfaces=(), contracts=None):
    """ANL_DESIGN with the given interface lines under Components, and a ## Contracts section
    holding the given lines when contracts is not None."""
    design = ANL_DESIGN.replace("## Components and interfaces\n",
                                "## Components and interfaces\n" + "".join(l + "\n" for l in interfaces))
    if contracts is not None:
        design += "\n## Contracts\n" + "".join(l + "\n" for l in contracts)
    return design


class ContractTests(DesignedBase):
    """REQ-ANL-005: every listed interface has a contract entry."""

    def check_unchanged(self, stage="plan"):
        """Run check at the stage, asserting it changes no file; returns (code, output lines)."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", stage)
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out.splitlines()

    def test_REQ_ANL_005_N1_listed_interface_without_contract_entry(self):
        self.designed(design=contract_design(["- interface: sdd.py analyze"]))
        code, lines = self.check_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn('  - the interface "sdd.py analyze" has no contract entry '
                      '(add "### sdd.py analyze" under ## Contracts)', lines)
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_005_S1_interface_with_its_contract_entry(self):
        self.designed(design=contract_design(["- interface: sdd.py analyze"],
                                             contracts=["### sdd.py analyze", "Prints the report."]))
        code, lines = self.check_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "contract" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_005_S2_backticks_around_interface_name_are_trimmed(self):
        self.designed(design=contract_design(["- interface: `sdd.py analyze`"],
                                             contracts=["### sdd.py analyze", "Prints the report."]))
        code, lines = self.check_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "contract" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_005_S3_no_interface_line_and_no_contracts_section(self):
        self.designed(design=contract_design())
        code, lines = self.check_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "contract" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_005_N2_interface_line_with_no_name(self):
        self.designed(design=contract_design(["- interface:"]))
        code, lines = self.check_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("errors (1):", lines)
        self.assertEqual([line for line in lines if line.startswith("  - ")],
                         ["  - an interface line has no name"], lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_005_N3_repeated_contract_entry(self):
        self.designed(design=contract_design(
            ["- interface: sdd.py analyze"],
            contracts=["### sdd.py analyze", "Prints the report.", "### sdd.py analyze", "Again."]))
        code, lines = self.check_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertIn("errors (1):", lines)
        self.assertEqual([line for line in lines if line.startswith("  - ")],
                         ['  - the contract entry "sdd.py analyze" is repeated'], lines)
        self.assertEqual(lines[-1], "result: FAIL")


    def test_REQ_ANL_005_N5_contract_heading_with_no_name(self):
        self.designed(design=contract_design([], contracts=["###", "Prints the report.", "### sdd.py analyze",
                                                              "Prints the report."]))
        code, lines = self.check_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if "has no name" in line],
                         ["  - a contract entry under ## Contracts has no name"], lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_005_B1_two_interfaces_one_entry_one_error_for_second(self):
        self.designed(design=contract_design(["- interface: sdd.py analyze", "- interface: sdd.py next"],
                                             contracts=["### sdd.py analyze", "Prints the report."]))
        code, lines = self.check_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if "contract entry" in line],
                         ['  - the interface "sdd.py next" has no contract entry '
                          '(add "### sdd.py next" under ## Contracts)'], lines)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_ANL_005_B3_interface_listed_twice_counts_once(self):
        self.designed(design=contract_design(["- interface: sdd.py analyze", "- interface: sdd.py analyze"],
                                             contracts=["### sdd.py analyze", "Prints the report."]))
        code, lines = self.check_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "contract" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_005_B2_entry_with_no_interface_line_is_a_warning(self):
        self.designed(design=contract_design(["- interface: sdd.py analyze"],
                                             contracts=["### sdd.py analyze", "Prints the report.",
                                                        "### sdd.py next", "Lists the steps."]))
        code, lines = self.check_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertIn("warnings (1):", lines)
        self.assertEqual([line for line in lines if line.startswith("  - ")],
                         ['  - the contract entry "sdd.py next" has no interface line'], lines)
        self.assertEqual(lines[-1], "result: OK")


    def test_REQ_ANL_005_N6_interface_line_in_fenced_block_is_ignored(self):
        design = ANL_DESIGN.replace("## Components and interfaces\n",
                                    "## Components and interfaces\n```\n- interface: sdd.py analyze\n```\n")
        self.designed(design=design)
        code, lines = self.check_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "contract" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_005_N4_no_contract_finding_at_the_spec_stage(self):
        self.init("production")
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard", "--capability", "analyze=ANL")
        self.dir = self.repo.root / "specs/changes/0001-x"
        set_file_section(self.dir / "spec.md", "Requirements", ANL_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        (self.dir / "design.md").write_text(contract_design(["- interface: sdd.py analyze"]))
        code, lines = self.check_unchanged(stage="spec")
        self.assertEqual([line for line in lines if "contract" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK", lines)

    def test_REQ_ANL_005_B4_missing_entry_error_shows_at_implement_stage(self):
        self.designed(design=contract_design(["- interface: sdd.py analyze"]))
        code, lines = self.check_unchanged(stage="implement")
        self.assertEqual(code, 1, lines)
        self.assertEqual([line for line in lines if "contract entry" in line],
                         ['  - the interface "sdd.py analyze" has no contract entry '
                          '(add "### sdd.py analyze" under ## Contracts)'], lines)
        self.assertEqual(lines[-1], "result: FAIL")


CLAUSES_3 = "X shall print a header; Y shall write a ledger; Z shall restore a snapshot."


def clause_reqs(statement=CLAUSES_3, s1_then="it prints the header", n1_then="it writes the ledger"):
    """ANL_REQS with the given statement and the Then cells of S1 and N1 (their other cells mention
    no word of the statement)."""
    return (ANL_REQS
            .replace("When the operator runs analyze, the tool shall print a report.", statement)
            .replace("| it prints the report |", f"| {s1_then} |")
            .replace("| it prints the error · nothing is written |", f"| {n1_then} |"))


class ClauseTests(DesignedBase):
    """REQ-ANL-006: analyze flags requirement clauses no scenario exercises."""

    def analyze_unchanged(self):
        """Run analyze, asserting it changes no file; returns (code, output lines)."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out.splitlines()

    @staticmethod
    def clause_warnings(lines):
        return [line for line in lines if "no scenario exercises the clause" in line]

    def test_REQ_ANL_006_N1_clause_no_scenario_exercises_is_warning(self):
        self.designed(reqs=clause_reqs())
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines),
                         ['  - REQ-ANL-001: no scenario exercises the clause "Z shall restore a snapshot" '
                          '(heuristic)'], lines)
        self.assertEqual(lines[-1], "result: OK")


    def test_REQ_ANL_006_S1_clauses_all_exercised_raise_no_warning(self):
        self.designed(reqs=clause_reqs(n1_then="it writes the ledger and can restore the snapshot"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines), [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_006_N2_one_warning_per_uncovered_clause(self):
        self.designed(reqs=clause_reqs(s1_then="it prints the header", n1_then="it prints the header"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines),
                         ['  - REQ-ANL-001: no scenario exercises the clause "Y shall write a ledger" (heuristic)',
                          '  - REQ-ANL-001: no scenario exercises the clause "Z shall restore a snapshot" (heuristic)'],
                         lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_006_N3_removed_requirement_gets_no_clause_warning(self):
        self.living_orchestration()  # REQ-ORC-002 is in the living spec, so the removal is valid
        removed = "### REQ-ORC-002 [REMOVED] Orchestration lists\n" + CLAUSES_3 + "\nReason: lists are gone.\n"
        self.designed(reqs=ANL_REQS + "\n" + removed)
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines), [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_006_N4_category_cell_does_not_count_as_a_mention(self):
        self.designed(reqs=clause_reqs(statement="X shall print a header; Y is validation"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines),
                         ['  - REQ-ANL-001: no scenario exercises the clause "Y is validation" (heuristic)'], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_006_N5_only_whole_words_match(self):
        self.designed(reqs=clause_reqs(statement="X shall print a header; Y shall write a ledger.",
                                       n1_then="it writes the ledgers and a subledger"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines),
                         ['  - REQ-ANL-001: no scenario exercises the clause "Y shall write a ledger" (heuristic)'],
                         lines)
        self.assertEqual(lines[-1], "result: OK")


    def test_REQ_ANL_006_B1_one_clause_statement_is_not_checked(self):
        self.designed(reqs=clause_reqs(statement="Z shall restore a snapshot"))  # one clause, uncovered
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines), [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_006_B2_clause_with_no_distinctive_word_is_skipped(self):
        statement = ("X shall print a header and write a ledger; Y shall print a header; "
                     "Z can run now.")
        self.designed(reqs=clause_reqs(statement=statement))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines), [], lines)
        self.assertEqual(lines[-1], "result: OK")


    def test_REQ_ANL_006_B3_trailing_semicolon_empty_clause_is_dropped(self):
        self.designed(reqs=clause_reqs(statement="X shall print a header; Y shall write a ledger;"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines), [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_006_B3_one_clause_with_trailing_semicolon_is_not_checked(self):
        # the empty clause must not count: one clause stays one clause, so it is not checked
        self.designed(reqs=clause_reqs(statement="Z shall restore a snapshot;"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines), [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_006_B4_one_distinctive_word_is_enough(self):
        self.designed(reqs=clause_reqs(n1_then="it writes the ledger and can restore"))
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(self.clause_warnings(lines), [], lines)
        self.assertEqual(lines[-1], "result: OK")


class BalanceTests(DesignedBase):
    """REQ-ANL-007: analyze flags a happy-heavy change."""

    def balance_change(self, happy, negative=0, boundary=0, level="production"):
        """A designed change whose one requirement REQ-ANL-001 has the given numbers of happy (S),
        validation (N) and boundary (B) scenarios, a task for each, and N/A lines for the other
        categories, so that it is otherwise clean."""
        rows = [(f"S{i}", "happy", "it prints the report") for i in range(1, happy + 1)]
        rows += [(f"N{i}", "validation", "it prints the error · nothing is written")
                 for i in range(1, negative + 1)]
        rows += [(f"B{i}", "boundary", "it prints the edge · nothing is written")
                 for i in range(1, boundary + 1)]
        table = "".join(f"| {sid} | {cat} | a clean change | analyze runs | {then} |\n"
                        for sid, cat, then in rows)
        na = "".join(f"- N/A {cat}: the tool has no {cat} input to probe\n"
                     for cat, n in (("validation", negative), ("boundary", boundary)) if not n)
        reqs = ("### REQ-ANL-001 Analyze reports findings\n"
                "When the operator runs analyze, the tool shall print a report.\n\n"
                "| ID | Category | Given | When | Then |\n| --- | --- | --- | --- | --- |\n" + table + "\n"
                + na + "- N/A access: the tool runs locally with no users\n"
                "- N/A state: the tool keeps no state between runs\n"
                "- N/A dependency: the tool calls no other component or service\n")
        tasks = "".join(f"- [ ] T{n} REQ-ANL-001.{sid} Print\n  - tier: mid\n  - test:\n  - red:\n  - green:\n"
                        for n, (sid, _, _) in enumerate(rows, 1))
        design = ANL_DESIGN.replace("→ REQ-ANL-001.N1", f"→ REQ-ANL-001.{rows[0][0]}")
        self.designed(level=level, design=design, reqs=reqs, tasks=tasks)

    def analyze_unchanged(self):
        """Run analyze, asserting it changes no file; returns (code, output lines)."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("analyze")
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out.splitlines()

    def test_REQ_ANL_007_N1_happy_heavy_change_warns_with_both_counts(self):
        self.balance_change(happy=3, negative=2)
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertIn("warnings (1):", lines)
        self.assertEqual([line for line in lines if line.startswith("  - ")],
                         ["  - 3 happy scenarios outweigh 2 non-happy ones"], lines)
        self.assertIn("scenarios: 3 happy, 2 negative, 0 boundary", lines)
        self.assertEqual(lines[-1], "result: OK")


    def test_REQ_ANL_007_S1_balanced_change_does_not_warn(self):
        self.balance_change(happy=2, negative=5)
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "outweigh" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_007_B1_equal_happy_and_non_happy_does_not_warn(self):
        self.balance_change(happy=2, negative=2)
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "outweigh" in line], [], lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_007_B3_boundary_counts_as_non_happy(self):
        self.balance_change(happy=3, negative=1, boundary=2)
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "outweigh" in line], [], lines)
        self.assertIn("scenarios: 3 happy, 1 negative, 2 boundary", lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_007_N2_no_balance_warning_at_prototype(self):
        self.balance_change(happy=3, negative=2, level="prototype")
        code, lines = self.analyze_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual([line for line in lines if "outweigh" in line], [], lines)
        self.assertIn("scenarios: 3 happy, 2 negative, 0 boundary", lines)
        self.assertEqual(lines[-1], "result: OK")

    def test_REQ_ANL_007_B2_no_requirements_no_balance_warning(self):
        self.init("production")
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard", "--capability", "analyze=ANL")
        spec = self.repo.root / "specs/changes/0001-x/spec.md"
        set_file_section(spec, "Requirements", "")  # no requirement at all
        code, lines = self.analyze_unchanged()
        self.assertTrue(lines[0].startswith("analyze 0001-x (assurance: production)"), lines)
        self.assertEqual([line for line in lines if "outweigh" in line], [], lines)
        self.assertIn("scenarios: 0 happy, 0 negative, 0 boundary", lines)


class PlanGateAnalyzeTests(DesignedBase):
    """REQ-ANL-008: the plan gate needs a clean analysis."""

    REFUSED = "error: plan approval refused: fix the analyze errors first"

    def gate_state(self):
        """(status, recorded gates) of the change."""
        text = sdd.change_text(self.dir / "proposal.md")
        return sdd.read_front_matter(text).get("status"), sdd.approvals(text)

    def test_REQ_ANL_008_N1_plan_approval_refused_on_analyze_error(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **extra** (REQ-ANL-009): a component for a requirement nobody wrote")
        self.designed(design=design)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "plan", "--evidence", "Operator: plan ok")
        self.assertEqual(code, 1, out)
        lines = out.rstrip("\n").splitlines()
        self.assertEqual(lines[0], "analyze 0003-x (assurance: production)", out)
        self.assertIn("  - design.md names REQ-ANL-009, which doesn't exist (in this change or the living spec)",
                      lines)
        self.assertEqual(lines[-2:], ["result: FAIL", self.REFUSED], out)
        self.assertEqual(self.gate_state(), ("designed", ["spec"]))
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_ANL_008_S1_warning_alone_does_not_stop_plan_approval(self):
        self.designed(reqs=clause_reqs(statement="X shall print a header; Z shall restore a snapshot."))
        _, analysis = self.repo.run("analyze")  # the warning is there before the gate
        self.assertIn('  - REQ-ANL-001: no scenario exercises the clause "Z shall restore a snapshot" (heuristic)',
                      analysis.splitlines())
        code, out = self.repo.run("approve", "plan", "--evidence", "Operator: plan ok")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.splitlines(), ["0003-x: plan approved → planned"], out)
        self.assertEqual(self.gate_state(), ("planned", ["spec", "plan"]))

    def test_REQ_ANL_008_N2_missing_failure_mode_entry_blocks_plan_gate(self):
        self.designed(design=ANL_DESIGN.split("## Failure modes\n")[0])
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "plan", "--evidence", "Operator: plan ok")
        self.assertEqual(code, 1, out)
        lines = out.rstrip("\n").splitlines()
        self.assertIn('  - design.md has no failure modes: list each as "- FM<n> <what fails> → <scenario>", '
                      'or write "- None — <reason>"', lines)
        self.assertEqual(lines[-2:], ["result: FAIL", self.REFUSED], out)
        self.assertEqual(self.gate_state(), ("designed", ["spec"]))
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ANL_008_B1_error_check_also_reports_is_printed_once(self):
        only_negative = ("- [ ] T1 REQ-ANL-001.N1 Print the error\n"
                         "  - tier: mid\n  - test:\n  - red:\n  - green:\n")
        self.designed(tasks=only_negative)  # S1 has no task: an error check reports too
        _, check_out = self.repo.run("check", "--stage", "plan")
        finding = "  - REQ-ANL-001.S1: no task plans this scenario"
        self.assertEqual(check_out.splitlines().count(finding), 1, check_out)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "plan", "--evidence", "Operator: plan ok")
        self.assertEqual(code, 1, out)
        lines = out.rstrip("\n").splitlines()
        self.assertEqual(lines.count(finding), 1, out)
        self.assertIn("errors (1):", lines)
        self.assertEqual(lines[-2:], ["result: FAIL", self.REFUSED], out)
        self.assertEqual(self.gate_state(), ("designed", ["spec"]))
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_ANL_008_N3_mini_plan_approval_is_unchanged(self):
        self.init("internal")
        self.repo.ok("new", "durations", "--title", "Parse durations", "--capability", "duration=DUR")
        spec = self.repo.root / "specs/changes/0001-durations/proposal.md"
        self.repo.fill("0001-durations")  # a mini change: VALID_REQS and VALID_TASKS
        code, out = self.repo.run("approve", "plan", "--evidence", "Operator in chat: 'approve'")
        self.assertEqual(code, 0, out)
        self.assertEqual(out, "0001-durations: plan approved → planned\n", out)
        text = spec.read_text()
        self.assertEqual(sdd.read_front_matter(text).get("status"), "planned")
        self.assertEqual(sdd.approvals(text), ["plan"])


class NextTests(DesignedBase):
    """REQ-ORC-004, REQ-ORC-005: sdd.py next lists the steps to the next gate."""

    SPEC_GATE = "gate: the operator approves the spec (sdd approve spec)"
    PLAN_GATE = "gate: the operator approves the plan (sdd approve plan)"
    RESULTS_GATE = "gate: the operator approves the results (sdd approve results)"
    REVIEW_GATE = "gate: the operator reviews the verification, then sdd archive"
    GAPS_GATE = "gate: the operator decides on the gaps (amend or accept), then sdd verify"

    def next_unchanged(self, *args):
        """Run next, asserting it changes no file; returns (code, output lines)."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("next", *args)
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out.splitlines()

    def draft(self, level="production", reqs=ANL_REQS, round_=None):
        """The standard draft 0003-x with its requirements written, and a Critic round when given."""
        self.init(level)
        for earlier in ("0001-first", "0002-second"):  # so the new change is numbered 0003
            (self.repo.root / "specs/archive" / earlier).mkdir(parents=True)
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard", "--capability", "analyze=ANL")
        self.dir = self.repo.root / "specs/changes" / self.cid
        set_file_section(self.dir / "spec.md", "Requirements", reqs)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        if round_:
            set_file_section(self.dir / "clarifications.md", "Clarifications", round_)

    def planned(self, **kwargs):
        """The standard change 0003-x designed and then plan-approved (status planned)."""
        self.designed(**kwargs)
        self.repo.ok("approve", "plan", "--evidence", "Operator: plan ok")


    def verifying(self, verification=None, **kwargs):
        """The standard change 0003-x at verifying, with the given text in verification.md's
        Verification section when there is any."""
        self.planned(**kwargs)
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        if verification is not None:
            set_file_section(self.dir / "verification.md", "Verification", verification)


    def case_REQ_ORC_004_S2_spec_approved_lists_design_tasks_analyze_and_plan_gate(self):
        self.spec_approved()
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd design", "2. sdd tasks", "3. sdd analyze", self.PLAN_GATE])

    def case_REQ_ORC_004_S3_designed_with_tasks_lists_analyze_then_the_plan_gate(self):
        self.designed()
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd analyze", self.PLAN_GATE])

    def case_REQ_ORC_004_S1_draft_needing_a_critic_round_lists_clarify(self):
        self.draft()
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd clarify", self.SPEC_GATE])


    def test_REQ_ORC_004_S10_round_with_question_verdicts_keeps_clarify(self):
        self.draft(round_=ANL_ROUND.replace("| REQ-ANL-001 | ok | |", "| REQ-ANL-001 | ? | |"))
        self.repo.ok("advance", "clarifying")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd clarify", self.SPEC_GATE])

    def test_REQ_ORC_004_N7_open_question_with_no_finding_keeps_clarify(self):
        question = "\n- Q1 Should the report be sorted? A) yes B) no — recommended: A\n"
        self.draft(round_=ANL_ROUND + question)  # the round audits every requirement; no finding waits on Q1
        _, check_out = self.repo.run("check", "--stage", "spec")
        self.assertIn("1 open question ([NEEDS CLARIFICATION])", check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd clarify", self.SPEC_GATE])


    def test_REQ_ORC_004_N10_open_marker_keeps_clarify_at_prototype(self):
        reqs = ANL_REQS.replace("the tool shall print a report.",
                                "the tool shall print a report. [NEEDS CLARIFICATION: which format?]")
        self.draft(level="prototype", reqs=reqs)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd clarify", self.SPEC_GATE])

    def case_REQ_ORC_004_B2_no_round_required_no_clarify_step(self):
        self.draft(level="prototype")  # a clean draft at prototype: no Critic round is required
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.SPEC_GATE])

    def case_REQ_ORC_004_B3_complete_round_no_clarify_step(self):
        self.draft(round_=ANL_ROUND)  # production, the round audits every requirement with ok
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.SPEC_GATE])

    def test_REQ_ORC_004_N9_round_predating_an_amendment_adds_no_clarify_step(self):
        self.planned()
        added = ("\n### REQ-ANL-002 The design traces to the requirements\n"
                 "When designed, analyze shall check the trace.\n\n"
                 "| ID | Category | Given | When | Then |\n| --- | --- | --- | --- | --- |\n"
                 "| S1 | happy | a designed change | analyze runs | no finding is printed |\n"
                 "| N1 | validation | a broken change | analyze runs | a finding is printed · nothing is written |\n\n"
                 "- N/A boundary: the trace has no size limit to probe\n"
                 "- N/A access: the trace runs locally with no users\n"
                 "- N/A state: the trace keeps no state between runs\n"
                 "- N/A dependency: the trace calls no other component or service\n")
        set_file_section(self.dir / "spec.md", "Requirements", ANL_REQS + added)
        set_file_section(self.dir / "tasks.md", "Tasks", ANL_TASKS + "".join(
            f"- [ ] T{n} REQ-ANL-002.{sid} Check the trace\n  - tier: mid\n  - test:\n  - red:\n  - green:\n"
            for n, sid in ((3, "S1"), (4, "N1"))))
        set_file_section(self.dir / "proposal.md", "Amendments",
                         "- A1 2026-10-09: the trace was missing → added REQ-ANL-002\n")
        self.repo.ok("approve", "amend", "--evidence", "Operator: accept the new requirement")
        report = sdd.analyze(sdd.Project(self.repo.root), self.dir / "proposal.md", "spec")
        self.assertEqual(len(report.critic), 1, report.critic)  # the round predates REQ-ANL-002
        self.assertIn("REQ-ANL-002: not audited in the latest Critic round", report.critic[0])
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd implement", "2. sdd verify", self.RESULTS_GATE])

    def case_REQ_ORC_004_S4_planned_lists_implement_verify_and_the_results_gate(self):
        tasks = "".join(f"- [ ] T{n} REQ-ANL-001.{sid} Print\n  - tier: mid\n  - test:\n  - red:\n  - green:\n"
                        for n, sid in enumerate(("S1", "N1", "S1", "N1", "S1"), 1))
        self.planned(tasks=tasks)
        path = self.dir / "tasks.md"
        text = path.read_text()
        for task in ("T1", "T2"):  # 2 of 5 tasks ticked
            text = text.replace(f"- [ ] {task} ", f"- [x] {task} ")
        path.write_text(text)
        done = sdd.parse_tasks(sdd.sections(sdd.strip_comments(text)).get("Tasks", ""))[0]
        self.assertEqual([t["done"] for t in done], [True, True, False, False, False])
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd implement", "2. sdd verify", self.RESULTS_GATE])


    def case_REQ_ORC_004_B1_all_tasks_ticked_lists_verify_only(self):
        tasks = "".join(f"- [ ] T{n} REQ-ANL-001.{sid} Print\n  - tier: mid\n  - test:\n  - red:\n  - green:\n"
                        for n, sid in enumerate(("S1", "N1"), 1))
        self.planned(tasks=tasks)
        path = self.dir / "tasks.md"
        path.write_text(path.read_text().replace("- [ ] ", "- [x] "))  # every task ticked
        self.repo.ok("advance", "implementing")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd verify", self.RESULTS_GATE])

    def case_REQ_ORC_004_S7_verifying_with_no_verdict_lists_verify(self):
        self.verifying()
        text = (self.dir / "verification.md").read_text()
        self.assertIsNone(sdd.latest_verdict(sdd.sections(sdd.strip_comments(text)).get("Verification", "")))
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd verify", self.RESULTS_GATE])


    def case_REQ_ORC_004_S8_verifying_with_pass_verdict_lists_no_step(self):
        self.verifying(verification="Verdict: PASS")
        text = (self.dir / "verification.md").read_text()
        verdict = sdd.latest_verdict(sdd.sections(sdd.strip_comments(text)).get("Verification", ""))
        self.assertEqual(verdict[0], "PASS")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.RESULTS_GATE])

    def case_REQ_ORC_004_S13_gaps_verdict_names_the_gaps_gate(self):
        gaps = "Verdict: GAPS — REQ-ANL-001.N1 is not exercised\n"
        self.verifying(verification=gaps)  # standard
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.GAPS_GATE])


    def case_REQ_ORC_004_S5_verified_standard_change_lists_archive(self):
        self.verifying(verification="Verdict: PASS")
        # the verify check needs every task ticked with its evidence, and a test naming each scenario
        tasks = "".join(f"- [x] T{n} REQ-ANL-001.{sid} Print\n  - tier: mid\n"
                        f"  - test: tests/test_analyze.py::test_REQ_ANL_001_{sid}\n"
                        "  - red: pre-existing — the report already prints\n  - green: ok\n"
                        for n, sid in ((1, "S1"), (2, "N1")))
        set_file_section(self.dir / "tasks.md", "Tasks", tasks)
        self.repo.write("tests/test_analyze.py", "def test_REQ_ANL_001_S1(): pass\n\ndef test_REQ_ANL_001_N1(): pass\n")
        self.repo.ok("approve", "results", "--evidence", "Operator: verification accepted")
        status = sdd.read_front_matter(sdd.change_text(self.dir / "proposal.md")).get("status")
        self.assertEqual(status, "verified")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd archive", "gate: none"])

    def case_REQ_ORC_004_S6_mini_change_at_planned_ends_at_the_review_gate(self):
        self.init("internal")
        self.repo.ok("new", "durations", "--title", "Parse durations", "--capability", "duration=DUR")
        cid = "0001-durations"
        self.repo.fill(cid)  # a mini change: one spec.md with VALID_REQS and VALID_TASKS
        self.repo.ok("approve", "plan", "--evidence", "Operator: plan ok")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd implement", "2. sdd verify", self.REVIEW_GATE])

    def mini_draft(self, level="production", round_=None):
        """A clean mini draft 0001-durations at the level: valid spec and tasks, a complete Critic
        round when given."""
        self.init(level)
        self.repo.ok("new", "durations", "--title", "Parse durations", "--capability", "duration=DUR")
        self.mini = "0001-durations"
        reqs = VALID_REQS + "- N/A boundary: the parser has no size limit to probe\n" \
                            "- N/A access: the parser runs locally with no users\n"
        self.repo.fill(self.mini, reqs=reqs, verdict=None)
        if round_:
            self.repo.set_section(self.mini, "Clarifications", round_)

    def case_REQ_ORC_004_S9_clean_mini_draft_prints_the_plan_gate_alone(self):
        self.mini_draft(round_=ANL_ROUND.replace("REQ-ANL-001", "REQ-DUR-001"))
        _, check_out = self.repo.run("check", "--stage", "plan")
        self.assertEqual(check_out.splitlines()[-1], "result: OK", check_out)  # nothing to fix
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.PLAN_GATE])


    def mini_verifying(self):
        """A clean mini change 0001-durations at verifying with its Verdict PASS and tests naming its scenarios."""
        self.init("internal")
        self.repo.ok("new", "durations", "--title", "Parse durations", "--capability", "duration=DUR")
        cid = "0001-durations"
        self.repo.fill(cid, design_and_tasks=DONE_TASKS)  # fill writes Verdict: PASS
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.write("tests/test_dur.py", "test_REQ_DUR_001_S1 test_REQ_DUR_001_N1")
        return cid

    def case_REQ_ORC_004_S11_mini_change_at_verified_prints_review_gate_alone(self):
        cid = self.mini_verifying()
        self.repo.ok("advance", "verified")
        status = sdd.read_front_matter(self.repo.whole(cid)).get("status")
        self.assertEqual(status, "verified")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.REVIEW_GATE])

    def case_REQ_ORC_004_S12_mini_change_at_verifying_with_pass_prints_review_gate_alone(self):
        cid = self.mini_verifying()
        text = self.repo.whole(cid)
        verdict = sdd.latest_verdict(sdd.sections(sdd.strip_comments(text)).get("Verification", ""))
        self.assertEqual(verdict[0], "PASS")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.REVIEW_GATE])

    CONSTITUTION_LINE = "the constitution changed since approval: review it, then sdd approve (constitution)"

    def change_constitution(self):
        """Approve the constitution, then add a rule to it, so that its fingerprint differs."""
        self.repo.ok("approve", "constitution", "--evidence", "Operator: constitution ok")
        c = self.repo.root / "specs/constitution.md"
        c.write_text(c.read_text().replace("## Approvals", "10. A new rule.\n\n## Approvals", 1))
        self.assertTrue(sdd.Project(self.repo.root).constitution_state()["changed"])

    def test_REQ_ORC_004_N8_changed_constitution_prints_its_line_alone(self):
        self.draft()  # a draft that would list "1. sdd clarify" and the spec gate
        self.change_constitution()
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.CONSTITUTION_LINE])

    AMEND_GATE = "gate: the operator approves the amendment (sdd approve amend)"

    def edit_approved_spec(self):
        """Change a Then cell of the approved spec, leaving the Amendments section untouched."""
        path = self.dir / "spec.md"
        text = path.read_text()
        self.assertIn("| it prints the report |", text)
        path.write_text(text.replace("| it prints the report |", "| it prints the whole report |", 1))

    def test_REQ_ORC_004_N3_edited_spec_lists_amend_then_its_gate(self):
        self.planned()
        self.edit_approved_spec()
        _, check_out = self.repo.run("check")
        self.assertIn("the spec changed since it was approved", check_out)  # check's lock error
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd amend", self.AMEND_GATE])


    def test_REQ_ORC_004_N11_logged_edit_prints_amendment_gate_alone(self):
        self.planned()
        self.edit_approved_spec()
        set_file_section(self.dir / "proposal.md", "Amendments",
                         "- A1 2026-10-21: the report wording changed → the Then cell\n")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.AMEND_GATE])

    def test_REQ_ORC_004_N13_blocked_change_with_unlogged_edit_lists_amend(self):
        self.planned()
        self.edit_approved_spec()
        self.repo.ok("advance", "blocked")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd amend", self.AMEND_GATE])

    def test_REQ_ORC_004_N12_blocked_change_with_changed_constitution_prints_its_line(self):
        self.planned()
        self.change_constitution()
        self.repo.ok("advance", "blocked")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.CONSTITUTION_LINE])


    def test_REQ_ORC_004_N1_blocked_change_prints_its_blocker_line(self):
        self.planned()
        self.repo.ok("advance", "blocked")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["blocked: resolve the blocker, then sdd status"])

    def test_REQ_ORC_004_N2_abandoned_change_prints_nothing_to_run(self):
        self.draft()
        self.repo.ok("advance", "abandoned")  # abandoning clears the active change, so name it
        code, lines = self.next_unchanged("--change", "0003-x")
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["nothing to run: the change is abandoned"])

    def test_REQ_ORC_004_N14_abandoned_change_beats_changed_constitution(self):
        self.planned()
        self.change_constitution()
        self.repo.ok("advance", "abandoned")
        code, lines = self.next_unchanged("--change", "0003-x")
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["nothing to run: the change is abandoned"])

    def test_REQ_ORC_004_N15_unknown_status_is_refused(self):
        self.draft()
        proposal = self.dir / "proposal.md"
        proposal.write_text(proposal.read_text().replace("status: draft", "status: drafty", 1))
        code, lines = self.next_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual(lines, ['error: cannot list steps: unknown status "drafty"'])


    def test_REQ_ORC_004_N4_no_active_change_refused(self):
        self.draft()
        (self.repo.root / "specs/.sdd/active").write_text("\n")  # no active change
        code, lines = self.next_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual(lines, ['error: no active change: start one with `sdd quick "<idea>"`'])

    def test_REQ_ORC_004_N5_uninitialized_repository_refused(self):
        code, lines = self.next_unchanged()
        self.assertEqual(code, 1, lines)
        self.assertEqual(lines, ["error: this repository is not initialized: run `sdd init` first"])
        self.assertFalse((self.repo.root / "specs").exists())

    def case_REQ_ORC_004_N6_unknown_change_id_refused(self):
        self.draft()
        code, lines = self.next_unchanged("--change", "9999-none")
        self.assertEqual(code, 1, lines)
        self.assertEqual(lines, ["error: no change '9999-none' in specs/changes/"])

    def case_REQ_ORC_004_N6_archived_change_id_refused(self):
        self.draft()
        self.dir.rename(self.repo.root / "specs/archive" / self.cid)  # the change is archived
        code, lines = self.next_unchanged("--change", self.cid)
        self.assertEqual(code, 1, lines)
        self.assertEqual(lines, [f"error: no change '{self.cid}' in specs/changes/"])

    def case_REQ_ORC_005_S1_draft_with_no_requirements_lists_specify_first(self):
        self.draft(reqs="")
        _, check_out = self.repo.run("check", "--stage", "spec")
        self.assertIn("  - no requirements yet: add at least one '### REQ-<PREFIX>-<NNN> Title' block",
                      check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd specify", "2. sdd clarify", self.SPEC_GATE])

    def test_REQ_ORC_005_N1_spec_error_puts_specify_before_clarify(self):
        reqs = ANL_REQS.replace("- N/A boundary: the report has no size limit to probe\n", "")
        self.draft(reqs=reqs, round_=ANL_ROUND)  # a complete round: clarify alone would not apply
        _, check_out = self.repo.run("check", "--stage", "spec")
        self.assertIn("  - REQ-ANL-001: missing boundary coverage (Boundaries): add a scenario or "
                      "'- N/A boundary: <reason>'", check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd specify", self.SPEC_GATE])


    def test_REQ_ORC_005_N5_question_verdicts_alone_do_not_add_specify(self):
        self.draft(round_=ANL_ROUND.replace("| REQ-ANL-001 | ok | |", "| REQ-ANL-001 | ? | |"))
        _, check_out = self.repo.run("check", "--stage", "spec")
        self.assertIn("  - Round 1: REQ-ANL-001 has no verdict (write ok or issues)", check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd clarify", self.SPEC_GATE])

    def case_REQ_ORC_005_S2_designed_with_no_tasks_lists_tasks_first(self):
        self.designed(tasks="")
        _, check_out = self.repo.run("check", "--stage", "plan")
        self.assertIn("  - no tasks yet: add one '- [ ] T1 REQ-...S1 ...' task per scenario",
                      check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd tasks", "2. sdd analyze", self.PLAN_GATE])

    def case_REQ_ORC_005_S3_design_error_puts_design_first(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **extra** (REQ-ANL-009): a component for a requirement nobody wrote")
        self.designed(design=design)
        _, analyze_out = self.repo.run("analyze")
        self.assertIn("  - design.md names REQ-ANL-009, which doesn't exist (in this change or the living spec)",
                      analyze_out.splitlines(), analyze_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd design", "2. sdd analyze", self.PLAN_GATE])

    def test_REQ_ORC_005_N3_design_error_and_no_tasks_lists_design_then_tasks(self):
        design = ANL_DESIGN.replace("- **analyze** (REQ-ANL-001): prints the report",
                                    "- **analyze** (REQ-ANL-001): prints the report\n"
                                    "- **extra** (REQ-ANL-009): a component for a requirement nobody wrote")
        self.designed(design=design, tasks="")
        _, analyze_out = self.repo.run("analyze")
        self.assertIn("  - design.md names REQ-ANL-009, which doesn't exist (in this change or the living spec)",
                      analyze_out.splitlines(), analyze_out)
        _, check_out = self.repo.run("check", "--stage", "plan")
        self.assertIn("  - no tasks yet: add one '- [ ] T1 REQ-...S1 ...' task per scenario",
                      check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd design", "2. sdd tasks", "3. sdd analyze", self.PLAN_GATE])


    def test_REQ_ORC_005_N6_contract_error_puts_design_first(self):
        self.designed(design=contract_design(["- interface: sdd.py analyze"]))
        _, analyze_out = self.repo.run("analyze")
        self.assertIn('  - the interface "sdd.py analyze" has no contract entry '
                      '(add "### sdd.py analyze" under ## Contracts)', analyze_out.splitlines(), analyze_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd design", "2. sdd analyze", self.PLAN_GATE])

    def case_REQ_ORC_005_B2_failure_mode_error_puts_design_first(self):
        self.designed(design=fm_design("- FM1 the queue is full"))
        _, analyze_out = self.repo.run("analyze")
        self.assertIn("  - Failure modes: FM1 has no outcome (end the line with → <scenarios> or → N/A: <reason>)",
                      analyze_out.splitlines(), analyze_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd design", "2. sdd analyze", self.PLAN_GATE])

    def case_REQ_ORC_005_B1_warnings_alone_add_no_fixing_step(self):
        self.designed(reqs=clause_reqs(statement="X shall print a header; Z shall restore a snapshot."))
        _, analyze_out = self.repo.run("analyze")
        self.assertIn('  - REQ-ANL-001: no scenario exercises the clause "Z shall restore a snapshot" (heuristic)',
                      analyze_out.splitlines(), analyze_out)
        self.assertIn("result: OK", analyze_out.splitlines(), analyze_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd analyze", self.PLAN_GATE])

    def test_REQ_ORC_005_N4_check_error_at_planned_adds_no_fixing_step(self):
        self.planned()
        tasks = self.dir / "tasks.md"
        tasks.write_text(tasks.read_text() + "- [ ] T9 REQ-ANL-001.S9 Print nothing\n"
                         "  - tier: mid\n  - test:\n  - red:\n  - green:\n")
        _, check_out = self.repo.run("check", "--stage", "plan")
        self.assertIn("  - T9: references unknown scenario REQ-ANL-001.S9", check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd implement", "2. sdd verify", self.RESULTS_GATE])

    def case_REQ_ORC_005_S4_mini_draft_lists_specify_tasks_clarify(self):
        self.init("production")
        self.repo.ok("new", "durations", "--title", "Parse durations", "--capability", "duration=DUR")
        _, check_out = self.repo.run("check", "--stage", "plan")  # a new mini draft: nothing written yet
        self.assertIn("  - no requirements yet: add at least one '### REQ-<PREFIX>-<NNN> Title' block",
                      check_out.splitlines(), check_out)
        self.assertIn("  - no tasks yet: add one '- [ ] T1 REQ-...S1 ...' task per scenario",
                      check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd specify", "2. sdd tasks", "3. sdd clarify", self.PLAN_GATE])


    def test_REQ_ORC_005_N2_mini_draft_with_no_tasks_lists_tasks(self):
        self.mini_draft(round_=ANL_ROUND.replace("REQ-ANL-001", "REQ-DUR-001"))
        self.repo.set_section(self.mini, "Tasks", "")
        _, check_out = self.repo.run("check", "--stage", "plan")
        self.assertIn("  - no tasks yet: add one '- [ ] T1 REQ-...S1 ...' task per scenario",
                      check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd tasks", self.PLAN_GATE])

    def test_REQ_ORC_005_N7_mini_draft_missing_coverage_lists_tasks(self):
        self.mini_draft(round_=ANL_ROUND.replace("REQ-ANL-001", "REQ-DUR-001"))
        self.repo.set_section(self.mini, "Tasks", "- [ ] T1 REQ-DUR-001.S1 Parse\n  - tier: mid\n"
                                                  "  - test:\n  - red:\n  - green:\n")  # N1 has no task
        _, spec_out = self.repo.run("check", "--stage", "spec")
        self.assertNotIn("  - REQ-DUR-001.N1: no task plans this scenario", spec_out.splitlines(), spec_out)
        _, check_out = self.repo.run("check", "--stage", "plan")
        self.assertIn("  - REQ-DUR-001.N1: no task plans this scenario", check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd tasks", self.PLAN_GATE])

    def test_REQ_ORC_005_N8_plan_error_at_designed_lists_tasks(self):
        only_negative = ("- [ ] T1 REQ-ANL-001.N1 Print the error\n"
                         "  - tier: mid\n  - test:\n  - red:\n  - green:\n")
        self.designed(tasks=only_negative)  # scenario S1 has no task
        _, check_out = self.repo.run("check", "--stage", "plan")
        self.assertIn("  - REQ-ANL-001.S1: no task plans this scenario", check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd tasks", "2. sdd analyze", self.PLAN_GATE])

    def each(self, cases):
        """Run each case on a fresh repository, as its own subtest named by its scenario."""
        for scenario, case in cases:
            with self.subTest(scenario):
                self.repo = Repo()
                self.addCleanup(self.repo.close)
                case()

    def case_REQ_ORC_004_S13_mini(self):
        cid = self.mini_verifying()
        self.repo.set_section(cid, "Verification", "Verdict: GAPS — REQ-DUR-001.N1 is not exercised\n")
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.GAPS_GATE])

    def test_REQ_ORC_005_S1_S4_a_draft_with_no_requirements_lists_specify_first(self):
        self.each([
            ("S1", self.case_REQ_ORC_005_S1_draft_with_no_requirements_lists_specify_first),
            ("S4", self.case_REQ_ORC_005_S4_mini_draft_lists_specify_tasks_clarify),
        ])

    def test_REQ_ORC_005_S2_S3_a_designed_change_lists_tasks_or_design_before_analyze(self):
        self.each([
            ("S2", self.case_REQ_ORC_005_S2_designed_with_no_tasks_lists_tasks_first),
            ("S3", self.case_REQ_ORC_005_S3_design_error_puts_design_first),
        ])

    def test_REQ_ORC_005_B1_B2_warnings_or_a_failure_mode_error_list_the_right_steps(self):
        self.each([
            ("B1", self.case_REQ_ORC_005_B1_warnings_alone_add_no_fixing_step),
            ("B2", self.case_REQ_ORC_005_B2_failure_mode_error_puts_design_first),
        ])

    def test_REQ_ORC_004_S1_S9_B2_B3_a_clean_covered_draft_lists_clarify_or_no_step_then_its_gate(self):
        self.each([
            ("S1", self.case_REQ_ORC_004_S1_draft_needing_a_critic_round_lists_clarify),
            ("S9", self.case_REQ_ORC_004_S9_clean_mini_draft_prints_the_plan_gate_alone),
            ("B2", self.case_REQ_ORC_004_B2_no_round_required_no_clarify_step),
            ("B3", self.case_REQ_ORC_004_B3_complete_round_no_clarify_step),
        ])

    def test_REQ_ORC_004_S2_S3_spec_approved_or_designed_lists_design_tasks_analyze(self):
        self.each([
            ("S2", self.case_REQ_ORC_004_S2_spec_approved_lists_design_tasks_analyze_and_plan_gate),
            ("S3", self.case_REQ_ORC_004_S3_designed_with_tasks_lists_analyze_then_the_plan_gate),
        ])

    def test_REQ_ORC_004_S4_B1_planned_or_implementing_lists_implement_and_verify(self):
        self.each([
            ("S4", self.case_REQ_ORC_004_S4_planned_lists_implement_verify_and_the_results_gate),
            ("B1", self.case_REQ_ORC_004_B1_all_tasks_ticked_lists_verify_only),
        ])

    def test_REQ_ORC_004_S5_S6_S11_S12_verified_planned_mini_and_verifying_mini_list_their_steps(self):
        self.each([
            ("S5", self.case_REQ_ORC_004_S5_verified_standard_change_lists_archive),
            ("S6", self.case_REQ_ORC_004_S6_mini_change_at_planned_ends_at_the_review_gate),
            ("S11", self.case_REQ_ORC_004_S11_mini_change_at_verified_prints_review_gate_alone),
            ("S12", self.case_REQ_ORC_004_S12_mini_change_at_verifying_with_pass_prints_review_gate_alone),
        ])

    def test_REQ_ORC_004_S7_S8_S13_verifying_lists_verify_no_step_or_the_gaps_gate(self):
        self.each([
            ("S7", self.case_REQ_ORC_004_S7_verifying_with_no_verdict_lists_verify),
            ("S8", self.case_REQ_ORC_004_S8_verifying_with_pass_verdict_lists_no_step),
            ("S13", self.case_REQ_ORC_004_S13_gaps_verdict_names_the_gaps_gate),
            ("S13 mini", self.case_REQ_ORC_004_S13_mini),
        ])

    def test_REQ_ORC_004_N6_unknown_or_archived_change_id_refused(self):
        self.each([
            ("N6 unknown", self.case_REQ_ORC_004_N6_unknown_change_id_refused),
            ("N6 archived", self.case_REQ_ORC_004_N6_archived_change_id_refused),
        ])

    PROPOSE_ALL = ("1. sdd propose: finish the interview (missing: why, outcome, users, today, scope, priority, "
                   "must-never, unknowns, stakeholders)")

    def test_REQ_ORC_005_S5_an_uncovered_topic_lists_propose_first(self):
        self.draft()  # production, requirements, no Critic round
        self.assertIn("type: feature", (self.dir / "proposal.md").read_text())
        self.repo.set_topics(self.cid, covered_except("why", "outcome", "stakeholders"))
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd propose: finish the interview (missing: why, outcome, stakeholders)",
                                 "2. sdd clarify", self.SPEC_GATE])

    def test_REQ_ORC_005_S6_a_mini_draft_with_no_topics_lists_propose_then_specify_tasks_clarify(self):
        self.init("production")
        self.repo.ok("new", "durations", "--title", "Parse durations", "--capability", "duration=DUR")
        self.repo.set_topics("0001-durations", None)  # no Topics section, no requirements, no tasks
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.PROPOSE_ALL, "2. sdd specify", "3. sdd tasks", "4. sdd clarify",
                                 self.PLAN_GATE])

    def test_REQ_ORC_005_N9_placeholder_answers_and_short_reasons_are_missing(self):
        self.draft()
        self.repo.set_topics(self.cid, covered_except(replace={
            "users": ("users", "TBD", "product owner"),
            "priority": ("priority", "N/A: later", "product owner")}))
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd propose: finish the interview (missing: users, priority)",
                                 "2. sdd clarify", self.SPEC_GATE])

    def test_REQ_ORC_005_B3_one_uncovered_topic_is_listed_alone(self):
        self.draft()
        self.repo.set_topics(self.cid, covered_except("priority"))
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd propose: finish the interview (missing: priority)",
                                 "2. sdd clarify", self.SPEC_GATE])

    def test_REQ_ORC_005_B4_an_empty_source_lists_the_topic_and_no_specify(self):
        self.draft(round_=ANL_ROUND)  # a complete round, no other spec error
        self.repo.set_topics(self.cid, covered_except(replace={"why": ("why", "the why answer", "")}))
        _, check_out = self.repo.run("check", "--stage", "spec")
        self.assertIn("  - topic why has no source", check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd propose: finish the interview (missing: why)", self.SPEC_GATE])
        self.assertNotIn("sdd specify", "\n".join(lines))

    def test_REQ_ORC_005_N10_propose_and_specify_with_another_spec_error(self):
        reqs = ANL_REQS.replace("- N/A boundary: the report has no size limit to probe\n", "")
        self.draft(reqs=reqs)  # the S5 draft, with a requirement missing its boundary coverage
        self.repo.set_topics(self.cid, covered_except("why", "outcome", "stakeholders"))
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd propose: finish the interview (missing: why, outcome, stakeholders)",
                                 "2. sdd specify", "3. sdd clarify", self.SPEC_GATE])

    def test_REQ_ORC_005_N11_a_table_without_the_source_column_lists_all_topics_and_no_specify(self):
        self.draft(round_=ANL_ROUND)
        rows = "".join(f"| {name} | the {name} answer |\n" for name in TOPIC_NAMES)
        self.repo.set_topics(self.cid, "| Topic | Answer |\n| --- | --- |\n" + rows)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.PROPOSE_ALL, self.SPEC_GATE])
        self.assertNotIn("sdd specify", "\n".join(lines))

    def test_REQ_ORC_005_N12_a_duplicate_topic_row_lists_specify_and_no_propose(self):
        self.draft(round_=ANL_ROUND)
        self.repo.set_topics(self.cid, covered_except(extra=[("outcome", "another outcome", "product owner")]))
        _, check_out = self.repo.run("check", "--stage", "spec")
        self.assertIn("  - topic outcome is recorded twice", check_out.splitlines(), check_out)
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd specify", self.SPEC_GATE])
        self.assertNotIn("propose", "\n".join(lines))

    def test_REQ_ORC_005_N13_a_defect_draft_gets_no_propose_line(self):
        self.init("production")
        self.repo.ok("new", "x", "--title", "Fix", "--size", "standard", "--type", "defect",
                     "--capability", "duration=DUR")
        self.repo.set_topics("0001-x", None)  # a defect draft with no Topics section, nothing written yet
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd specify", "2. sdd clarify", self.SPEC_GATE])  # the steps as before

    def test_REQ_ORC_005_N14_a_spec_approved_change_gets_no_propose_line(self):
        self.spec_approved()
        path = self.dir / "proposal.md"
        self.repo.set_topics(self.cid, None)  # approved before this version: no Topics section,
        path.write_text(re.sub(r"^spec_hash: \S+$", "spec_hash: " + sdd.spec_hash(sdd.change_text(path),
                                                                                  path.read_text()),
                               path.read_text(), flags=re.M))  # and the lock written without it
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["1. sdd design", "2. sdd tasks", "3. sdd analyze", self.PLAN_GATE])

    def test_REQ_ORC_005_N15_a_changed_constitution_shows_only_its_line(self):
        self.draft()
        self.repo.set_topics(self.cid, covered_except("why", "outcome", "stakeholders"))  # the S5 draft
        self.change_constitution()
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, [self.CONSTITUTION_LINE])

    def test_REQ_ORC_005_N16_a_blocked_feature_change_shows_only_the_blocked_line(self):
        self.draft()
        self.repo.set_topics(self.cid, None)
        self.repo.ok("advance", "blocked")
        self.assertIn("blocked_from: draft", (self.dir / "proposal.md").read_text())
        code, lines = self.next_unchanged()
        self.assertEqual(code, 0, lines)
        self.assertEqual(lines, ["blocked: resolve the blocker, then sdd status"])


class StatusAnalyzeTests(DesignedBase):
    """REQ-ORC-006: status points to analyze before the plan gate."""

    NEXT_ANALYZE = "sdd analyze, then ask for plan approval"

    def test_REQ_ORC_006_S1_status_points_to_analyze_in_text(self):
        self.designed()
        before = snapshot(self.repo.root)
        _, check_out = self.repo.run("check")
        self.assertEqual(check_out.splitlines()[-1], "result: OK", check_out)  # a clean change at designed
        code, out = self.repo.run("status")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.rstrip("\n").splitlines()[-1], f"next: {self.NEXT_ANALYZE}", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ORC_006_S2_status_points_to_analyze_in_json(self):
        self.designed()
        before = snapshot(self.repo.root)
        code, out = self.repo.run("status", "--json")
        self.assertEqual(code, 0, out)
        self.assertEqual(json.loads(out)["next"], self.NEXT_ANALYZE)
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_ORC_006_N1_no_tasks_keeps_the_next_line(self):
        self.designed(tasks="")
        _, check_out = self.repo.run("check", "--stage", "plan")
        self.assertIn("  - no tasks yet: add one '- [ ] T1 REQ-...S1 ...' task per scenario",
                      check_out.splitlines(), check_out)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("status")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.rstrip("\n").splitlines()[-1], "next: sdd tasks", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ORC_006_N2_check_error_keeps_the_next_line(self):
        self.designed(tasks=ANL_TASKS + "- [ ] T9 REQ-ANL-001.S9 Print nothing\n"
                                        "  - tier: mid\n  - test:\n  - red:\n  - green:\n")
        _, check_out = self.repo.run("check", "--stage", "plan")
        self.assertIn("  - T9: references unknown scenario REQ-ANL-001.S9", check_out.splitlines(), check_out)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("status")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.rstrip("\n").splitlines()[-1],
                         "next: fix the check errors (sdd.py check), then ask for plan approval", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ORC_006_B1_planned_keeps_the_next_line(self):
        self.designed()
        self.repo.ok("approve", "plan", "--evidence", "Operator: plan ok")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("status")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.rstrip("\n").splitlines()[-1], "next: sdd implement", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ORC_006_B2_warnings_only_gives_the_new_next_line(self):
        self.designed(reqs=clause_reqs(statement="X shall print a header; Z shall restore a snapshot."))
        _, analyze_out = self.repo.run("analyze")
        self.assertIn('  - REQ-ANL-001: no scenario exercises the clause "Z shall restore a snapshot" (heuristic)',
                      analyze_out.splitlines(), analyze_out)
        self.assertIn("result: OK", analyze_out.splitlines(), analyze_out)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("status")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.rstrip("\n").splitlines()[-1], f"next: {self.NEXT_ANALYZE}", out)
        self.assertEqual(snapshot(self.repo.root), before)


# ---------------------------------------------------------------- change 0005-scoped-test-runs (EVD)

COMPONENT_LINE = "- Test component: `python3 -m unittest tests.test_x -k REQ_{prefix}_`"


class ComponentCommandTests(DesignedBase):
    """REQ-EVD-004: the design names a component test command."""

    def design_with(self, *lines):
        """ANL_DESIGN without its Test component line, and the given lines after the Test command line."""
        marker = "- Test command: `python3 -m unittest`"
        bare = ANL_DESIGN.replace("- Test component: `python3 -m unittest tests.test_sdd -k REQ_{prefix}_`\n", "")
        return bare.replace(marker, "\n".join([marker, *lines]))

    def check_plan(self, design):
        """Design a change with the given design, then check it at the plan stage."""
        self.designed(design=design)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", "plan")
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out

    def test_REQ_EVD_004_N1_component_command_without_prefix_is_an_error(self):
        code, out = self.check_plan(self.design_with("- Test component: `python3 -m unittest`"))
        self.assertEqual(code, 1, out)
        errors = [line for line in out.splitlines() if "Test component" in line and "{prefix}" in line]
        self.assertEqual(len(errors), 1, out)
        self.assertEqual(out.splitlines()[-1], "result: FAIL")

    def test_REQ_EVD_004_S1_valid_component_command_raises_no_message(self):
        code, out = self.check_plan(self.design_with(COMPONENT_LINE))
        self.assertEqual(code, 0, out)
        self.assertNotIn("Test component", out)
        self.assertEqual(out.splitlines()[-1], "result: OK")

    def test_REQ_EVD_004_N2_component_command_with_unclosed_quote_is_an_error(self):
        code, out = self.check_plan(self.design_with("- Test component: `runner -k 'REQ_{prefix}`"))
        self.assertEqual(code, 1, out)
        errors = [line for line in out.splitlines() if "Test component" in line and "quote that is not closed" in line]
        self.assertEqual(len(errors), 1, out)
        self.assertEqual(out.splitlines()[-1], "result: FAIL")

    def test_REQ_EVD_004_N3_second_component_line_is_an_error(self):
        code, out = self.check_plan(self.design_with(COMPONENT_LINE, COMPONENT_LINE))
        self.assertEqual(code, 1, out)
        self.assertIn('  - the design has more than one "Test component:" line: keep one', out.splitlines())
        self.assertEqual(out.splitlines()[-1], "result: FAIL")

    SKIPPED = ('  - the design has no "Test component:" line (or it is empty): '
               'the component checkpoints will be skipped')

    def test_REQ_EVD_004_B1_no_component_command_warns(self):
        code, out = self.check_plan(self.design_with())
        self.assertEqual(code, 0, out)
        self.assertIn("warnings (1):", out.splitlines())
        self.assertIn(self.SKIPPED, out.splitlines())
        self.assertEqual(out.splitlines()[-1], "result: OK")

    def test_REQ_EVD_004_B2_empty_component_command_warns(self):
        code, out = self.check_plan(self.design_with("- Test component:"))
        self.assertEqual(code, 0, out)
        self.assertIn("warnings (1):", out.splitlines())
        self.assertIn(self.SKIPPED, out.splitlines())
        self.assertEqual(out.splitlines()[-1], "result: OK")

    def test_REQ_EVD_004_B5_component_line_without_list_marker_does_not_count(self):
        code, out = self.check_plan(self.design_with("Test component: `runner -k REQ_{prefix}_`"))
        self.assertEqual(code, 0, out)
        self.assertIn("warnings (1):", out.splitlines())
        self.assertIn(self.SKIPPED, out.splitlines())
        self.assertEqual(out.splitlines()[-1], "result: OK")

    def test_REQ_EVD_004_B3_spec_stage_ignores_the_component_command(self):
        self.init("production")
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard", "--capability", "analyze=ANL")
        directory = self.repo.root / "specs/changes/0001-x"
        set_file_section(directory / "spec.md", "Requirements", ANL_REQS)
        set_file_section(directory / "spec.md", "Known gaps", "- None\n")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", "spec")
        self.assertNotIn("Test component", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_EVD_004_B6_mini_change_reads_its_design_notes(self):
        self.init()
        cid = self.new()
        tasks = VALID_TASKS.replace("- Test command: `python3 -m unittest`\n",
                                    "- Test command: `python3 -m unittest`\n"
                                    "- Test component: `runner -k REQ_{prefix}_`\n", 1)
        self.repo.fill(cid, design_and_tasks=tasks)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", "plan")
        self.assertEqual(code, 0, out)
        self.assertNotIn("Test component", out)
        self.assertEqual(snapshot(self.repo.root), before)


# ---------------------------------------------------------------- change 0005-scoped-test-runs (DEF)

DEFECT_HEADER = "| ID | Status | Severity | Decision | Capability | Change | Test | Evidence | Close evidence |"
DEFECT_SEPARATOR = "| --- " * 9 + "|"


def defect_row(*cells):
    """A defect row as the script writes it: '| ' + cells joined by ' | ' + ' |'."""
    return "| " + " | ".join(cells) + " |"


def defect_log(*rows):
    """A valid specs/defects.md text with the header, the separator and the given rows."""
    return "\n".join(["# Defects", "", DEFECT_HEADER, DEFECT_SEPARATOR, *rows]) + "\n"


CLI_LIVING = "---\ncapability: cli\nprefix: CLI\n---\n\n## Requirements\n"


class DefectAddTests(Base):
    """REQ-DEF-001: sdd.py defect add appends a row to specs/defects.md."""

    def setUp(self):
        super().setUp()
        self.init()
        for n in range(1, 7):  # so the new change is numbered 0007
            (self.repo.root / f"specs/archive/{n:04d}-old").mkdir(parents=True)
        self.cid = self.new("x")
        self.log = self.repo.root / "specs" / "defects.md"

    def test_REQ_DEF_001_S1_first_defect_creates_the_log(self):
        self.assertEqual(self.cid, "0007-x")
        code, out = self.repo.run("defect", "add", "--test", "test_REQ_DUR_001_S1_parses", "--severity", "critical")
        self.assertEqual(code, 0, out)
        row = defect_row("D1", "open", "critical", "undecided", "DUR", "0007-x", "test_REQ_DUR_001_S1_parses", "", "")
        self.assertEqual(row, "| D1 | open | critical | undecided | DUR | 0007-x | test_REQ_DUR_001_S1_parses |  |  |")
        self.assertEqual(self.log.read_text(), "\n".join(["# Defects", "", DEFECT_HEADER, DEFECT_SEPARATOR, row]) + "\n")
        self.assertEqual(out.strip(), "D1 added (critical, DUR)")

    D1_OPEN = defect_row("D1", "open", "critical", "undecided", "DUR", "0007-x", "test_REQ_DUR_001_S1_parses", "", "")
    D2_CLOSED = defect_row("D2", "closed", "minor", "fix-now", "DUR", "0007-x", "test_REQ_DUR_001_S2_x",
                           "Fix it", "T4 green")

    def test_REQ_DEF_001_S2_next_number_is_highest_plus_one(self):
        before = defect_log(self.D1_OPEN, self.D2_CLOSED)
        self.log.write_text(before)
        code, out = self.repo.run("defect", "add", "--test", "test_REQ_DUR_001_N1_x", "--severity", "minor")
        self.assertEqual(code, 0, out)
        d3 = defect_row("D3", "open", "minor", "undecided", "DUR", "0007-x", "test_REQ_DUR_001_N1_x", "", "")
        self.assertEqual(self.log.read_text(), before + d3 + "\n")
        self.assertEqual(out.strip(), "D3 added (minor, DUR)")

    def only_row(self):
        """The cells of the log's single row."""
        rows = [line for line in self.log.read_text().splitlines() if line.startswith("| D")]
        self.assertEqual(len(rows), 1, rows)
        return sdd.table_cells(rows[0])

    def test_REQ_DEF_001_S3_capability_option_names_the_capability(self):
        self.repo.write("specs/capabilities/cli/spec.md", CLI_LIVING)
        code, out = self.repo.run("defect", "add", "--test", "test_legacy_total", "--severity", "major",
                                  "--capability", "CLI")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.only_row(), ["D1", "open", "major", "undecided", "CLI", "0007-x", "test_legacy_total",
                                           "", ""])
        self.assertEqual(out.strip(), "D1 added (major, CLI)")

    def refused(self, *args, code=1):
        """Run defect add with the args; it must exit with code, create no log and change no file."""
        before = snapshot(self.repo.root)
        result, out = self.repo.run("defect", "add", *args)
        self.assertEqual(result, code, out)
        self.assertFalse(self.log.exists(), out)
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def test_REQ_DEF_001_N1_unknown_severity_is_a_usage_error(self):
        out = self.refused("--test", "test_x", "--severity", "blocker", code=2)
        error = [line for line in out.splitlines() if "invalid choice" in line]
        self.assertEqual(len(error), 1, out)
        for severity in ("critical", "major", "minor"):
            self.assertIn(severity, error[0].split("choose from", 1)[1])

    def test_REQ_DEF_001_N2_name_without_requirement_id_asks_for_capability(self):
        out = self.refused("--test", "test_legacy_total", "--severity", "major")
        self.assertIn("error: the test name carries no requirement ID: name the capability with "
                      "--capability <PREFIX>", out)

    def test_REQ_DEF_001_N4_empty_test_name_refused(self):
        out = self.refused("--test", "", "--severity", "minor")
        self.assertIn("error: the test name is empty", out)

    def test_REQ_DEF_001_N7_capability_must_be_a_known_prefix(self):
        out = self.refused("--test", "test_legacy_total", "--severity", "minor", "--capability", "dur")
        self.assertIn('error: capability "dur" is not a prefix of the living spec or of 0007-x', out)
        out = self.refused("--test", "test_REQ_ZZZ_001_S1", "--severity", "minor")
        self.assertIn('error: capability "ZZZ" is not a prefix of the living spec or of 0007-x', out)

    def test_REQ_DEF_001_N8_unknown_change_refused(self):
        out = self.refused("--test", "test_REQ_DUR_001_S1_parses", "--severity", "minor", "--change", "9999-none")
        self.assertIn("error: no change '9999-none' in specs/changes/", out)

    def test_REQ_DEF_001_N6_no_active_change_refused(self):
        (self.repo.root / "specs/.sdd/active").write_text("\n")
        out = self.refused("--test", "test_REQ_DUR_001_S1_parses", "--severity", "minor")
        self.assertIn("error: no active change", out)

    def test_REQ_DEF_001_N5_one_open_defect_per_test(self):
        before = defect_log(self.D1_OPEN).encode()
        self.log.write_bytes(before)
        code, out = self.repo.run("defect", "add", "--test", "test_REQ_DUR_001_S1_parses", "--severity", "major")
        self.assertEqual(code, 1, out)
        self.assertIn("error: test_REQ_DUR_001_S1_parses already has an open defect: D1", out)
        self.assertEqual(self.log.read_bytes(), before)

    def test_REQ_DEF_001_B1_closed_defect_does_not_block_a_new_one(self):
        closed = defect_row("D1", "closed", "critical", "fix-now", "DUR", "0007-x", "test_REQ_DUR_001_S1_parses",
                            "Fix it", "T4 green")
        before = defect_log(closed)
        self.log.write_text(before)
        code, out = self.repo.run("defect", "add", "--test", "test_REQ_DUR_001_S1_parses", "--severity", "minor")
        self.assertEqual(code, 0, out)
        d2 = defect_row("D2", "open", "minor", "undecided", "DUR", "0007-x", "test_REQ_DUR_001_S1_parses", "", "")
        self.assertEqual(self.log.read_text(), before + d2 + "\n")

    def test_REQ_DEF_001_B2_pipe_in_the_test_name_is_escaped(self):
        code, out = self.repo.run("defect", "add", "--test", "test_REQ_DUR_001_S1[a|b]", "--severity", "minor")
        self.assertEqual(code, 0, out)
        row = self.log.read_text().splitlines()[-1]
        self.assertEqual(row, "| D1 | open | minor | undecided | DUR | 0007-x | test_REQ_DUR_001_S1[a\\|b] |  |  |")
        self.assertEqual(self.only_row(), ["D1", "open", "minor", "undecided", "DUR", "0007-x",
                                           "test_REQ_DUR_001_S1[a|b]", "", ""])
        _, out = self.repo.run("check")
        self.assertNotIn("defects.md", out)

    def test_REQ_DEF_001_B3_first_requirement_id_in_the_name_counts(self):
        self.repo.write("specs/capabilities/cli/spec.md", CLI_LIVING)
        code, out = self.repo.run("defect", "add", "--test", "REQ-CLI-001.S1 then req_dur_001_s2", "--severity", "minor")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.only_row()[4], "CLI")
        self.assertEqual(out.strip(), "D1 added (minor, CLI)")

    def test_REQ_DEF_001_B4_capability_option_wins_over_the_name(self):
        self.repo.write("specs/capabilities/cli/spec.md", CLI_LIVING)
        code, out = self.repo.run("defect", "add", "--test", "test_REQ_DUR_001_S1_parses", "--severity", "minor",
                                  "--capability", "CLI")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.only_row()[4], "CLI")
        self.assertEqual(out.strip(), "D1 added (minor, CLI)")

    def test_REQ_DEF_001_B5_title_only_file_gets_the_table_appended(self):
        self.log.write_text("# Defects\n")
        code, out = self.repo.run("defect", "add", "--test", "test_REQ_DUR_001_S1_parses", "--severity", "minor")
        self.assertEqual(code, 0, out)
        row = defect_row("D1", "open", "minor", "undecided", "DUR", "0007-x", "test_REQ_DUR_001_S1_parses", "", "")
        self.assertEqual(self.log.read_text(), defect_log(row))

    def test_REQ_DEF_001_B6_any_change_status_may_record_a_defect(self):
        spec = self.repo.main_file(self.cid)
        spec.write_text(sdd.set_front_matter(spec.read_text(), "status", "verified"))
        code, out = self.repo.run("defect", "add", "--test", "test_REQ_DUR_001_S1_parses", "--severity", "minor")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.only_row()[5], "0007-x")
        self.assertEqual(out.strip(), "D1 added (minor, DUR)")


# ---------------------------------------------------------------- change 0005-scoped-test-runs (EVD, sort-failures)

SORT_TASKS = """\
- Test command: `python3 -m unittest`

## Tasks
- [x] T1 REQ-DUR-001.S1 Parse "1h30m"
  - test: tests/test_dur.py::test_REQ_DUR_001_S1
  - red: AssertionError: None != 90
  - green: 1 passed
- [ ] T2 REQ-DUR-001.N1 Reject "abc"
  - test:
  - red:
  - green:
"""


class SortFailuresTests(Base):
    """REQ-EVD-005: sdd.py sort-failures sorts failing tests into regressions, expected failures and the rest."""

    def setUp(self):
        super().setUp()
        self.init()
        for n in range(1, 7):  # so the new change is numbered 0007
            (self.repo.root / f"specs/archive/{n:04d}-old").mkdir(parents=True)
        self.cid = self.new("x")
        self.repo.fill(self.cid, design_and_tasks=SORT_TASKS)

    def sort(self, *names, args=()):
        """Write failed.txt with the names, one per line, and sort it; no file may change."""
        failed = self.repo.write("failed.txt", "".join(name + "\n" for name in names))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("sort-failures", str(failed), *args)
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out.splitlines()

    def test_REQ_EVD_005_S1_regression_and_expected_failures_are_sorted(self):
        code, lines = self.sort("test_REQ_DUR_001_S1_parses", "test_REQ_DUR_001_N1_rejects")
        self.assertEqual(lines, ["regression: test_REQ_DUR_001_S1_parses (REQ-DUR-001.S1, T1 done)",
                                 "expected: test_REQ_DUR_001_N1_rejects (REQ-DUR-001.N1, T2 not done)",
                                 "sorted: 1 regression, 1 expected, 0 outside the change"])
        self.assertEqual(code, 1)

    EXPECTED_N1 = "expected: test_REQ_DUR_001_N1_rejects (REQ-DUR-001.N1, T2 not done)"

    def test_REQ_EVD_005_S2_names_outside_the_change_are_sorted_outside(self):
        code, lines = self.sort("test_REQ_DUR_001_N1_rejects", "test_legacy_total", "test_REQ_DUR_001_S10_x")
        self.assertEqual(lines, [self.EXPECTED_N1, "outside: test_legacy_total", "outside: test_REQ_DUR_001_S10_x",
                                 "sorted: 0 regression, 1 expected, 2 outside the change"])
        self.assertEqual(code, 0)

    def refused(self, *args):
        """Run sort-failures with the args: exit 1, no sorted line, no file changed; returns the output."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("sort-failures", *args)
        self.assertEqual(code, 1, out)
        self.assertNotIn("sorted:", out)
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def test_REQ_EVD_005_N1_unreadable_file_refused(self):
        missing = self.repo.root / "missing.txt"
        out = self.refused(str(missing))
        self.assertTrue(out.startswith(f"error: cannot read {missing}: "), out)
        self.assertFalse(missing.exists())

    def test_REQ_EVD_005_N2_blank_lines_and_duplicate_names_skipped(self):
        code, lines = self.sort("  test_REQ_DUR_001_N1_rejects  ", "", "test_REQ_DUR_001_N1_rejects")
        self.assertEqual(lines, [self.EXPECTED_N1, "sorted: 0 regression, 1 expected, 0 outside the change"])
        self.assertEqual(code, 0)

    def test_REQ_EVD_005_N3_no_active_change_refused(self):
        failed = self.repo.write("failed.txt", "test_REQ_DUR_001_N1_rejects\n")
        (self.repo.root / "specs/.sdd/active").write_text("\n")
        out = self.refused(str(failed))
        self.assertIn("error: no active change", out)

    def test_REQ_EVD_005_N4_unknown_change_refused(self):
        failed = self.repo.write("failed.txt", "test_REQ_DUR_001_N1_rejects\n")
        out = self.refused(str(failed), "--change", "9999-none")
        self.assertIn("error: no change '9999-none' in specs/changes/", out)

    def test_REQ_EVD_005_B1_empty_file_sorts_nothing(self):
        code, lines = self.sort()
        self.assertEqual(lines, ["sorted: 0 regression, 0 expected, 0 outside the change"])
        self.assertEqual(code, 0)

    def test_REQ_EVD_005_B2_first_id_that_decides_is_printed(self):
        code, lines = self.sort("test_REQ_DUR_001_N1_and_REQ_DUR_001_S1")
        self.assertEqual(lines, ["regression: test_REQ_DUR_001_N1_and_REQ_DUR_001_S1 (REQ-DUR-001.S1, T1 done)",
                                 "sorted: 1 regression, 0 expected, 0 outside the change"])
        self.assertEqual(code, 1)

    def test_REQ_EVD_005_B3_scenario_no_task_plans_prints_no_task(self):
        s1 = '| S1 | happy | the string "1h30m" | parse is called | it returns 90 |'
        reqs = VALID_REQS.replace(s1, s1 + '\n| S2 | happy | the string "2h" | parse is called | it returns 120 |')
        self.repo.fill(self.cid, reqs=reqs, design_and_tasks=SORT_TASKS)
        code, lines = self.sort("test_REQ_DUR_001_S2_x")
        self.assertEqual(lines, ["expected: test_REQ_DUR_001_S2_x (REQ-DUR-001.S2, no task)",
                                 "sorted: 0 regression, 1 expected, 0 outside the change"])
        self.assertEqual(code, 0)

    def test_REQ_EVD_005_B4_hyphen_form_in_any_case_is_recognized(self):
        code, lines = self.sort("Req-Dur-001.N1 rejects letters")
        self.assertEqual(lines, ["expected: Req-Dur-001.N1 rejects letters (REQ-DUR-001.N1, T2 not done)",
                                 "sorted: 0 regression, 1 expected, 0 outside the change"])
        self.assertEqual(code, 0)


# ---------------------------------------------------------------- change 0005-scoped-test-runs (DEF, decide)

def d1(status="open", decision="undecided", evidence="", close=""):
    """Row D1 of the defect fixtures: critical, DUR, 0007-x, test_REQ_DUR_001_S1_parses."""
    return defect_row("D1", status, "critical", decision, "DUR", "0007-x", "test_REQ_DUR_001_S1_parses",
                      evidence, close)


D2_OPEN = defect_row("D2", "open", "minor", "later", "DUR", "0007-x", "test_REQ_DUR_001_N1_x", "After the demo", "")


class DefectDecideTests(Base):
    """REQ-DEF-002: sdd.py defect decide records the operator's decision and words on an open defect."""

    def setUp(self):
        super().setUp()
        self.init()
        self.log = self.repo.root / "specs" / "defects.md"

    def test_REQ_DEF_002_S1_decide_writes_the_decision_and_the_evidence(self):
        self.log.write_text(defect_log(d1(), D2_OPEN))
        code, out = self.repo.run("defect", "decide", "D1", "fix-now", "--evidence", "Fix it before the release")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.log.read_text(), defect_log(d1(decision="fix-now", evidence="Fix it before the release"),
                                                          D2_OPEN))
        self.assertEqual(out.strip(), "D1: fix-now")

    def test_REQ_DEF_002_S2_decision_can_be_changed_while_open(self):
        self.log.write_text(defect_log(d1(decision="later", evidence="After the demo")))
        code, out = self.repo.run("defect", "decide", "D1", "fix-now", "--evidence", "Fix it now")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.log.read_text(), defect_log(d1(decision="fix-now", evidence="Fix it now")))
        self.assertEqual(out.strip(), "D1: fix-now")

    def refused(self, *args, code=1, log=None):
        """Run defect decide with the args on the log (the S1 one by default): it must exit with code and
        leave the log byte-for-byte unchanged (or not created) and every other file as it was."""
        if log is not None:
            self.log.write_bytes(log.encode())
        before = snapshot(self.repo.root)
        result, out = self.repo.run("defect", "decide", *args)
        self.assertEqual(result, code, out)
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def test_REQ_DEF_002_N6_decision_without_evidence_refused(self):
        log = defect_log(d1())
        for evidence in ((), ("--evidence", "   ")):
            out = self.refused("D1", "fix-now", *evidence, log=log)
            self.assertIn("error: a decision needs the operator's words: add --evidence \"<what they said>\"", out)
            self.assertEqual(self.log.read_bytes(), log.encode())

    def test_REQ_DEF_002_N1_unknown_decision_is_a_usage_error(self):
        log = defect_log(d1())
        out = self.refused("D1", "soon", "--evidence", "x", code=2, log=log)
        error = [line for line in out.splitlines() if "invalid choice" in line]
        self.assertEqual(len(error), 1, out)
        for decision in ("fix-now", "later", "wont-fix"):
            self.assertIn(decision, error[0].split("choose from", 1)[1])
        self.assertEqual(self.log.read_bytes(), log.encode())

    def test_REQ_DEF_002_N2_unknown_defect_id_refused(self):
        log = defect_log(d1())
        out = self.refused("D9", "later", "--evidence", "x", log=log)
        self.assertIn("error: no defect D9 in specs/defects.md", out)
        self.assertEqual(self.log.read_bytes(), log.encode())

    def test_REQ_DEF_002_N3_malformed_defect_id_refused(self):
        log = defect_log(d1())
        out = self.refused("d1", "later", "--evidence", "x", log=log)
        self.assertIn('error: "d1" is not a defect ID: write D<n>', out)
        self.assertEqual(self.log.read_bytes(), log.encode())

    def test_REQ_DEF_002_N4_closed_defect_cannot_be_decided(self):
        log = defect_log(d1(status="closed", decision="fix-now", evidence="Fix it", close="T4 green"))
        out = self.refused("D1", "later", "--evidence", "x", log=log)
        self.assertIn("error: D1 is closed: its decision can't change", out)
        self.assertEqual(self.log.read_bytes(), log.encode())

    def test_REQ_DEF_002_N5_missing_log_refused(self):
        out = self.refused("D1", "later", "--evidence", "x")
        self.assertIn("error: no defect is logged (specs/defects.md does not exist)", out)
        self.assertFalse(self.log.exists())

    def test_REQ_DEF_002_B2_same_decision_and_evidence_leaves_the_file_untouched(self):
        # hand-padded cells: rewriting a cell whose value is unchanged would change the bytes
        padded = "| D1 | open | critical |  fix-now  | DUR | 0007-x | test_REQ_DUR_001_S1_parses |  Fix it   |  |"
        log = defect_log(padded, D2_OPEN)
        out = self.refused("D1", "fix-now", "--evidence", "Fix it", code=0, log=log)
        self.assertEqual(self.log.read_bytes(), log.encode(), out)

    def decided_row(self, *args):
        """Decide on the S1 log with the args (exit 0) and return D1's line, after checking every other line."""
        self.log.write_text(defect_log(d1(), D2_OPEN))
        code, out = self.repo.run("defect", "decide", "D1", *args)
        self.assertEqual(code, 0, out)
        lines = self.log.read_text().splitlines()
        self.assertEqual(lines[:4] + lines[5:], defect_log(d1(), D2_OPEN).splitlines()[:4] + [D2_OPEN])
        return lines[4]

    def test_REQ_DEF_002_B3_pipe_in_the_evidence_is_escaped(self):
        line = self.decided_row("later", "--evidence", "Not now | after the demo")
        self.assertEqual(line, "| D1 | open | critical | later | DUR | 0007-x | test_REQ_DUR_001_S1_parses | "
                               "Not now \\| after the demo |  |")
        self.assertEqual(len(sdd.table_cells(line)), 9)
        self.assertEqual(sdd.table_cells(line)[7], "Not now | after the demo")

    def test_REQ_DEF_002_B4_line_breaks_in_the_evidence_become_spaces(self):
        for evidence in ("Not now\nafter the demo", "Not now\r\nafter the demo\n"):
            line = self.decided_row("later", "--evidence", evidence)
            self.assertEqual(line, "| D1 | open | critical | later | DUR | 0007-x | test_REQ_DUR_001_S1_parses | "
                                   "Not now after the demo |  |")


class DefectCloseTests(Base):
    """REQ-DEF-003: sdd.py defect close closes a decided defect and keeps its row."""

    def setUp(self):
        super().setUp()
        self.init()
        self.log = self.repo.root / "specs" / "defects.md"

    D1_FIX_NOW = d1(decision="fix-now", evidence="Fix it")

    def test_REQ_DEF_003_S1_close_writes_status_and_close_evidence(self):
        self.log.write_text(defect_log(self.D1_FIX_NOW, D2_OPEN))
        code, out = self.repo.run("defect", "close", "D1", "--evidence", "T4 green: 1 passed")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.log.read_text(), defect_log(d1(status="closed", decision="fix-now", evidence="Fix it",
                                                             close="T4 green: 1 passed"), D2_OPEN))
        self.assertEqual(out.strip(), "D1 closed")

    def test_REQ_DEF_003_S2_wont_fix_defect_can_be_closed(self):
        d2 = defect_row("D2", "open", "minor", "wont-fix", "DUR", "0007-x", "test_REQ_DUR_001_N1_x", "Keep it", "")
        self.log.write_text(defect_log(self.D1_FIX_NOW, d2))
        code, out = self.repo.run("defect", "close", "D2", "--evidence", "Accepted as is by the operator")
        self.assertEqual(code, 0, out)
        closed = defect_row("D2", "closed", "minor", "wont-fix", "DUR", "0007-x", "test_REQ_DUR_001_N1_x", "Keep it",
                            "Accepted as is by the operator")
        self.assertEqual(self.log.read_text(), defect_log(self.D1_FIX_NOW, closed))
        self.assertEqual(out.strip(), "D2 closed")

    def refused(self, *args, log):
        """Run defect close with the args on the log: exit 1, the log byte-for-byte unchanged, no file changed."""
        self.log.write_bytes(log.encode())
        before = snapshot(self.repo.root)
        code, out = self.repo.run("defect", "close", *args)
        self.assertEqual(code, 1, out)
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertEqual(self.log.read_bytes(), log.encode())
        return out

    def test_REQ_DEF_003_N6_close_without_evidence_refused(self):
        for evidence in ((), ("--evidence", "  ")):
            out = self.refused("D1", *evidence, log=defect_log(self.D1_FIX_NOW))
            self.assertIn("error: closing needs --evidence: what fixed the defect, or why it is closed", out)

    def test_REQ_DEF_003_N1_undecided_defect_cannot_be_closed(self):
        out = self.refused("D1", "--evidence", "Fixed", log=defect_log(d1()))
        self.assertIn("error: D1 has no decision: the operator decides first (sdd.py defect decide)", out)

    def test_REQ_DEF_003_N2_closed_defect_cannot_be_closed_again(self):
        closed = d1(status="closed", decision="fix-now", evidence="Fix it", close="T4 green")
        out = self.refused("D1", "--evidence", "Fixed", log=defect_log(closed))
        self.assertIn("error: D1 is already closed", out)

    def test_REQ_DEF_003_B1_later_defect_can_be_closed(self):
        self.log.write_text(defect_log(d1(decision="later", evidence="After the demo"), D2_OPEN))
        code, out = self.repo.run("defect", "close", "D1", "--evidence", "Fixed")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.log.read_text(), defect_log(d1(status="closed", decision="later",
                                                             evidence="After the demo", close="Fixed"), D2_OPEN))
        self.assertEqual(out.strip(), "D1 closed")


# ---------------------------------------------------------------- change 0005-scoped-test-runs (DEF, counts)

D3_CLOSED = defect_row("D3", "closed", "critical", "fix-now", "DUR", "0007-x", "test_REQ_DUR_001_S2_x", "Fix it",
                       "T4 green")
COUNT_LOG = defect_log(d1(), D2_OPEN, D3_CLOSED)  # D1 open critical undecided, D2 open minor later, D3 closed
COUNT_LINE = "open defects: 2 (1 critical, 1 undecided)"
COUNT_JSON = {"open": 2, "critical": 1, "undecided": 1}
ZERO_JSON = {"open": 0, "critical": 0, "undecided": 0}


class DefectCountTests(DesignedBase):
    """REQ-DEF-004: status and check count the open defects of specs/defects.md."""

    def write_log(self, text):
        return self.repo.write("specs/defects.md", text)

    def unchanged(self, *args):
        """Run the command (exit 0 expected unless checked by the caller); no file may change."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run(*args)
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out

    def test_REQ_DEF_004_S1_status_counts_the_open_defects(self):
        self.init()
        self.new()
        self.write_log(COUNT_LOG)
        code, out = self.unchanged("status")
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        self.assertIn(COUNT_LINE, lines)
        self.assertEqual(len([line for line in lines if line.startswith("open defects")]), 1, out)
        self.assertLess(lines.index(COUNT_LINE), lines.index(next(l for l in lines if l.startswith("next: "))))
        code, out = self.unchanged("status", "--json")
        self.assertEqual(code, 0, out)
        self.assertEqual(json.loads(out)["defects"], COUNT_JSON)

    def test_REQ_DEF_004_S2_check_counts_the_open_defects(self):
        self.designed()
        self.write_log(COUNT_LOG)
        code, out = self.unchanged("check")
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        self.assertEqual(lines[-2:], [COUNT_LINE, "result: OK"], out)
        code, out = self.unchanged("check", "--json")
        self.assertEqual(code, 0, out)
        self.assertEqual(json.loads(out)["defects"], COUNT_JSON)

    def test_REQ_DEF_004_N1_status_counts_without_an_active_change(self):
        self.init()
        self.write_log(COUNT_LOG)
        code, out = self.unchanged("status")
        self.assertEqual(code, 0, out)
        self.assertIn("active change: none", out.splitlines())
        self.assertIn(COUNT_LINE, out.splitlines())

    def test_REQ_DEF_004_B1_no_log_gives_zeros_and_no_line(self):
        self.init()
        self.new()
        code, out = self.unchanged("status")
        self.assertEqual(code, 0, out)
        self.assertNotIn("open defects", out)
        code, out = self.unchanged("status", "--json")
        self.assertEqual(json.loads(out)["defects"], ZERO_JSON)
        self.assertFalse((self.repo.root / "specs/defects.md").exists())

    def test_REQ_DEF_004_B2_all_closed_gives_zeros_and_no_line(self):
        self.designed()
        self.write_log(defect_log(d1(status="closed", decision="fix-now", evidence="Fix it", close="T4 green"),
                                  D3_CLOSED))
        code, out = self.unchanged("check")
        self.assertEqual(code, 0, out)
        self.assertNotIn("open defects", out)
        code, out = self.unchanged("check", "--json")
        self.assertEqual(json.loads(out)["defects"], ZERO_JSON)

    def test_REQ_DEF_004_B3_open_defects_do_not_fail_a_check(self):
        self.init("production")  # the standard draft of spec_approved, before its spec gate
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard", "--capability", "analyze=ANL")
        directory = self.repo.root / "specs/changes/0001-x"
        set_file_section(directory / "spec.md", "Requirements", ANL_REQS)
        set_file_section(directory / "spec.md", "Known gaps", "- None\n")
        set_file_section(directory / "clarifications.md", "Clarifications", ANL_ROUND)
        self.write_log(COUNT_LOG)
        code, out = self.unchanged("check", "--stage", "spec")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.splitlines()[-2:], [COUNT_LINE, "result: OK"], out)


# ---------------------------------------------------------------- change 0005-scoped-test-runs (DEF, invalid log)

BLOCKER_LOG = defect_log(d1().replace("| critical |", "| blocker |"))  # row D1 on line 5
BLOCKER_PROBLEM = 'specs/defects.md line 5: severity "blocker" is not critical, major or minor'


class DefectLogTests(DesignedBase):
    """REQ-DEF-006: a defect log that isn't valid rows is refused."""

    def write_log(self, text):
        self.log = self.repo.write("specs/defects.md", text)

    def refused(self, *args, log):
        """Run a defect command on the log (a mini change declaring DUR is active): exit 1, the log
        byte-for-byte unchanged, no file changed; returns the output."""
        self.init()
        self.new("x")
        self.write_log(log)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("defect", *args)
        self.assertEqual(code, 1, out)
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertEqual(self.log.read_bytes(), log.encode())
        return out

    def test_REQ_DEF_006_N1_invalid_severity_row_refused_by_defect_add(self):
        self.assertEqual(BLOCKER_LOG.splitlines()[4], d1().replace("| critical |", "| blocker |"))
        out = self.refused("add", "--test", "test_REQ_DUR_001_S1_x", "--severity", "minor", log=BLOCKER_LOG)
        self.assertEqual(out.strip(), f"error: {BLOCKER_PROBLEM}")

    def test_REQ_DEF_006_N7_wrong_header_refused(self):
        log = "\n".join(["# Defects", "", DEFECT_HEADER.replace(" Close evidence |", ""), "| --- " * 8 + "|",
                         d1()]) + "\n"
        out = self.refused("add", "--test", "test_REQ_DUR_001_S1_x", "--severity", "minor", log=log)
        self.assertEqual(out.strip(), "error: specs/defects.md line 3: the header must be the cells ID, Status, "
                                      "Severity, Decision, Capability, Change, Test, Evidence, Close evidence")

    def test_REQ_DEF_006_N6_row_with_eight_cells_refused(self):
        eight = d1(decision="fix-now", evidence="Fix it").rsplit("|  |", 1)[0] + "|"
        self.assertEqual(len(sdd.table_cells(eight)), 8, eight)
        out = self.refused("close", "D1", "--evidence", "Fixed", log=defect_log(eight))
        self.assertEqual(out.strip(), "error: specs/defects.md line 5: a row needs 9 cells, found 8")

    def test_REQ_DEF_006_N5_repeated_defect_id_refused(self):
        out = self.refused("decide", "D1", "later", "--evidence", "x", log=defect_log(d1(), d1()))
        self.assertEqual(out.strip(), "error: specs/defects.md line 6: D1 is repeated (first on line 5)")

    def unchanged(self, *args):
        """Run the command; no file may change."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run(*args)
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out

    def test_REQ_DEF_006_N2_invalid_log_is_an_error_at_verify(self):
        self.init()
        cid = self.new()
        self.repo.fill(cid, design_and_tasks=DONE_TASKS)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.write("tests/test_dur.py", "test_REQ_DUR_001_S1 test_REQ_DUR_001_N1")
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 0, out)  # otherwise clean
        self.write_log(BLOCKER_LOG)
        code, out = self.unchanged("check", "--stage", "verify")
        self.assertEqual(code, 1, out)
        lines = out.splitlines()
        self.assertEqual(lines[1:3], ["errors (1):", f"  - {BLOCKER_PROBLEM}"], out)
        self.assertEqual(lines[-1], "result: FAIL")

    def test_REQ_DEF_006_N3_invalid_log_is_a_warning_at_other_stages(self):
        self.designed()
        self.write_log(BLOCKER_LOG)
        code, out = self.unchanged("check", "--stage", "plan")
        self.assertEqual(code, 0, out)
        lines = out.splitlines()
        self.assertEqual(lines[1:3], ["warnings (1):", f"  - {BLOCKER_PROBLEM}"], out)
        self.assertNotIn("open defects", out)
        self.assertEqual(lines[-1], "result: OK")
        code, out = self.unchanged("check", "--stage", "plan", "--json")
        self.assertIsNone(json.loads(out)["defects"])

    def test_REQ_DEF_006_N4_status_prints_the_problem_and_exits_0(self):
        self.init()
        self.new()
        self.write_log(BLOCKER_LOG)
        code, out = self.unchanged("status")
        self.assertEqual(code, 0, out)
        self.assertIn(f"defect log: {BLOCKER_PROBLEM}", out.splitlines())
        self.assertNotIn("open defects", out)
        code, out = self.unchanged("status", "--json")
        self.assertEqual(code, 0, out)
        self.assertIsNone(json.loads(out)["defects"])

    def accepted(self, log):
        """defect add on the log (a mini change declaring DUR is active): exit 0, D3 appended after the
        lines as written."""
        self.init()
        self.new("x")
        self.write_log(log)
        code, out = self.repo.run("defect", "add", "--test", "test_REQ_DUR_001_S2_x", "--severity", "minor")
        self.assertEqual(code, 0, out)
        d3 = defect_row("D3", "open", "minor", "undecided", "DUR", "0001-x", "test_REQ_DUR_001_S2_x", "", "")
        self.assertEqual(self.log.read_text(), log + d3 + "\n")
        self.assertEqual(out.strip(), "D3 added (minor, DUR)")

    def test_REQ_DEF_006_B1_blank_line_and_comment_between_rows_accepted(self):
        # the comment spans lines and holds a row-like line, which must not count
        self.accepted(defect_log(d1(), "", "<!-- moved here by hand:", "| D9 | bogus |", "-->", D2_OPEN))

    def test_REQ_DEF_006_B2_escaped_pipe_in_a_cell_accepted(self):
        self.designed()
        piped = d1().replace("test_REQ_DUR_001_S1_parses", "test_REQ_DUR_001_S1[a\\|b]")
        self.write_log(defect_log(piped))
        code, out = self.unchanged("check")
        self.assertEqual(code, 0, out)
        self.assertNotIn("defects.md", out)
        self.assertIn("open defects: 1 (1 critical, 1 undecided)", out.splitlines())

    def test_REQ_DEF_006_B3_padded_header_and_aligned_separator_accepted(self):
        header = "| ID  | Status  | Severity | Decision  | Capability | Change | Test | Evidence | Close evidence  |"
        separator = "| :--- | ------ | :------: | ---: | --- | --- | --- | --- | --- |"
        log = "\n".join(["# Defects", "", header, separator, d1(), D2_OPEN]) + "\n"
        self.accepted(log)
        self.assertEqual(self.log.read_text().splitlines()[2:4], [header, separator])

    def test_REQ_DEF_006_N8_bad_separator_row_refused(self):
        log = "\n".join(["# Defects", "", DEFECT_HEADER, "| -- | ab |" + " -- |" * 7, d1()]) + "\n"
        self.assertEqual(log.splitlines()[3], "| -- | ab | -- | -- | -- | -- | -- | -- | -- |")
        out = self.refused("add", "--test", "test_REQ_DUR_001_S1_x", "--severity", "minor", log=log)
        self.assertEqual(out.strip(), "error: specs/defects.md line 4: the second table line must be a separator row")

    def test_REQ_DEF_006_N9_bad_row_id_refused(self):
        log = defect_log(d1().replace("| D1 |", "| E1 |"))
        out = self.refused("decide", "D1", "later", "--evidence", "x", log=log)
        self.assertEqual(out.strip(), 'error: specs/defects.md line 5: the ID "E1" is not D<n>')

    def test_REQ_DEF_006_N10_header_with_no_separator_row_refused(self):
        log = "\n".join(["# Defects", "", DEFECT_HEADER]) + "\n"
        out = self.refused("add", "--test", "test_REQ_DUR_001_S1_x", "--severity", "minor", log=log)
        self.assertEqual(out.strip(), "error: specs/defects.md line 3: the header has no separator row after it")


# ---------------------------------------------------------------- change 0006-blocking-defects (DEF)

def drow(n, severity, decision, status="open", change="0007-x"):
    """Defect row D<n> for a change, after d1's shape (REQ-DEF-007 fixtures)."""
    evidence = "After the demo" if decision in ("later", "wont-fix") else ""
    close = "Fixed" if status == "closed" else ""
    return defect_row(f"D{n}", status, severity, decision, "DUR", change, f"test_REQ_DUR_001_S1_t{n}", evidence, close)


def blocking_line(n, severity, decision):
    """The REQ-DEF-007 refusal line for one blocking defect."""
    return f"D{n} ({severity}, {decision}) is open: close it, or decide later or wont-fix, first"


class DefectGateBase(Base):
    """The changes and helpers of the REQ-DEF-007 to REQ-DEF-009 tests."""

    def setUp(self):
        super().setUp()
        self.init()
        for n in range(1, 7):  # so the new change is numbered 0007
            (self.repo.root / f"specs/archive/{n:04d}-old").mkdir(parents=True)
        self.log = self.repo.root / "specs" / "defects.md"

    def standard_verifying(self):
        """A standard change 0007-x in verifying, verify check OK, "Verdict: PASS" (REQ-DEF-007.S1)."""
        self.repo.ok("new", "x", "--title", "X", "--size", "standard", "--capability", "duration=DUR")
        self.dir = self.repo.root / "specs/changes/0007-x"
        self.front = self.dir / "proposal.md"
        set_file_section(self.dir / "spec.md", "Requirements", VALID_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        set_file_section(self.dir / "clarifications.md", "Clarifications", ROUND_DONE)
        self.repo.ok("approve", "spec", "--evidence", "ok")
        set_file_section(self.dir / "design.md", "Test strategy", "- Test command: `python3 -m unittest`\n")
        self.repo.ok("advance", "designed")
        set_file_section(self.dir / "tasks.md", "Tasks", STD_DONE_TASKS)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        set_file_section(self.dir / "verification.md", "Verification", "Verdict: PASS\n")
        self.repo.ok("check", "--stage", "verify")  # the verify check is OK

    def mini_verifying(self):
        """A mini change 0007-x in verifying, verify check OK, "Verdict: PASS" (REQ-DEF-007.S2)."""
        cid = self.new("x")
        self.assertEqual(cid, "0007-x")
        self.dir = self.repo.root / "specs/changes" / cid
        self.front = self.dir / "proposal.md"
        self.repo.fill(cid, design_and_tasks=DONE_TASKS)
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.ok("check", "--stage", "verify")  # the verify check is OK

    def status_of(self):
        return re.search(r"^status: (\S+)", self.front.read_text(), re.M).group(1)

    def results_rows(self):
        return self.front.read_text().count("| results |")

    def break_verify_check(self, standard=True):
        """Leave T1 unticked, so the verify check fails, and make the latest line "Verdict: GAPS — F1"."""
        if standard:
            set_file_section(self.dir / "tasks.md", "Tasks", STD_DONE_TASKS.replace("- [x] T1", "- [ ] T1", 1))
            set_file_section(self.dir / "verification.md", "Verification", "Verdict: GAPS — F1\n")
        else:
            tasks = self.dir / "tasks.md"
            tasks.write_text(tasks.read_text().replace("- [x] T1", "- [ ] T1", 1))
            self.repo.set_section("0007-x", "Verification", "Verdict: GAPS — F1\n")
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 1, out)  # the verify check fails

    def verified_mini(self):
        """A verified mini change 0007-x (REQ-DEF-007.S3)."""
        self.mini_verifying()
        self.repo.ok("advance", "verified")

    def assert_archive_refused(self):
        """Nothing is moved or written: the change stays verified in specs/changes (REQ-DEF-007.N3)."""
        self.assertEqual(self.status_of(), "verified")
        self.assertTrue(self.dir.is_dir())
        self.assertFalse((self.repo.root / "specs/archive/0007-x").exists())
        self.assertFalse((self.repo.root / "specs/capabilities/duration").exists())  # no capability spec


class DefectBlockTests(DefectGateBase):
    """REQ-DEF-007: a blocking defect refuses the verify gates."""

    def test_REQ_DEF_007_N1_results_approval_refuses_a_critical_fix_now_defect(self):
        self.standard_verifying()
        log = defect_log(d1(decision="fix-now"))
        self.log.write_text(log)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 1, out)
        self.assertIn(blocking_line(1, "critical", "fix-now"), out)
        self.assertEqual(self.status_of(), "verifying")
        self.assertEqual(self.results_rows(), 0)
        self.assertEqual(self.log.read_bytes(), log.encode())
        self.assertEqual(snapshot(self.repo.root), before)  # no file is changed

    def test_REQ_DEF_007_N6_results_approval_shows_only_the_defect_refusal_before_the_verify_check_and_the_verdict(self):
        self.standard_verifying()
        self.break_verify_check()
        log = defect_log(d1(decision="fix-now"))
        self.log.write_text(log)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 1, out)
        self.assertEqual(out.strip(), "error: " + blocking_line(1, "critical", "fix-now"))
        self.assertNotIn("verify check fails", out)
        self.assertNotIn("GAPS", out)
        self.assertEqual(self.status_of(), "verifying")
        self.assertEqual(self.results_rows(), 0)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_DEF_007_S1_later_and_wont_fix_defects_dont_block_results_approval(self):
        self.standard_verifying()
        log = defect_log(drow(1, "critical", "later"), drow(2, "major", "wont-fix"))
        self.log.write_text(log)
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(), "verified")
        self.assertEqual(self.results_rows(), 1)
        self.assertEqual(self.log.read_bytes(), log.encode())

    def test_REQ_DEF_007_N5_deciding_later_clears_the_block(self):
        self.standard_verifying()
        self.log.write_text(defect_log(d1(decision="fix-now")))
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 1, out)  # the N1 setup blocks
        self.repo.ok("defect", "decide", "D1", "later", "--evidence", "After the demo")
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(), "verified")

    def test_REQ_DEF_007_N2_advance_verified_refuses_a_major_undecided_defect(self):
        self.mini_verifying()
        self.log.write_text(defect_log(drow(1, "major", "undecided")))
        spec = self.front.read_bytes()
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 1, out)
        self.assertIn(blocking_line(1, "major", "undecided"), out)
        self.assertEqual(self.status_of(), "verifying")
        self.assertEqual(self.front.read_bytes(), spec)

    def test_REQ_DEF_007_N7_advance_verified_back_from_blocked_shows_only_the_defect_refusal_before_the_verify_check_and_the_verdict(self):
        self.mini_verifying()
        self.repo.ok("advance", "verified")
        self.repo.ok("advance", "blocked")
        self.assertIn("blocked_from: verified", self.front.read_text())
        self.break_verify_check(standard=False)
        self.log.write_text(defect_log(drow(1, "critical", "undecided")))
        spec = self.front.read_bytes()
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 1, out)
        self.assertEqual(out.strip(), "error: " + blocking_line(1, "critical", "undecided"))
        self.assertNotIn("verify check fails", out)
        self.assertNotIn("GAPS", out)
        self.assertEqual(self.status_of(), "blocked")
        self.assertEqual(self.front.read_bytes(), spec)

    def ultra_mini_with_blocking_defect(self):
        """A mini change 0007-x run in ultra (row "plan (ultra)"), in verifying, verify check OK, D1 open, critical, fix-now."""
        self.mini_verifying()
        sdd.append_approval(self.front, "plan (ultra)", "plan approved in ultra (operator)")
        self.assertTrue(sdd.run_in_ultra(self.front.read_text()))
        self.log.write_text(defect_log(d1(decision="fix-now")))
        return snapshot(self.repo.root)

    def test_REQ_DEF_007_N8_approve_results_on_a_mini_change_run_in_ultra_is_refused_for_a_blocking_defect(self):
        before = self.ultra_mini_with_blocking_defect()
        code, out = self.repo.run("approve", "results", "--evidence", "ok (operator)")
        self.assertEqual(code, 1, out)
        self.assertEqual(out.strip(), "error: " + blocking_line(1, "critical", "fix-now"))
        self.assertEqual(self.status_of(), "verifying")
        self.assertEqual(self.results_rows(), 0)
        self.assertEqual(snapshot(self.repo.root), before)  # spec.md and defects.md are unchanged

    def test_REQ_DEF_007_N9_advance_verified_on_a_mini_change_run_in_ultra_shows_the_ultra_error_and_no_defect_line(self):
        before = self.ultra_mini_with_blocking_defect()
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 1, out)
        self.assertEqual(out.strip(),
                         "error: this change ran in ultra: the operator approves the results (sdd.py approve results)")
        self.assertNotIn("D1", out)
        self.assertEqual(self.status_of(), "verifying")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_DEF_007_S2_and_REQ_DEF_007_B1_a_closed_defect_or_no_log_doesnt_block_advance(self):
        self.mini_verifying()
        self.log.write_text(defect_log(drow(1, "critical", "fix-now", status="closed")))  # S2
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(), "verified")
        self.setUp()  # a fresh repository for B1
        self.mini_verifying()
        self.assertFalse(self.log.exists())  # B1: no specs/defects.md
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(), "verified")
        self.assertFalse(self.log.exists())  # none is created

    def test_REQ_DEF_007_B5_advance_implementing_from_verifying_isnt_refused(self):
        self.mini_verifying()
        log = defect_log(drow(1, "major", "undecided"))
        self.log.write_text(log)
        code, out = self.repo.run("advance", "implementing")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(), "implementing")
        self.assertEqual(self.log.read_bytes(), log.encode())

    def test_REQ_DEF_007_N3_archive_refuses_a_defect_added_after_verified(self):
        self.verified_mini()
        log = defect_log(drow(1, "critical", "undecided"))
        self.log.write_text(log)
        before = snapshot(self.repo.root)
        spec = self.front.read_bytes()
        code, out = self.repo.run("archive")
        self.assertEqual(code, 1, out)
        self.assertIn(blocking_line(1, "critical", "undecided"), out)
        self.assert_archive_refused()
        self.assertEqual(self.front.read_bytes(), spec)
        self.assertEqual(self.log.read_bytes(), log.encode())
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_DEF_007_S3_archive_passes_with_later_and_wont_fix_defects(self):
        self.verified_mini()
        self.log.write_text(defect_log(drow(1, "critical", "later"), drow(2, "major", "wont-fix")))
        code, out = self.repo.run("archive")
        self.assertEqual(code, 0, out)
        self.assertTrue((self.repo.root / "specs/archive/0007-x").is_dir())
        self.assertFalse(self.dir.exists())

    def test_REQ_DEF_007_N4_archive_shows_only_the_blocking_defects_in_order_and_without_the_minor_before_the_verify_check(self):
        self.standard_verifying()
        self.repo.ok("approve", "results", "--evidence", "ok")
        self.repo.write("tests/test_dur.py", "no scenario named here")  # the verify check fails now
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 1, out)
        log = defect_log(drow(1, "critical", "fix-now"), drow(2, "minor", "undecided"), drow(3, "major", "fix-now"))
        self.log.write_text(log)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("archive")
        self.assertEqual(code, 1, out)
        self.assertEqual(out.strip(), "error: " + blocking_line(1, "critical", "fix-now") + "\n"
                         + blocking_line(3, "major", "fix-now"))
        self.assertNotIn("verify check fails", out)
        self.assertNotIn("D2", out)
        self.assertEqual(self.status_of(), "verified")
        self.assertTrue(self.dir.is_dir())
        self.assertFalse((self.repo.root / "specs/archive/0007-x").exists())
        self.assertFalse((self.repo.root / "specs/capabilities/duration").exists())
        self.assertEqual(self.log.read_bytes(), log.encode())
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_DEF_007_B2_and_REQ_DEF_007_B3_minor_and_other_change_defects_dont_block(self):
        self.standard_verifying()
        self.log.write_text(defect_log(drow(1, "minor", "undecided"), drow(2, "minor", "fix-now")))  # B2
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(), "verified")
        self.setUp()  # a fresh repository for B3
        self.standard_verifying()
        self.log.write_text(defect_log(drow(1, "critical", "fix-now", change="0008-y")))
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(), "verified")

    def test_REQ_DEF_007_B4_the_plan_gate_and_other_moves_ignore_defects(self):
        cid = self.new("x")
        self.assertEqual(cid, "0007-x")
        self.repo.fill(cid, design_and_tasks=DONE_TASKS)
        self.dir = self.repo.root / "specs/changes" / cid
        self.front = self.dir / "proposal.md"
        self.log.write_text(defect_log(drow(1, "critical", "undecided")))
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.assertEqual(self.status_of(), "planned")
        self.repo.ok("advance", "implementing")
        self.assertEqual(self.status_of(), "implementing")


class DefectLogGateTests(DefectGateBase):
    """REQ-DEF-008: an invalid defect log refuses the verify gates."""

    BAD_LOG = defect_log(drow(1, "blocker", "undecided"))  # row D1 is on line 5
    BAD_LINE = 'error: specs/defects.md line 5: severity "blocker" is not critical, major or minor'

    def test_REQ_DEF_008_N1_results_approval_refuses_an_invalid_log(self):
        self.standard_verifying()
        self.log.write_text(self.BAD_LOG)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "results", "--evidence", "ok")
        self.assertEqual(code, 1, out)
        self.assertEqual(out.strip(), self.BAD_LINE)
        self.assertEqual(self.status_of(), "verifying")
        self.assertEqual(self.results_rows(), 0)
        self.assertEqual(self.log.read_bytes(), self.BAD_LOG.encode())
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_DEF_008_N2_advance_verified_refuses_an_invalid_log(self):
        self.mini_verifying()
        self.log.write_text(self.BAD_LOG)
        spec = self.front.read_bytes()
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 1, out)
        self.assertEqual(out.strip(), self.BAD_LINE)
        self.assertEqual(self.status_of(), "verifying")
        self.assertEqual(self.front.read_bytes(), spec)

    def test_REQ_DEF_008_N3_archive_refuses_a_repeated_defect_id(self):
        self.verified_mini()
        log = defect_log(drow(1, "minor", "undecided", change="0008-y"), drow(1, "minor", "undecided", change="0008-y"))
        self.log.write_text(log)
        before = snapshot(self.repo.root)
        spec = self.front.read_bytes()
        code, out = self.repo.run("archive")
        self.assertEqual(code, 1, out)
        self.assertIn("D1 is repeated", out)
        self.assert_archive_refused()
        self.assertEqual(self.front.read_bytes(), spec)
        self.assertEqual(self.log.read_bytes(), log.encode())
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_DEF_008_B1_and_REQ_DEF_008_B2_the_plan_gate_and_advance_implementing_accept_an_invalid_log(self):
        cid = self.new("x")  # B1: a draft ready for plan approval
        self.repo.fill(cid, design_and_tasks=DONE_TASKS)
        self.dir = self.repo.root / "specs/changes" / cid
        self.front = self.dir / "proposal.md"
        self.log.write_text(self.BAD_LOG)
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(), "planned")
        self.setUp()  # a fresh repository for B2
        self.mini_verifying()
        self.log.write_text(self.BAD_LOG)
        code, out = self.repo.run("advance", "implementing")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(), "implementing")


class DefectCheckTests(DefectGateBase):
    """REQ-DEF-009: check lists the blocking defects at the verify stage."""

    N1_LOG = defect_log(drow(1, "critical", "fix-now"), drow(2, "major", "undecided"))
    N1_LINES = [blocking_line(1, "critical", "fix-now"), blocking_line(2, "major", "undecided")]

    def test_REQ_DEF_009_N1_check_lists_each_blocking_defect_as_an_error(self):
        self.mini_verifying()
        self.log.write_text(self.N1_LOG)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 1, out)
        lines = [line.strip() for line in out.splitlines()]
        found = [line for line in lines if " is open: close it" in line]
        self.assertEqual([line[2:] for line in found], self.N1_LINES)  # in the log's order
        code, out = self.repo.run("check", "--stage", "verify", "--json")
        self.assertEqual(code, 1, out)
        errors = json.loads(out)["errors"]
        for line in self.N1_LINES:
            self.assertEqual(errors.count(line), 1, errors)
        self.assertEqual([e for e in errors if " is open: " in e], self.N1_LINES)
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_DEF_009_S1_check_passes_with_only_non_blocking_defects(self):
        self.mini_verifying()
        self.log.write_text(defect_log(drow(1, "critical", "later"), drow(2, "minor", "undecided"),
                                       drow(3, "critical", "fix-now", status="closed"),
                                       drow(4, "critical", "fix-now", change="0008-y")))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 0, out)
        self.assertNotIn(" is open: ", out)
        self.assertIn("open defects: 3 (2 critical, 1 undecided)", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_DEF_009_B1_and_REQ_DEF_009_B2_check_without_a_stage_lists_them_the_plan_stage_doesnt(self):
        self.mini_verifying()
        self.log.write_text(self.N1_LOG)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")  # B1: the stage is verify
        self.assertEqual(code, 1, out)
        found = [line.strip()[2:] for line in out.splitlines() if " is open: close it" in line]
        self.assertEqual(found, self.N1_LINES)
        self.assertEqual(snapshot(self.repo.root), before)
        self.setUp()  # a fresh repository for B2: a standard change at designed
        self.repo.ok("new", "x", "--title", "X", "--size", "standard", "--capability", "duration=DUR")
        self.dir = self.repo.root / "specs/changes/0007-x"
        set_file_section(self.dir / "spec.md", "Requirements", VALID_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        set_file_section(self.dir / "clarifications.md", "Clarifications", ROUND_DONE)
        self.repo.ok("approve", "spec", "--evidence", "ok")
        set_file_section(self.dir / "design.md", "Test strategy", "- Test command: `python3 -m unittest`\n")
        self.repo.ok("advance", "designed")
        set_file_section(self.dir / "tasks.md", "Tasks", STD_DONE_TASKS)
        self.log.write_text(defect_log(drow(1, "critical", "fix-now"), drow(2, "major", "undecided")))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", "plan")
        self.assertEqual(code, 0, out)
        self.assertNotIn(" is open: ", out)
        self.assertIn("open defects: 2 (1 critical, 1 undecided)", out)
        self.assertEqual(snapshot(self.repo.root), before)


# ---------------------------------------------------------------- change 0007-passed-before (EVD)

class PassedBeforeTests(Base):
    """REQ-EVD-006: with --passed-before, a failing test on the list is a regression."""

    def setUp(self):
        super().setUp()
        self.init()
        for n in range(1, 7):  # so the new change is numbered 0007
            (self.repo.root / f"specs/archive/{n:04d}-old").mkdir(parents=True)
        self.cid = self.new("x")
        self.repo.fill(self.cid, design_and_tasks=SORT_TASKS)

    def sort_with(self, failed, passed):
        """Write failed.txt and passed.txt and sort with --passed-before; no file may change."""
        failed_file = self.repo.write("failed.txt", "".join(name + "\n" for name in failed))
        passed_file = self.repo.write("passed.txt", "".join(name + "\n" for name in passed))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("sort-failures", str(failed_file), "--passed-before", str(passed_file))
        self.assertEqual(snapshot(self.repo.root), before)
        return code, out.splitlines()

    def test_REQ_EVD_006_S1_and_REQ_EVD_006_S2_a_test_that_passed_before_and_fails_is_a_regression(self):
        # S1: an outside name on the list is a regression; the others sort as in REQ-EVD-005
        code, lines = self.sort_with(
            ["test_legacy_total", "test_other_total", "test_REQ_DUR_001_N1_rejects"], ["test_legacy_total"])
        self.assertEqual(lines, ["regression: test_legacy_total (passed before the run)",
                                 "outside: test_other_total",
                                 "expected: test_REQ_DUR_001_N1_rejects (REQ-DUR-001.N1, T2 not done)",
                                 "sorted: 1 regression, 1 expected, 1 outside the change"])
        self.assertEqual(code, 1)
        # S2: a done task's scenario on the list keeps its parentheses text, then the suffix
        code, lines = self.sort_with(["test_REQ_DUR_001_S1_parses"], ["test_REQ_DUR_001_S1_parses"])
        self.assertEqual(lines, ["regression: test_REQ_DUR_001_S1_parses (REQ-DUR-001.S1, T1 done, passed before the run)",
                                 "sorted: 1 regression, 0 expected, 0 outside the change"])
        self.assertEqual(code, 1)

    def test_REQ_EVD_006_N1_a_not_done_tasks_scenario_that_passed_before_is_a_regression(self):
        code, lines = self.sort_with(["test_REQ_DUR_001_N1_rejects"], ["test_REQ_DUR_001_N1_rejects"])
        self.assertEqual(lines, ["regression: test_REQ_DUR_001_N1_rejects (REQ-DUR-001.N1, T2 not done, passed before the run)",
                                 "sorted: 1 regression, 0 expected, 0 outside the change"])
        self.assertEqual(code, 1)

    def test_REQ_EVD_006_N2_an_unreadable_list_is_refused_and_nothing_else_is_printed(self):
        failed_file = self.repo.write("failed.txt", "test_legacy_total\n")
        missing = self.repo.root / "missing.txt"
        before = snapshot(self.repo.root)
        code, out = self.repo.run("sort-failures", str(failed_file), "--passed-before", str(missing))
        self.assertEqual(code, 1)
        self.assertTrue(out.startswith(f"error: cannot read {missing}: "), out)
        self.assertEqual(len(out.strip().splitlines()), 1, out)
        self.assertNotIn("outside:", out)
        self.assertNotIn("sorted:", out)
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertFalse(missing.exists())

    def test_REQ_EVD_006_N5_an_unreadable_failing_file_is_refused_before_the_list_is_read(self):
        failed, passed = self.repo.root / "failed.txt", self.repo.root / "passed.txt"
        before = snapshot(self.repo.root)
        code, out = self.repo.run("sort-failures", str(failed), "--passed-before", str(passed))
        self.assertEqual(code, 1)
        self.assertIn(f"cannot read {failed}", out)
        self.assertNotIn(str(passed), out)
        self.assertNotIn("sorted:", out)
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertFalse(failed.exists())
        self.assertFalse(passed.exists())

    def test_REQ_EVD_006_N3_the_list_skips_blank_lines_and_trims_names(self):
        failed_file = self.repo.write("failed.txt", "test_legacy_total\n")
        passed_file = self.repo.write("passed.txt", "  test_legacy_total  \n\n")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("sort-failures", str(failed_file), "--passed-before", str(passed_file))
        self.assertEqual(out.splitlines(), ["regression: test_legacy_total (passed before the run)",
                                            "sorted: 1 regression, 0 expected, 0 outside the change"])
        self.assertEqual(code, 1)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_EVD_006_N4_the_option_without_a_value_is_an_argparse_error(self):
        failed_file = self.repo.write("failed.txt", "test_legacy_total\n")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("sort-failures", str(failed_file), "--passed-before")
        self.assertEqual(code, 2)
        self.assertIn("argument --passed-before: expected one argument", out)
        self.assertNotIn("sorted:", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_EVD_006_B1_a_list_that_names_no_test_warns_before_the_sorted_line(self):
        failed_file = self.repo.write("failed.txt", "test_legacy_total\ntest_REQ_DUR_001_N1_rejects\n")
        passed_file = self.repo.write("passed.txt", "\n")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("sort-failures", str(failed_file), "--passed-before", str(passed_file))
        self.assertEqual(out.splitlines(), [
            "outside: test_legacy_total",
            "expected: test_REQ_DUR_001_N1_rejects (REQ-DUR-001.N1, T2 not done)",
            f"warning: {passed_file} names no test that passed before the run",
            "sorted: 0 regression, 1 expected, 1 outside the change"])
        self.assertEqual(code, 0)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_EVD_006_B2_and_REQ_EVD_006_B3_and_REQ_EVD_006_B4_only_equal_failing_names_count_and_no_task_is_kept(self):
        # B2: names on the list that don't fail are never printed
        code, lines = self.sort_with(["test_legacy_total"], ["test_REQ_DUR_001_S1_parses", "test_other_total"])
        self.assertEqual(lines, ["outside: test_legacy_total",
                                 "sorted: 0 regression, 0 expected, 1 outside the change"])
        self.assertEqual(code, 0)
        # B3: a name is on the list only when it is equal, case included
        code, lines = self.sort_with(["test_legacy_total"], ["Test_Legacy_Total", "test_legacy"])
        self.assertEqual(lines, ["outside: test_legacy_total",
                                 "sorted: 0 regression, 0 expected, 1 outside the change"])
        self.assertEqual(code, 0)
        # B4: a scenario no task plans keeps "no task"
        s1 = '| S1 | happy | the string "1h30m" | parse is called | it returns 90 |'
        reqs = VALID_REQS.replace(s1, s1 + '\n| S2 | happy | the string "2h" | parse is called | it returns 120 |')
        self.repo.fill(self.cid, reqs=reqs, design_and_tasks=SORT_TASKS)
        code, lines = self.sort_with(["test_REQ_DUR_001_S2_x"], ["test_REQ_DUR_001_S2_x"])
        self.assertEqual(lines, ["regression: test_REQ_DUR_001_S2_x (REQ-DUR-001.S2, no task, passed before the run)",
                                 "sorted: 1 regression, 0 expected, 0 outside the change"])
        self.assertEqual(code, 1)


# ---------------------------------------------------------------- test (REQ-EVD-007 to 011)

def plan_tasks(*tasks):
    """A ## Tasks body: each task is (ref or None, ticked, test line)."""
    lines = []
    for n, (ref, ticked, test) in enumerate(tasks, 1):
        lines.append(f"- [{'x' if ticked else ' '}] T{n} {ref + ' ' if ref else ''}Task {n}")
        lines += [f"  - test: {test}", "  - red:", "  - green:"]
    return "\n".join(lines) + "\n"


FAKE_RUNNER = """\
import json, pathlib, sys
PLAN = json.loads({plan!r})
with open(PLAN["counter"], "a") as counter:
    counter.write(" ".join(sys.argv[1:]) + "\\n")
for line in PLAN["lines"]:
    print(line)
if PLAN["report"] is not None:
    path = pathlib.Path(PLAN["path"])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(PLAN["report"])
sys.exit(PLAN["exit"])
"""
PY = shlex.quote(sys.executable)


def junit(*cases):
    """A JUnit report: each case is (classname or None, name, outcome, message, text)."""
    body = []
    for classname, name, outcome, message, text in cases:
        attrs = (f' classname="{classname}"' if classname is not None else "") + f' name="{name}"'
        if outcome == "passed":
            body.append(f"<testcase{attrs}/>")
        else:
            tag = {"failed": "failure", "error": "error", "skipped": "skipped"}[outcome]
            msg = f' message="{message}"' if message is not None else ""
            body.append(f"<testcase{attrs}><{tag}{msg}>{text}</{tag}></testcase>")
    return '<?xml version="1.0"?>\n<testsuites><testsuite name="t">' + "".join(body) + "</testsuite></testsuites>\n"


S1_REPORT = junit(("t", "test_a", "passed", None, ""),
                  ("t", "test_REQ_DUR_001_N1_x", "failed", "AssertionError: 1 != 2", ""),
                  ("t", "test_b", "skipped", "", ""))
EVD_DESIGN = f"- Test command: `{PY} fake.py all`\n- Test report: `out/junit.xml`\n"
EVD_TASKS = plan_tasks(("REQ-DUR-001.N1", False, "t.py::test_REQ_DUR_001_N1_x"))
RESULT = re.compile(r"^result: (\d+) passed, (\d+) failed, (\d+) errors, (\d+) skipped \((\d+) tests\) in \d+\.\ds$")


class RunnerBase(Base):
    """A standard change 0001-x at implementing with the REQ-EVD-007.S1 design, a fake runner
    and a temp git repository committed before each run."""

    def setUp(self):
        super().setUp()
        self.scratch = Path(tempfile.mkdtemp(prefix="sdd-test-runner-"))
        self.addCleanup(lambda: __import__("shutil").rmtree(self.scratch, ignore_errors=True))
        env = mock.patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": str(self.repo.root.parent)})
        env.start()
        self.addCleanup(env.stop)
        self.init()
        self.repo.ok("new", "x", "--title", "X", "--size", "standard", "--capability", "duration=DUR")
        self.cid = "0001-x"
        self.dir = self.repo.root / "specs/changes" / self.cid
        self.runs = self.repo.root / "specs/.sdd/runs"
        set_file_section(self.dir / "spec.md", "Requirements", VALID_REQS)
        self.set_status("implementing")
        self.design()
        self.tasks()
        self.fake()
        self.repo.write("t.py", "# the code under test\n")
        self.repo.write(".gitignore", "out/\n")  # the report path: git must not track it (REQ-EVD-011)

    def set_status(self, status):
        path = self.dir / "proposal.md"
        path.write_text(sdd.set_front_matter(path.read_text(), "status", status))

    def design(self, lines=EVD_DESIGN):
        set_file_section(self.dir / "design.md", "Test strategy", "- Unit tests\n" + lines)

    def tasks(self, body=EVD_TASKS):
        set_file_section(self.dir / "tasks.md", "Tasks", body)

    def fake(self, report=S1_REPORT, lines=("running 3 tests", "FAILED (failures=1)"), exit=1,
             path="out/junit.xml"):
        plan = {"counter": str(self.scratch / "runs.txt"), "lines": list(lines), "report": report,
                "path": path, "exit": exit}
        self.repo.write("fake.py", FAKE_RUNNER.format(plan=json.dumps(plan)))

    def commit(self):
        root = self.repo.root
        if not (root / ".git").exists():
            git(root, "init", "-q")
        git(root, "add", "-A")
        git(root, "commit", "-qm", "work", "--allow-empty")
        return git(root, "rev-parse", "HEAD").strip()

    def fake_runs(self):
        counter = self.scratch / "runs.txt"
        return counter.read_text().splitlines() if counter.exists() else []

    def outside_runs(self, report="out/junit.xml"):
        """Every file outside .git, specs/.sdd/runs/ and the report path, with its bytes."""
        return {rel: data for rel, data in snapshot(self.repo.root).items()
                if not rel.startswith((".git/", "specs/.sdd/runs/")) and rel != report}

    def step_run(self, *args):
        """Run `sdd.py test`; returns (code, lines)."""
        code, out = self.repo.run("test", *args)
        return code, out.splitlines()


class TestStepTests(RunnerBase):
    """REQ-EVD-007 (T1): test runs a step, writes the log and prints its report."""

    def assert_s1_report(self, lines, first):
        self.assertEqual(lines[0], first)
        self.assertRegex(lines[1], RESULT)
        self.assertEqual(RESULT.match(lines[1]).groups(), ("1", "1", "0", "1", "3"))
        self.assertEqual(lines[2:], ["failed: t.test_REQ_DUR_001_N1_x", "  AssertionError: 1 != 2",
                                     "log: specs/.sdd/runs/last-run.log"])

    def test_REQ_EVD_007_S1_full_runs_the_suite_writes_the_log_and_reports_its_failures(self):
        self.commit()
        before = self.outside_runs()
        code, lines = self.step_run("full")
        self.assert_s1_report(lines, f"test full: {PY} fake.py all")
        self.assertFalse(any(line.startswith("warning: the command exited") for line in lines))
        self.assertEqual(code, 1)
        self.assertEqual(self.fake_runs(), ["all"])
        self.assertEqual((self.runs / "last-run.log").read_text(), "running 3 tests\nFAILED (failures=1)\n")
        self.assertEqual((self.runs / ".gitignore").read_text(), "*\n")
        self.assertEqual(sorted(p.name for p in self.runs.iterdir()), [".gitignore", "last-run.log"])
        status = git(self.repo.root, "status", "--porcelain", "--untracked-files=all").splitlines()
        self.assertFalse([line for line in status if "specs/.sdd/runs" in line], status)
        self.assertEqual(self.outside_runs(), before)

    def test_REQ_EVD_007_S1_only_a_list_line_names_the_command(self):
        self.design(f"Test command: `{PY} fake.py prose`\n" + EVD_DESIGN)  # a prose mention comes first
        self.commit()
        code, lines = self.step_run("full")
        self.assert_s1_report(lines, f"test full: {PY} fake.py all")
        self.assertEqual(self.fake_runs(), ["all"])

    def test_REQ_EVD_007_S2_component_runs_the_component_command(self):
        self.design(EVD_DESIGN + f"- Test component: `{PY} fake.py -k REQ_{{prefix}}_`\n")
        self.commit()
        code, lines = self.step_run("component", "DUR")
        self.assert_s1_report(lines, f"test component DUR: {PY} fake.py -k REQ_DUR_")
        self.assertEqual(code, 1)
        self.assertEqual(self.fake_runs(), ["-k REQ_DUR_"])

    def test_REQ_EVD_007_S3_a_task_step_runs_the_task_test(self):
        self.design(EVD_DESIGN + f"- Test one: `{PY} fake.py {{name}}`\n")
        self.commit()
        tasks_before = (self.dir / "tasks.md").read_text()
        code, lines = self.step_run("T1")
        self.assert_s1_report(lines, f"test T1: {PY} fake.py test_REQ_DUR_001_N1_x")
        self.assertEqual(code, 1)
        self.assertEqual(self.fake_runs(), ["test_REQ_DUR_001_N1_x"])
        self.assertEqual((self.dir / "tasks.md").read_text(), tasks_before)

    def test_REQ_EVD_007_B3_a_report_with_no_testcase(self):
        self.fake(report=junit(), lines=("ran 0 tests",), exit=0)
        self.commit()
        code, lines = self.step_run("full")
        self.assertRegex(lines[1], RESULT)
        self.assertEqual(RESULT.match(lines[1]).groups(), ("0", "0", "0", "0", "0"))
        self.assertFalse(any(line.startswith(("failed:", "error:", "warning: the command")) for line in lines))
        self.assertEqual(code, 0)

    def test_REQ_EVD_007_B4_verifying_runs_and_keeps_the_status(self):
        self.set_status("verifying")
        self.fake(report=junit(("t", "test_a", "passed", None, "")), lines=("ok",), exit=0)
        self.commit()
        code, lines = self.step_run("full")
        self.assertRegex(lines[1], RESULT)
        self.assertEqual(RESULT.match(lines[1]).groups(), ("1", "0", "0", "0", "1"))
        self.assertEqual(lines[2:], ["log: specs/.sdd/runs/last-run.log"])
        self.assertEqual(code, 0)
        status = sdd.read_front_matter((self.dir / "proposal.md").read_text()).get("status")
        self.assertEqual(status, "verifying")


    def test_REQ_EVD_007_B5_a_gitignore_left_by_1_0_0_is_rewritten_to_star(self):
        self.repo.write("specs/.sdd/runs/.gitignore", "run-of-*\n")  # written by 1.0.0
        self.repo.write("specs/.sdd/runs/last-run.log", "earlier output\n")  # tracked by git
        self.commit()
        before = self.outside_runs()
        code, lines = self.step_run("full")
        self.assert_s1_report(lines, f"test full: {PY} fake.py all")
        self.assertEqual(code, 1)
        self.assertEqual((self.runs / ".gitignore").read_text(), "*\n")
        self.assertEqual((self.runs / "last-run.log").read_text(), "running 3 tests\nFAILED (failures=1)\n")
        self.assertEqual(self.outside_runs(), before)

class TestReportTests(RunnerBase):
    """REQ-EVD-007 (T2): the report's message lines and test names."""

    def failure_lines(self, lines):
        start = next(i for i, line in enumerate(lines) if line.startswith(("failed:", "error:")))
        return lines[start:]

    def test_REQ_EVD_007_B1_a_failure_message_is_cut_at_five_lines(self):
        text = "\n".join(f"detail {n}" for n in range(1, 8))
        self.fake(report=junit(("t", "test_REQ_DUR_001_N1_x", "failed", "AssertionError: 1 != 2", text)), exit=0)
        self.commit()
        code, lines = self.step_run("full")
        start = lines.index("failed: t.test_REQ_DUR_001_N1_x")
        self.assertEqual(lines[start + 1:start + 6], ["  AssertionError: 1 != 2", "  detail 1", "  detail 2",
                                                       "  detail 3", "  detail 4"])
        self.assertEqual(lines[start + 6], "log: specs/.sdd/runs/last-run.log")
        self.assertEqual(code, 1)

    def test_REQ_EVD_007_B2_a_test_with_no_classname_is_named_by_its_name(self):
        self.fake(report=junit((None, "test_c", "error", "ImportError: x", "")), exit=0)
        self.commit()
        code, lines = self.step_run("full")
        self.assertEqual(lines[2:4], ["error: test_c", "  ImportError: x"])
        self.assertEqual(code, 1)

    def test_REQ_EVD_007_B7_a_failure_with_no_message_and_no_text(self):
        self.fake(report=junit(("t", "test_REQ_DUR_001_N1_x", "failed", None, "")), exit=0)
        self.commit()
        code, lines = self.step_run("full")
        self.assertEqual(lines[2:4], ["failed: t.test_REQ_DUR_001_N1_x", "  (no message)"])
        self.assertEqual(code, 1)


class NoReportTests(RunnerBase):
    """REQ-EVD-007 (T3, T4): with no readable report, the exit code and the output tail."""

    NO_REPORT = "result: exit {}, no test report: each test's outcome is unknown"

    def test_REQ_EVD_007_N1_no_report_line_in_the_design(self):
        self.design(f"- Test command: `{PY} fake.py all`\n")
        out = [f"line {n}" for n in range(1, 31)]
        self.fake(report=None, lines=out, exit=3)
        self.commit()
        code, lines = self.step_run("full")
        self.assertEqual(lines, [f"test full: {PY} fake.py all", self.NO_REPORT.format(3),
                                 *[f"  {line}" for line in out[-20:]], "log: specs/.sdd/runs/last-run.log"])
        self.assertEqual(code, 1)

    def test_REQ_EVD_007_N7_an_empty_report_line_reads_as_absent(self):
        self.design(f"- Test command: `{PY} fake.py all`\n- Test report:\n")
        self.fake(report=None, lines=("done",), exit=0)
        self.commit()
        code, lines = self.step_run("full")
        self.assertEqual(lines, [f"test full: {PY} fake.py all", self.NO_REPORT.format(0), "  done",
                                 "log: specs/.sdd/runs/last-run.log"])
        self.assertEqual(code, 0)

    def test_REQ_EVD_007_N2_a_stale_report_is_deleted_and_not_read(self):
        self.repo.write("out/junit.xml", S1_REPORT)
        self.fake(report=None, lines=(), exit=0)
        self.commit()
        code, lines = self.step_run("full")
        self.assertEqual(lines, [f"test full: {PY} fake.py all", self.NO_REPORT.format(0),
                                 "log: specs/.sdd/runs/last-run.log"])
        self.assertFalse((self.repo.root / "out/junit.xml").exists())
        self.assertEqual(code, 0)

    def test_REQ_EVD_007_N3_a_malformed_report_is_no_report(self):
        self.fake(report="<testsuite", lines=("boom",), exit=1)
        self.commit()
        code, lines = self.step_run("full")
        self.assertEqual(lines, [f"test full: {PY} fake.py all", self.NO_REPORT.format(1), "  boom",
                                 "log: specs/.sdd/runs/last-run.log"])
        self.assertEqual(code, 1)
        self.fake(report="<html><body/></html>", lines=("boom",), exit=1)  # well formed, not JUnit
        self.commit()
        code, lines = self.step_run("full")
        self.assertEqual(lines[1], self.NO_REPORT.format(1))
        self.assertEqual(code, 1)


class ExitWarningTests(RunnerBase):
    """REQ-EVD-007 (T5): a non-zero exit with no failure in the report is a warning and exit 1."""

    def test_REQ_EVD_007_N6_the_command_fails_but_the_report_shows_no_failure(self):
        self.fake(report=junit(("t", "test_a", "passed", None, ""), ("t", "test_b", "passed", None, ""),
                               ("t", "test_c", "passed", None, "")), exit=2)
        self.commit()
        code, lines = self.step_run("full")
        self.assertRegex(lines[1], RESULT)
        self.assertEqual(RESULT.match(lines[1]).groups(), ("3", "0", "0", "0", "3"))
        self.assertEqual(lines[2:], ["warning: the command exited 2 but the report shows no failure",
                                     "log: specs/.sdd/runs/last-run.log"])
        self.assertEqual(code, 1)
        self.fake(report=S1_REPORT, exit=1)  # a failed test explains the exit code: no warning
        self.commit()
        code, lines = self.step_run("full")
        self.assertFalse(any(line.startswith("warning: the command exited") for line in lines))
        self.assertEqual(code, 1)  # the failed test gives exit 1


class CannotStartTests(RunnerBase):
    """REQ-EVD-007 (T6): a command that cannot start is an error that names it; no log, no .gitignore."""

    def test_REQ_EVD_007_N4_a_command_that_cannot_start(self):
        self.design("- Test command: `no-such-runner all`\n- Test report: `out/junit.xml`\n")
        self.repo.write("out/junit.xml", S1_REPORT)  # a report left by an earlier run
        self.repo.write("specs/.sdd/runs/last-run.log", "earlier output\n")  # a log from an earlier run
        self.commit()
        code, lines = self.step_run("full")
        self.assertEqual(code, 1)
        text = "\n".join(lines)
        self.assertIn("no-such-runner", text)
        self.assertIn("cannot start", text)
        self.assertFalse(any(line.startswith("result:") for line in lines))
        self.assertFalse(any(line.startswith("log:") for line in lines))
        self.assertEqual((self.runs / "last-run.log").read_text(), "earlier output\n")  # unchanged
        self.assertFalse((self.runs / ".gitignore").exists())
        self.assertFalse((self.repo.root / "out/junit.xml").exists())  # deleted before the run


class LogWriteTests(RunnerBase):
    """REQ-EVD-007 (T8): when the log cannot be written after the command ran, test prints the
    report without the log line, then an error on stderr, and exits 1."""

    def test_REQ_EVD_007_N8_the_log_cannot_be_written(self):
        self.repo.write("specs/.sdd/runs", "not a folder\n")  # a file where the runs folder goes
        self.commit()
        before = self.outside_runs()
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = sdd.main(["--root", str(self.repo.root), "test", "full"])
            except Exception as exc:  # the OSError must be caught and reported
                self.fail(f"sdd.py raised {exc!r} instead of reporting the write failure")
        lines = out.getvalue().splitlines()
        self.assertEqual(lines[0], f"test full: {PY} fake.py all")
        self.assertRegex(lines[1], RESULT)
        self.assertEqual(RESULT.match(lines[1]).groups(), ("1", "1", "0", "1", "3"))
        self.assertEqual(lines[2:], ["failed: t.test_REQ_DUR_001_N1_x", "  AssertionError: 1 != 2"])
        self.assertFalse(any(line.startswith("log:") for line in lines))
        error = err.getvalue().strip().splitlines()
        self.assertEqual(len(error), 1, error)
        self.assertTrue(error[0].startswith("error: "), error)
        self.assertIn("specs/.sdd/runs", error[0])
        self.assertIn("cannot write", error[0])
        self.assertEqual(code, 1)
        self.assertEqual(self.fake_runs(), ["all"])  # the command ran
        self.assertEqual(self.runs.read_text(), "not a folder\n")  # still the same file
        self.assertEqual(self.outside_runs(), before)

    def test_REQ_EVD_007_N8_a_clean_run_exits_1_when_the_log_cannot_be_written(self):
        self.repo.write("specs/.sdd/runs", "not a folder\n")
        self.fake(report=junit(("t", "test_a", "passed", None, "")), lines=("ok",), exit=0)
        self.commit()
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = sdd.main(["--root", str(self.repo.root), "test", "full"])
        lines = out.getvalue().splitlines()
        self.assertEqual(RESULT.match(lines[1]).groups(), ("1", "0", "0", "0", "1"))
        self.assertFalse(any(line.startswith("log:") for line in lines))
        self.assertIn("cannot write", err.getvalue())
        self.assertEqual(code, 1)  # only the write failure makes it 1: no test failed


EVD_ONE_DESIGN = EVD_DESIGN + f"- Test one: `{PY} fake.py {{name}}`\n"


class RunnerRefusalBase(RunnerBase):
    """Refusals of test before anything is run: exit 1, one error line, nothing run, no file changed."""

    def refused(self, *args):
        self.commit()
        before = snapshot(self.repo.root)
        code, lines = self.step_run(*args)
        self.assertEqual(code, 1)
        self.assertEqual(self.fake_runs(), [])
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertEqual(len(lines), 1, lines)
        self.assertTrue(lines[0].startswith("error: "), lines)
        return lines[0]


class StepRefusalTests(RunnerRefusalBase):
    """REQ-EVD-011 (T21): test refuses no specs/, no change, a bad status or step, in order."""

    def test_REQ_EVD_011_N1_no_specs_folder(self):
        bare = Repo()
        self.addCleanup(bare.close)
        code, out = bare.run("test", "full")
        self.assertEqual(code, 1)
        self.assertIn("not initialized", out)
        self.assertEqual(list(bare.root.iterdir()), [])

    def test_REQ_EVD_011_N2_no_active_change(self):
        (self.repo.root / "specs/.sdd/active").unlink()
        self.assertIn("no active change", self.refused("full"))

    def test_REQ_EVD_011_N3_a_change_that_does_not_exist(self):
        self.assertIn("9999-none", self.refused("full", "--change", "9999-none"))

    def test_REQ_EVD_011_N4_a_change_at_draft(self):
        self.set_status("draft")
        error = self.refused("full")
        for part in ("draft", "planned", "implementing", "verifying"):
            self.assertIn(part, error)

    def test_REQ_EVD_011_N5_a_step_test_does_not_take(self):
        error = self.refused("everything")
        for part in ("everything", "T<n>", "component <PREFIX>", "full"):
            self.assertIn(part, error)
        self.assertIn("component", self.refused("component"))
        self.assertIn("full extra", self.refused("full", "extra"))

    def test_REQ_EVD_011_N13_the_status_comes_before_the_step(self):
        self.set_status("draft")
        error = self.refused("everything")
        self.assertIn("draft", error)
        self.assertNotIn("everything", error)

    def test_REQ_EVD_011_N22_baseline_is_refused_by_the_step_rule(self):
        error = self.refused("baseline")
        for part in ('"baseline"', "T<n>", "component <PREFIX>", "full"):
            self.assertIn(part, error)


class StepKindRefusalTests(RunnerRefusalBase):
    """REQ-EVD-011 (T11): test refuses an unknown task or an undeclared component prefix."""

    COMPONENT = f"- Test component: `{PY} fake.py -k REQ_{{prefix}}_`\n"

    def setUp(self):
        super().setUp()
        self.design(EVD_ONE_DESIGN + self.COMPONENT)

    def test_REQ_EVD_011_N6_a_task_that_is_not_in_the_plan(self):
        self.assertIn("T9", self.refused("T9"))

    def test_REQ_EVD_011_N7_a_prefix_the_change_does_not_declare(self):
        error = self.refused("component", "CLI")
        self.assertIn("CLI", error)
        self.assertIn("DUR", error)
        self.design(EVD_DESIGN)  # the prefix comes before the design line
        self.assertIn("CLI", self.refused("component", "CLI"))


class StepDesignRefusalTests(RunnerRefusalBase):
    """REQ-EVD-011 (T12): test refuses a missing, empty or unclosed design line and a bad test line."""

    def test_REQ_EVD_011_N10_no_test_component_line(self):
        self.assertIn("Test component:", self.refused("component", "DUR"))
        self.design(EVD_DESIGN + "- Test component:\n")  # an empty line is the same
        self.assertIn("Test component:", self.refused("component", "DUR"))

    def test_REQ_EVD_011_N11_a_test_command_quote_that_is_not_closed(self):
        self.design(f"- Test command: `{PY} 'fake.py`\n- Test report: `out/junit.xml`\n")
        error = self.refused("full")
        self.assertIn("Test command:", error)
        self.assertIn("quote", error)
        self.assertIn("not closed", error)
        self.design(f"- Test report: `out/junit.xml`\n- Test command:\n")  # a missing line comes first
        self.assertIn("Test command:", self.refused("full"))

    def test_REQ_EVD_011_N12_a_task_with_no_test_line(self):
        self.design(EVD_ONE_DESIGN)
        self.tasks(plan_tasks(("REQ-DUR-001.N1", False, "")))
        self.assertIn("T1 has no test line", self.refused("T1"))

    def test_REQ_EVD_011_N17_a_placeholder_test_line(self):
        self.design(EVD_ONE_DESIGN)
        self.tasks(plan_tasks(("REQ-DUR-001.N1", False, "tbd")))
        self.assertIn("T1 has no test line", self.refused("T1"))
        self.design(f"- Test report: `out/junit.xml`\n- Test one:\n")  # the design line comes before the test line
        self.assertIn("Test one:", self.refused("T1"))

    def test_REQ_EVD_011_N16_a_test_line_with_no_double_colon(self):
        self.design(EVD_DESIGN + f"- Test one: `{PY} fake.py {{file}} {{name}}`\n")
        self.tasks(plan_tasks(("REQ-DUR-001.N1", False, "t.py")))
        error = self.refused("T1")
        self.assertIn("T1", error)
        self.assertIn('no "::"', error)


class ReportPathRefusalTests(RunnerRefusalBase):
    """REQ-EVD-011 (T24): test refuses a Test report path that is unsafe."""

    def report(self, path):
        self.design(f"- Test command: `{PY} fake.py all`\n- Test report: `{path}`\n")

    def test_REQ_EVD_011_N14_a_path_outside_the_project(self):
        outside = self.repo.root.parent / "junit.xml"
        outside.write_text("<testsuites/>\n")
        self.addCleanup(lambda: outside.exists() and outside.unlink())
        self.report("../junit.xml")
        error = self.refused("full")
        self.assertIn("Test report:", error)
        self.assertIn("outside the project", error)
        self.assertTrue(outside.exists())

    def test_REQ_EVD_011_N15_an_absolute_path(self):
        self.report("/tmp/junit.xml")
        error = self.refused("full")
        self.assertIn("Test report:", error)
        self.assertIn("absolute", error)

    def test_REQ_EVD_011_N19_a_file_git_tracks(self):
        self.report("t.py")
        error = self.refused("full")
        self.assertIn("Test report:", error)
        self.assertIn("git tracks t.py", error)
        self.assertTrue((self.repo.root / "t.py").exists())

    def test_REQ_EVD_011_N20_a_folder(self):
        (self.repo.root / "out").mkdir()
        self.report("out")
        error = self.refused("full")
        self.assertIn("Test report:", error)
        self.assertIn("folder", error)

    def test_REQ_EVD_011_N21_a_symlink_that_leads_outside_the_project(self):
        outside = self.scratch / "elsewhere"
        outside.mkdir()
        (outside / "junit.xml").write_text("<testsuites/>\n")
        os.symlink(outside, self.repo.root / "link")
        self.report("link/junit.xml")
        error = self.refused("full")
        self.assertIn("Test report:", error)
        self.assertIn("outside the project", error)
        self.assertTrue((outside / "junit.xml").exists())

    def test_REQ_EVD_011_N14_the_path_is_read_after_the_design_line_and_before_the_test_line(self):
        self.design("- Test report: `/tmp/junit.xml`\n")
        self.assertIn("Test command:", self.refused("full"))
        self.design(f"- Test report: `../junit.xml`\n- Test one: `{PY} fake.py {{name}}`\n")
        self.tasks(plan_tasks(("REQ-DUR-001.N1", False, "tbd")))
        self.assertIn("Test report:", self.refused("T1"))


class RemovedFormsTests(RunnerRefusalBase):
    """REQ-EVD-011 (T10): the parser refuses the removed options --red, --green and --rerun."""

    def test_REQ_EVD_011_N23_the_removed_options_are_refused_by_the_parser(self):
        self.commit()
        before = snapshot(self.repo.root)
        for option in ("--rerun", "--red", "--green"):
            with self.subTest(option=option):
                code, out = self.repo.run("test", "full", option)
                self.assertEqual(code, 2)
                self.assertIn("unrecognized arguments", out)
                self.assertIn(option, out)
        self.assertEqual(self.fake_runs(), [])
        self.assertEqual(snapshot(self.repo.root), before)


# ---------------------------------------------------------------- ui setup (REQ-UIK-001)

FAKE_APP = {
    "UI-RULES.md": "# Rules\n",
    "app/page.tsx": "export default function Page() { return null }\n",
    "components/ui/button.tsx": "export function Button() { return null }\n",
    "components/ui/carousel.tsx": "export function Carousel() { return null }\n",
    "components/ui/dialog.tsx": "export function Dialog() { return null }\n",
    "components/ui/table.tsx": "export function Table() { return null }\n",
    "package.json": '{"name": "app"}\n',
}
FAKE_THEME = ":root { --primary: oklch(0.5 0.2 260); --radius: 0.5rem; }\n"


def fake_standard(folder, version="1.2.0", files=None, theme=FAKE_THEME):
    """A tiny shipped UI standard: manifest.json, app/<files>, profile/theme.css."""
    files = FAKE_APP if files is None else files
    folder = Path(folder)
    for rel, content in files.items():
        path = folder / "app" / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    (folder / "profile").mkdir(parents=True, exist_ok=True)
    (folder / "profile" / "theme.css").write_text(theme)
    manifest = {"version": version, "upstream": {"repository": "x", "commit": "0"},
                "files": {rel: hashlib.sha256(c.encode()).hexdigest() for rel, c in files.items()}}
    (folder / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    return folder


THEME_PROFILE = SCRIPT.parents[1] / "ui" / "profile" / "theme.css"
THEME_EDITOR_FIXTURE = "design/theme-editor.html"
THEME_EDITOR_SAMPLE = "<!doctype html><title>Theme delivery fixture</title>\n"


class ThemeFoundationTests(Base):
    """Use a separate theme-aware standard with a manifest-tracked delivery fixture."""

    def standard(self, *, candidate=True, files=None):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        theme = THEME_PROFILE.read_text() if candidate else FAKE_THEME
        default_files = dict(FAKE_APP, **{THEME_EDITOR_FIXTURE: THEME_EDITOR_SAMPLE}) if candidate else FAKE_APP
        return fake_standard(Path(tmp.name), "1.8.2" if candidate else "1.8.1",
                             default_files if files is None else files, theme)

    @property
    def web(self):
        return self.repo.root / "web"

    @property
    def active_theme(self):
        return self.web / "design/theme.css"

    @property
    def ui_record(self):
        return self.repo.root / "specs/ui.json"

    @property
    def approvals(self):
        return self.repo.root / "specs/design-approvals.md"

    def run_with(self, standard, *args):
        with mock.patch.object(sdd, "UI_DIR", standard):
            return self.repo.run(*args)

    def test_REQ_UIK_011_S1_REQ_UIK_011_B1_setup_installs_single_typed_profile(self):
        starter = THEME_PROFILE.read_bytes()
        for existing in (False, True):
            with self.subTest(existing=existing):
                self.repo = Repo()
                self.addCleanup(self.repo.close)
                self.init()
                if existing:
                    self.web.mkdir()
                standard = self.standard()
                for failing in ("theme", "record"):
                    atomic, write_bytes = sdd.write_atomic, Path.write_bytes
                    def fail_profile(path, data):
                        if failing == "theme" and path.name == "theme.css":
                            raise PermissionError("test write refusal")
                        return write_bytes(path, data)
                    def fail_record(path, data):
                        if failing == "record" and path == self.ui_record:
                            raise PermissionError("test record commit refusal")
                        return atomic(path, data)
                    before = snapshot(self.repo.root)
                    with mock.patch.object(Path, "write_bytes", fail_profile), \
                            mock.patch.object(sdd, "write_atomic", fail_record):
                        code, out = self.run_with(standard, "ui", "setup", "web")
                    self.assertEqual(code, 1, out)
                    self.assertIn("theme.css" if failing == "theme" else "ui.json", out)
                    self.assertEqual(snapshot(self.repo.root), before)
                    self.assertEqual(self.web.exists(), existing)
                    self.assertFalse(sdd.ui_staging(sdd.Project(self.repo.root)).exists())
                code, out = self.run_with(standard, "ui", "setup", "web")
                self.assertEqual(code, 0, out)
                self.assertEqual(self.active_theme.read_bytes(), starter)
                editor = self.web / THEME_EDITOR_FIXTURE
                self.assertEqual(editor.read_text(), THEME_EDITOR_SAMPLE)
                bases = json.loads(self.ui_record.read_text())["bases"]
                self.assertEqual(bases[THEME_EDITOR_FIXTURE], hashlib.sha256(editor.read_bytes()).hexdigest())
                self.assertNotIn("design/theme.css", bases)
                for key in ("--primary", "--font-sans", "--heading-weight", "--body-alignment",
                            "--space-unit", "--border-width", "--shadow-sm", "--action-background",
                            "--action-hover-background", "--action-focus-ring", "--action-disabled-opacity"):
                    self.assertRegex(starter.decode(), rf"@sdd-type {key} ")
                invalid = self.standard()
                profile = invalid / "profile/theme.css"
                profile.write_text(re.sub(r"--primary:[^;]+;", "--primary: broken;", profile.read_text(), count=1))
                self.repo = Repo()
                self.addCleanup(self.repo.close)
                self.init()
                code, out = self.run_with(invalid, "ui", "setup", "web")
                self.assertEqual(code, 1, out)
                self.assertIn("--primary", out)
                self.assertFalse(self.web.exists())
                self.assertFalse(self.ui_record.exists())

    def test_REQ_UIK_011_N1_setup_preflights_missing_or_unreadable_profile(self):
        for unreadable in (False, True):
            with self.subTest(unreadable=unreadable):
                self.repo = Repo()
                self.addCleanup(self.repo.close)
                self.init()
                self.web.mkdir()
                candidate = self.standard()
                starter = candidate / "profile/theme.css"
                if not unreadable:
                    starter.unlink()
                before = snapshot(self.repo.root)
                read_bytes = Path.read_bytes
                def read(path):
                    if unreadable and path == starter:
                        raise PermissionError("test read refusal")
                    return read_bytes(path)
                with mock.patch.object(Path, "read_bytes", read), mock.patch.object(sdd, "copy_file") as copy:
                    code, out = self.run_with(candidate, "ui", "setup", "web")
                    self.assertEqual(code, 1, out)
                    self.assertIn("profile/theme.css", out)
                    copy.assert_not_called()
                self.assertEqual(snapshot(self.repo.root), before)
                self.assertEqual(list(self.web.iterdir()), [])
                self.assertFalse(self.ui_record.exists())
                self.assertFalse((self.repo.root / "specs/.sdd/ui-staging").exists())

    def legacy(self, light="#FF6600", dark="#A3E635", *, changes=None, overrides=False):
        self.repo = Repo()
        self.addCleanup(self.repo.close)
        self.init()
        old = self.standard(candidate=False)
        code, out = self.run_with(old, "ui", "setup", "web")
        self.assertEqual(code, 0, out)
        legacy = (
            "/* approved local values */\n"
            ":root {\n"
            f"  --primary: {light};\n"
            '  --font-sans: Georgia, serif;\n'
            "  --font-heading: var(--font-sans);\n"
            "}\n"
            f".dark {{ --primary: {dark}; }}\n"
            "@theme { --shadow-sm: 0 2px 6px rgb(0 0 0 / 40%);"
            " --shadow-glow: 0 0 3px #fff, inset 0 1px 5px red; }\n"
        )
        self.active_theme.write_text(legacy if changes is None else changes(legacy))
        with (self.web / "app/layout.tsx").open("w") as f:
            f.write("/* approved font provider */\nimport { Roboto } from 'next/font/google'\n")
        if overrides:
            (self.web / "components/ui/button.tsx").write_text('const button = "bg-[#0066FF] hover:bg-[#0066FF]"\n')
            block = self.web / "design/components/product.tsx"
            block.parent.mkdir()
            block.write_text('export const Product = <button style={{ backgroundColor: "#0066FF" }} />\n')
        self.repo.ok("approve", "design", "--evidence", "disposable historical fixture design reviewed")
        return old

    def test_REQ_UIK_012_S1_REQ_UIK_012_S2_migrate_only_missing_scoped_values(self):
        for light, dark in (("#FF6600", "#A3E635"), ("oklch(0.65 0.18 45)", "rgb(163 230 53 / 90%)")):
            with self.subTest(light=light, dark=dark):
                self.legacy(light, dark)
                candidate = self.standard()
                original = snapshot(self.repo.root)
                calls = []
                real_replace = os.replace
                def fail_record(src, dest):
                    if Path(dest) == self.ui_record:
                        calls.append(self.active_theme.read_text())
                        raise PermissionError("test record commit failure")
                    real_replace(src, dest)
                with mock.patch.object(sdd.os, "replace", fail_record):
                    code, out = self.run_with(candidate, "ui", "update")
                self.assertEqual(code, 1, out)
                self.assertIn("specs/ui.json", out)
                self.assertTrue(calls and "--action-hover-background:" in calls[0], calls)
                self.assertEqual(snapshot(self.repo.root), original)
                self.assertFalse((self.repo.root / "specs/.sdd/ui-staging").exists())
                def fail_theme(src, dest):
                    if Path(dest) == self.active_theme and Path(src).parent.parent.name == "new":
                        raise PermissionError("test theme swap failure")
                    real_replace(src, dest)
                with mock.patch.object(sdd.os, "replace", fail_theme):
                    code, out = self.run_with(candidate, "ui", "update")
                self.assertEqual(code, 1, out)
                self.assertIn("web/design/theme.css", out)
                self.assertEqual(snapshot(self.repo.root), original)
                code, out = self.run_with(candidate, "ui", "update")
                self.assertEqual(code, 0, out)
                self.assertEqual((self.web / THEME_EDITOR_FIXTURE).read_text(), THEME_EDITOR_SAMPLE)
                actual = self.active_theme.read_text()
                for preserved in ("/* approved local values */", f"--primary: {light};", f"--primary: {dark};",
                                  "--font-sans: Georgia, serif;", "--font-heading: var(--font-sans);",
                                  "--shadow-sm: 0 2px 6px rgb(0 0 0 / 40%);",
                                  "--shadow-glow: 0 0 3px #fff, inset 0 1px 5px red;"):
                    self.assertIn(preserved, actual)
                self.assertIn("@sdd-type --shadow-glow shadow", actual)
                self.assertIn("--action-hover-background:", actual)
                defaults = sdd.ui_theme.starter(THEME_PROFILE.read_text())
                migrated = sdd.ui_theme.read(actual, defaults)
                for is_dark, primary in ((False, light), (True, dark)):
                    resolved, _ = sdd.ui_theme.resolve_values(migrated.effective(is_dark), migrated.types, "test")
                    self.assertEqual(resolved["--action-background"], primary)
                    self.assertIn(primary, resolved["--action-hover-background"])
                self.assertEqual(snapshot(self.repo.root)["web/app/layout.tsx"], original["web/app/layout.tsx"])
                self.assertEqual(self.approvals.read_bytes(), original["specs/design-approvals.md"])
                self.assertIn("the theme (web/design/theme.css) changed", self.repo.ok("status"))
                self.assertNotIn("design/theme.css", json.loads(self.ui_record.read_text())["bases"])

        # A writer in another process waits while update holds its approved snapshot lock.
        self.legacy()
        candidate = self.standard()
        process_code = (
            "import sys; from pathlib import Path; "
            "sys.path.insert(0, str(Path(sys.argv[1]).parent)); "
            "import sdd; sdd.UI_DIR = Path(sys.argv[3]); "
            "print('entering', flush=True); sys.stdin.readline(); "
            "sys.exit(sdd.main(['--root', sys.argv[2], 'ui', 'update']))"
        )
        self.assertTrue(hasattr(sdd, "ui_write_lock"), "update has no shared theme write lock")
        with subprocess.Popen([sys.executable, "-c", process_code, str(SCRIPT), str(self.repo.root), str(candidate)],
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as process:
            try:
                # Take the lock before allowing the second process to start the update.
                # It first imports the CLI and reports that it is at its entry point.
                with sdd.ui_write_lock(sdd.Project(self.repo.root)):
                    self.assertEqual(process.stdout.readline().strip(), "entering")
                    process.stdin.write("\n")
                    process.stdin.flush()
                    with self.assertRaises(subprocess.TimeoutExpired):
                        process.wait(timeout=0.15)
                    self.active_theme.write_text(self.active_theme.read_text().replace("#FF6600", "#0066FF"))
                stdout, stderr = process.communicate(timeout=5)
            finally:
                if process.poll() is None:
                    process.terminate()
                    process.communicate(timeout=5)
        out = stdout + stderr
        self.assertEqual(process.returncode, 1, out)
        self.assertIn("ui update refuses", out)
        self.assertIn("the theme (web/design/theme.css) changed", out)
        self.assert_same_manifest_rollback()

    def test_REQ_UIK_012_S3_keep_approved_stock_and_block_overrides(self):
        self.legacy(overrides=True)
        candidate = self.standard()
        for rel in ("components/ui/button.tsx", "design/components/product.tsx"):
            self.assertIn("#0066FF", (self.web / rel).read_text())
        before = snapshot(self.repo.root)
        code, out = self.run_with(candidate, "ui", "update")
        self.assertEqual(code, 0, out)
        self.assertIn("kept web/components/ui/button.tsx (changed: review it)", out)
        for rel in ("web/components/ui/button.tsx", "web/design/components/product.tsx", "specs/design-approvals.md"):
            self.assertEqual(snapshot(self.repo.root)[rel], before[rel], rel)
        self.assertIn("the theme (web/design/theme.css) changed", self.repo.ok("status"))
        # Lint runs in the installed app at the blocking checkpoint. Verify this same
        # policy is shipped to the upgrade, along with preserving the approved sources.
        app = SCRIPT.parents[1] / "ui/app"
        self.assertIn("theme-values", (app / "eslint.config.mjs").read_text())
        self.assertTrue((app / "lint/theme-css.mjs").is_file())
        self.repo.ok("approve", "design", "--evidence", "disposable fixture explicit review")
        self.assertIn("approved", self.repo.ok("status"))

    def test_REQ_UIK_012_N1_unreadable_theme_refuses_before_mutation(self):
        self.legacy()
        candidate = self.standard()
        old = snapshot(self.repo.root)
        real_read = Path.read_bytes
        def fail_theme_read(path):
            if path == self.active_theme:
                raise PermissionError("injected theme read refusal")
            return real_read(path)
        with mock.patch.object(Path, "read_bytes", fail_theme_read):
            try:
                code, out = self.run_with(candidate, "ui", "update")
            except OSError as exc:
                self.fail(f"UI update did not report a CLI error: {exc}")
        self.assertEqual(code, 1, out)
        self.assertIn("web/design/theme.css", out)
        self.assertIn("injected theme read refusal", out)
        self.assertNotIn("Traceback", out)
        self.assertEqual(snapshot(self.repo.root), old)

    def test_REQ_UIK_012_N2_incompatible_theme_refuses_before_mutation(self):
        cases = {
            "import": ('@import "theme.css";\n', "@import"),
            "escaped import": (r'@\69mport "theme.css";' + "\n", "@import"),
            "unknown block": (":hover { --radius: 2rem; }\n", ":hover"),
            "resource": (":root { --font-heading: url(example); }\n", "resource URL"),
            "escaped resource": (r":root { --font-heading: u\72l(example); }" + "\n", "resource URL"),
            "duplicate light": (":root { --primary: #123; }\n", "--primary"),
            "duplicate dark": (".dark { --primary: #123; }\n", "--primary"),
            "duplicate shared": ("@theme { --shadow-sm: none; }\n", "--shadow-sm"),
            "color": ("#FG6600", "--primary"),
            "color channels": ("rgb(red green blue)", "--primary"),
            "length": (":root { --radius: red; }\n", "--radius"),
            "shadow": ("@theme { --shadow-md: 2px; }\n", "--shadow-md"),
            "alignment": (":root { --body-alignment: 2px; }\n", "--body-alignment"),
            "number": (":root { --heading-weight: Georgia; }\n", "--heading-weight"),
            "retype": ("/* @sdd-type --primary length */\n", "cannot change bundled type"),
            "missing light ref": ("#var", "--missing"),
            "missing dark ref": (".dark { --primary-foreground: var(--missing); }\n", "--missing"),
            "missing shared ref": ("@theme { --shadow-lg: var(--missing); }\n", "--missing"),
            "cycle": (":root { --ring: var(--accent); --accent: var(--ring); }\n", "cycle"),
            "dark cycle": (".dark { --ring: var(--accent); --accent: var(--ring); }\n", "cycle"),
            "shared cycle": ("@theme { --shadow-lg: var(--shadow-md); --shadow-md: var(--shadow-lg); }\n", "cycle"),
        }
        def modify(old, text):
            if text == "#var":
                return old.replace("#FF6600", "var(--missing)")
            if text in ("#FG6600", "rgb(red green blue)"):
                return old.replace("#FF6600", text)
            if "font-heading" in text:
                old = old.replace("  --font-heading: var(--font-sans);\n", "")
            return text + old
        for label, (bad, named) in cases.items():
            with self.subTest(label=label):
                self.legacy(changes=lambda old: modify(old, bad))
                candidate = self.standard()
                old = snapshot(self.repo.root)
                code, out = self.run_with(candidate, "ui", "update")
                self.assertEqual(code, 1, out)
                self.assertIn("web/design/theme.css", out)
                self.assertIn(named, out)
                self.assertEqual(snapshot(self.repo.root), old)

    def test_REQ_UIK_012_B1_complete_same_manifest_is_exact_noop(self):
        self.init()
        candidate = self.standard()
        code, out = self.run_with(candidate, "ui", "setup", "web")
        self.assertEqual(code, 0, out)
        self.active_theme.write_bytes(b"/* local formatting */\r\n" + self.active_theme.read_bytes())
        self.repo.ok("approve", "design", "--evidence", "disposable complete fixture reviewed")
        before = snapshot(self.repo.root)
        with mock.patch.object(sdd, "apply_update", side_effect=AssertionError("no update should be staged")):
            code, out = self.run_with(candidate, "ui", "update")
        self.assertEqual(code, 0, out)
        self.assertIn("already up to date", out)
        self.assertEqual(snapshot(self.repo.root), before)


    def assert_same_manifest_rollback(self):
        # The unchanged record bytes alone do not prove the migration committed.
        self.repo = Repo()
        self.addCleanup(self.repo.close)
        self.init()
        candidate = self.standard()
        code, out = self.run_with(candidate, "ui", "setup", "web")
        self.assertEqual(code, 0, out)
        self.active_theme.write_text(self.active_theme.read_text().replace("  --body-alignment: start;\n", ""))
        self.repo.ok("approve", "design", "--evidence", "disposable fixture with a deleted theme declaration")
        before = snapshot(self.repo.root)
        with mock.patch.object(sdd, "write_ui_record", side_effect=PermissionError("record write refused")):
            code, out = self.run_with(candidate, "ui", "update")
        self.assertEqual(code, 1, out)
        self.assertIn("specs/ui.json", out)
        self.assertEqual(snapshot(self.repo.root), before)
        code, out = self.run_with(candidate, "ui", "update")
        self.assertEqual(code, 0, out)
        self.assertIn("--body-alignment: start;", self.active_theme.read_text())


class ThemeEditorTests(Base):
    def test_REQ_UIK_011_S1_REQ_UIK_011_B1_REQ_UIK_012_S1_REQ_UIK_012_S2_deliver_actual_editor(self):
        manifest = json.loads((sdd.UI_DIR / "manifest.json").read_text())
        self.assertTrue(THEME_EDITOR_FIXTURE in manifest["files"], "the standalone editor is missing from the manifest")
        shipped = (sdd.UI_DIR / "app" / THEME_EDITOR_FIXTURE).read_bytes()
        self.assertIn(b"<!doctype html>", shipped.lower())
        self.assertNotRegex(shipped, rb"<(?:script|link)\b[^>]+(?:src|href)=")
        digest = hashlib.sha256(shipped).hexdigest()
        self.assertEqual(digest, manifest["files"][THEME_EDITOR_FIXTURE])
        for existing in (False, True):
            with self.subTest(existing=existing):
                repo = Repo()
                self.addCleanup(repo.close)
                repo.ok("init", "--assurance", "prototype")
                web = repo.root / "client"
                if existing:
                    web.mkdir()
                repo.ok("ui", "setup", "client")
                self.assertEqual((web / THEME_EDITOR_FIXTURE).read_bytes(), shipped)
                record = json.loads((repo.root / "specs/ui.json").read_text())
                self.assertEqual(record["bases"][THEME_EDITOR_FIXTURE], digest)
                self.assertNotIn("design/theme.css", record["bases"])
                self.assertEqual((web / "design/theme.css").read_bytes(), THEME_PROFILE.read_bytes())
        for palette in (("#FF6600", "#A3E635"), ("oklch(0.65 0.18 45)", "rgb(163 230 53 / 90%)")):
            with self.subTest(palette=palette):
                fixture = ThemeFoundationTests()
                self.addCleanup(fixture.doCleanups)
                fixture.legacy(*palette)
                fixture.repo.ok("ui", "update")
                self.assertEqual((fixture.web / THEME_EDITOR_FIXTURE).read_bytes(), shipped)
                self.assertEqual(json.loads(fixture.ui_record.read_text())["bases"][THEME_EDITOR_FIXTURE], digest)
                for value in (*palette, "Georgia", "var(--font-sans)", "--shadow-glow"):
                    self.assertIn(value, fixture.active_theme.read_text())


    def setup_editor(self, css=None, *, approval=False, repo=None):
        repo = self.repo if repo is None else repo
        repo.ok("init", "--assurance", "internal")
        constitution_sections(repo.root / "specs/constitution.md", Vision="declined", Domain="declined")
        repo.ok("ui", "setup", "client")
        path = repo.root / "client/design/theme.css"
        if css is not None:
            path.write_text(css)
        if approval:
            repo.ok("approve", "constitution", "--evidence", "verified disposable editor constitution")
            repo.ok("approve", "design", "--evidence", "verified disposable editor design")
        return path

    def starter_model(self, **scopes):
        _, starter = sdd.read_theme_starter()
        for name, changes in scopes.items():
            scope = {"light": ":root", "dark": ".dark", "shared": "@theme"}[name]
            starter.scopes[scope].update(changes)
        return starter

    def editor_api(self, repo=None):
        self.assertTrue(hasattr(sdd, "theme_editor_server"), "the CLI has no project-bound theme editor server")
        repo = self.repo if repo is None else repo
        server = sdd.theme_editor_server(sdd.Project(repo.root.resolve()))
        thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        def stop():
            server.shutdown()
            thread.join(3)
        self.addCleanup(stop)
        return server

    def request(self, server, path, body=None, *, headers=None, raw=None):
        host, port = server.server_address
        assert host == "127.0.0.1", server.server_address
        headers = {"Authorization": f"Bearer {server.secret}",
                   **({"Origin": server.origin, "Content-Type": "application/json"} if body is not None else {}),
                   **(headers or {})}
        connection = http.client.HTTPConnection(host, port, timeout=4)
        try:
            connection.request("GET" if body is None else "POST", path,
                         body=raw if raw is not None else json.dumps(body) if body is not None else None,
                         headers={k: v for k, v in headers.items() if v is not None})
            response = connection.getresponse()
            content = response.read()
            if response.getheader("Content-Type", "").startswith("application/json"):
                content = json.loads(content)
            return response.status, content, dict(response.getheaders())
        finally:
            connection.close()

    def load(self, server):
        status, content, _ = self.request(server, "/api/theme")
        self.assertEqual(status, 200, content)
        return content

    def validate(self, server, css, *, changes=None, **options):
        fields = {"kind": "import" if changes is None else "edit", "css": css}
        if changes is not None:
            fields["changes"] = changes
        return self.request(server, "/api/validate", dict(fields, **options))

    def save(self, server, view, css, kind="edit", **options):
        body = {"view": view["view"], "revision": view["revision"], "css": css, "kind": kind}
        body.update(options.pop("fields", {}))
        return self.request(server, "/api/save", body, **options)

    @contextlib.contextmanager
    def editor_process(self, repo=None):
        repo = self.repo if repo is None else repo
        with subprocess.Popen([sys.executable, str(SCRIPT), "--root", str(repo.root), "ui", "theme"],
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as process:
            try:
                line = process.stdout.readline().strip()
                if not line:
                    self.fail(f"the CLI did not print an editor URL: {process.stderr.read()}")
                url = re.search(r"http://127\.0\.0\.1:(\d+)/#([^\s]+)", line)
                self.assertIsNotNone(url, line)
                port, secret = url.groups()
                origin = f"http://127.0.0.1:{port}"
                yield types.SimpleNamespace(origin=origin, secret=secret,
                                            server_address=("127.0.0.1", int(port)))
            finally:
                process.terminate()
                process.communicate(timeout=5)

    def refused_launch(self, repo=None):
        repo = self.repo if repo is None else repo
        with mock.patch.object(sdd.ui_theme_editor, "ThemeServer") as listener:
            code, out = repo.run("ui", "theme")
        self.assertEqual(code, 1, out)
        self.assertNotIn("http://", out)
        listener.assert_not_called()
        return out

    def test_REQ_UIK_013_S1_REQ_UIK_013_B1_open_configured_theme(self):
        for radius in ("16px", None):
            with self.subTest(radius=radius):
                repo = Repo()
                self.addCleanup(repo.close)
                active = self.setup_editor(self.starter_model(light={"--radius": radius}).to_css() if radius else None,
                                           repo=repo)
                before = snapshot(repo.root)
                with self.editor_process(repo) as server:
                    status, page, headers = self.request(server, "/", headers={"Authorization": None})
                    self.assertEqual(status, 200)
                    self.assertIn(b'id="preview-frame"', page)
                    self.assertIn(b"Download", page)
                    self.assertIn(b"Upload", page)
                    self.assertIn(b"theme-controls", page)
                    self.assertEqual(headers["Cache-Control"], "no-store")
                    self.assertEqual(headers["Referrer-Policy"], "no-referrer")
                    self.assertIn("frame-ancestors 'none'", headers["Content-Security-Policy"])
                    self.assertNotIn(server.secret.encode(), page)
                    self.assertEqual(self.request(server, "/api/theme", headers={"Authorization": None})[0], 403)
                    state = self.load(server)
                    expected = sdd.parse_theme_file(active.read_bytes(), "test theme", sdd.read_theme_starter()[1])
                    self.assertEqual(state["model"], {"scopes": expected.scopes, "types": expected.types})
                    self.assertEqual(state["revision"], hashlib.sha256(active.read_bytes()).hexdigest())
                    self.assertEqual(state["model"]["scopes"][":root"]["--radius"], radius or "0.625rem")
                    self.assertEqual(snapshot(repo.root), before)
                (active.parent / "theme-editor.html").unlink()
                broken = snapshot(repo.root)
                out = self.refused_launch(repo)
                self.assertIn("client/design/theme-editor.html", out)
                self.assertNotIn("http://", out)
                self.assertEqual(snapshot(repo.root), broken)

    def test_REQ_UIK_013_N1_require_ui_setup(self):
        self.init()
        before = snapshot(self.repo.root)
        out = self.refused_launch()
        self.assertIn("no UI is set up", out)
        self.assertNotIn("http://", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_UIK_013_N2_missing_or_unreadable_theme(self):
        active = self.setup_editor()
        read = os.open
        def refuse(path, *args, **kwargs):
            if Path(path) == active:
                raise PermissionError("test read refusal")
            return read(path, *args, **kwargs)
        before = snapshot(self.repo.root)
        with mock.patch.object(os, "open", refuse):
            out = self.refused_launch()
        self.assertIn("client/design/theme.css", out)
        self.assertIn("test read refusal", out)
        self.assertNotIn("http://", out)
        self.assertEqual(snapshot(self.repo.root), before)
        active.unlink()
        missing = snapshot(self.repo.root)
        out = self.refused_launch()
        self.assertIn("client/design/theme.css", out)
        self.assertNotIn("http://", out)
        self.assertEqual(snapshot(self.repo.root), missing)

    def test_REQ_UIK_013_N3_keep_exact_theme_binding(self):
        active = self.setup_editor()
        sibling = Repo()
        self.addCleanup(sibling.close)
        outside = self.setup_editor(repo=sibling)
        server = self.editor_api()
        active.rename(active.with_suffix(".old"))
        try:
            active.write_bytes(active.with_suffix(".old").read_bytes())
            self.assertEqual(self.request(server, "/api/theme")[0], 409)
        finally:
            active.with_suffix(".old").replace(active)
        view = self.load(server)
        css = self.starter_model(light={"--primary": "#0066FF"}).to_css()
        original, other = snapshot(self.repo.root), snapshot(sibling.root)
        self.assertEqual(self.save(server, view, css, fields={"path": str(outside)})[0], 400)
        self.assertEqual(self.validate(server, css, path=str(outside))[0], 400)
        self.assertEqual(self.request(server, "/api/save?path=../client/design/theme.css", {})[0], 404)
        self.assertEqual(snapshot(self.repo.root), original)
        active.rename(active.with_suffix(".old"))
        try:
            active.symlink_to(outside)
            self.assertEqual(self.save(server, view, css)[0], 409)
            self.assertEqual(self.request(server, "/api/theme")[0], 409)
            self.assertEqual(active.with_suffix(".old").read_bytes(), original["client/design/theme.css"])
        finally:
            active.unlink()
            active.with_suffix(".old").rename(active)
        self.assertEqual(self.save(server, view, css)[0], 409, "a path-conflicted view must be reloaded")
        new_view = self.load(server)
        active.parent.rename(active.parent.with_name("design-original"))
        try:
            active.parent.mkdir()
            os.link(active.parent.with_name("design-original") / active.name, active)
            self.assertEqual(self.save(server, new_view, css)[0], 409)
            self.assertEqual(active.read_bytes(), original["client/design/theme.css"])
        finally:
            shutil.rmtree(active.parent)
            active.parent.with_name("design-original").rename(active.parent)
        self.assertEqual(snapshot(self.repo.root), original)
        current_view = self.load(server)
        record = self.repo.root / "specs/ui.json"
        data = json.loads(record.read_text())
        data["folder"] = os.path.relpath(str(outside.parents[1]), self.repo.root)
        record.write_text(json.dumps(data))
        changed = snapshot(self.repo.root)
        self.assertEqual(self.save(server, current_view, css)[0], 409)
        out = self.refused_launch()
        self.assertIn("configured UI folder", out)
        self.assertEqual(snapshot(self.repo.root), changed)
        self.assertEqual(snapshot(sibling.root), other)
        shutil.copytree(active.parent, self.repo.root / "specs/hidden/design")
        data["folder"] = "specs/hidden"
        record.write_text(json.dumps(data))
        changed = snapshot(self.repo.root)
        self.assertIn("configured UI folder", self.refused_launch())
        self.assertEqual(snapshot(self.repo.root), changed)

    def test_REQ_UIK_013_N4_reject_invalid_active_theme(self):
        active = self.setup_editor()
        original = active.read_text()
        cases = ((re.sub(r"--primary:[^;]+;", "--primary: #FG6600;", original, count=1), "--primary"),
                 (r'@\69mport "local.css";' + original, "@import"),
                 (original.replace("@sdd-type --primary color", "@sdd-type --primary number"), "--primary"),
                 (re.sub(r"--primary:[^;]+;", "", original, count=1), "--primary"))
        for css, diagnostic in cases:
            with self.subTest(diagnostic=diagnostic):
                active.write_text(css)
                before = snapshot(self.repo.root)
                out = self.refused_launch()
                self.assertIn("client/design/theme.css", out)
                self.assertIn(diagnostic, out)
                self.assertNotIn("http://", out)
                self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_UIK_014_S1_REQ_UIK_014_B1_save_edits_in_order(self):
        initial = self.starter_model(light={"--primary": "#111111"}, dark={"--primary": "#111111"})
        active = self.setup_editor(initial.to_css())
        server = self.editor_api()
        view = self.load(server)
        for scope, color in ((".dark", "#FF6600"), (":root", "#222222"),
                             (":root", "#333333"), (":root", "#444444")):
            previous = active.read_bytes()
            initial.scopes[scope]["--primary"] = color
            code, draft, _ = self.validate(server, initial.to_css(),
                                            changes=[{"scope": scope, "key": "--primary", "value": color}])
            self.assertEqual(code, 200, draft)
            self.assertEqual(draft["model"]["scopes"][scope]["--primary"], color)
            self.assertEqual(active.read_bytes(), previous)
            code, saved, _ = self.save(server, view, draft["css"])
            self.assertEqual(code, 200, saved)
            self.assertEqual(saved["outcome"], "saved")
            self.assertEqual(saved["revision"], hashlib.sha256(active.read_bytes()).hexdigest())
            view.update(saved)
            self.assertEqual(active.read_text(), draft["css"])
            if scope == ".dark":
                self.assertEqual(self.load(server)["model"]["scopes"][":root"]["--primary"], "#111111")
        reopened = self.load(server)
        self.assertNotEqual(view["view"], reopened["view"])
        self.assertEqual(reopened["model"]["scopes"][":root"]["--primary"], "#444444")
        self.assertEqual(reopened["model"]["scopes"][".dark"]["--primary"], "#FF6600")

    def test_REQ_UIK_014_N1_reject_invalid_edit(self):
        model = self.starter_model(light={"--primary": "#111111", "--font-sans": "Georgia, serif"})
        active = self.setup_editor(model.to_css())
        server = self.editor_api()
        old = self.load(server)
        model.scopes[":root"]["--primary"] = "#FG6600"
        with mock.patch.object(sdd, "write_atomic") as write:
            status, failed, _ = self.validate(server, model.to_css(),
                                               changes=[{"scope": ":root", "key": "--primary", "value": "#FG6600"}])
            self.assertEqual(status, 422, failed)
            self.assertIn("--primary", failed["message"])
            self.assertNotIn("model", failed)
            self.assertEqual(self.save(server, old, model.to_css())[0], 422)
            write.assert_not_called()
        self.assertEqual(self.load(server)["model"], old["model"])
        self.assertEqual(active.read_bytes(), old["css"].encode())

    def test_REQ_UIK_014_N2_atomic_failure_preserves_draft_and_mode(self):
        initial = self.starter_model(light={"--radius": "16px"})
        active = self.setup_editor(initial.to_css())
        before = active.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        initial.scopes[":root"]["--radius"] = "20px"
        status, draft, _ = self.validate(server, initial.to_css(),
                                          changes=[{"scope": ":root", "key": "--radius", "value": "20px"}])
        self.assertEqual(status, 200, draft)
        self.assertEqual(draft["model"]["scopes"][":root"]["--radius"], "20px")
        active.chmod(0o440)
        status, failed, _ = self.save(server, view, draft["css"])
        self.assertEqual(status, 500, failed)
        self.assertIn("not writable", failed["message"])
        self.assertEqual(active.read_bytes(), before)
        active.chmod(0o640)
        replace = os.replace
        def refuse(src, dest, **kwargs):
            if Path(dest) == active:
                raise PermissionError("injected atomic replacement refusal")
            return replace(src, dest, **kwargs)
        with mock.patch.object(os, "replace", refuse):
            status, failed, _ = self.save(server, view, draft["css"])
        self.assertEqual(status, 500, failed)
        self.assertIn("injected atomic replacement refusal", failed["message"])
        self.assertNotIn("revision", failed)
        self.assertEqual(active.read_bytes(), before)
        self.assertEqual(list(active.parent.glob(".theme.css.*")), [])
        self.assertEqual(self.save(server, view, draft["css"])[0], 200)
        self.assertEqual(active.stat().st_mode & 0o777, 0o640)
        self.assertEqual(active.read_text(), draft["css"])

    def test_REQ_UIK_014_N3_conflict_and_recovery_under_shared_lock(self):
        active = self.setup_editor(self.starter_model(light={"--radius": "16px"}).to_css(), approval=True)
        before = active.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        proposed = self.starter_model(light={"--radius": "20px"}).to_css()
        external = before + b"/* edit after opening */\n"
        chmod = os.chmod
        def edit_at_last_check(path, mode):
            chmod(path, mode)
            if Path(path).name.startswith(".theme.css."):
                active.write_bytes(external)
        with mock.patch.object(os, "chmod", edit_at_last_check):
            status, conflict, _ = self.save(server, view, proposed)
        self.assertEqual(status, 409, conflict)
        self.assertEqual(conflict["error"], "conflict")
        self.assertEqual(active.read_bytes(), external)
        self.assertEqual(list(active.parent.glob(".theme.css.*")), [])
        fresh_hash = hashlib.sha256(external).hexdigest()
        self.assertEqual(self.save(server, view, proposed, fields={"revision": fresh_hash})[0], 409)
        active.write_bytes(before)
        self.assertEqual(self.save(server, view, proposed)[0], 409)
        active.write_bytes(external)
        fresh = self.load(server)
        self.assertNotEqual(fresh["view"], view["view"])
        self.assertEqual(fresh["revision"], fresh_hash)
        with self.editor_process() as other:
            other_view = self.load(other)
            with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
                project = sdd.Project(self.repo.root)
                with sdd.ui_write_lock(project):
                    pending = pool.submit(self.save, other, other_view, proposed)
                    with self.assertRaises(concurrent.futures.TimeoutError):
                        pending.result(timeout=0.15)
                    staging = sdd.ui_staging(project)
                    rel = active.relative_to(self.repo.root).as_posix()
                    backup = staging / "backup" / rel
                    backup.parent.mkdir(parents=True)
                    backup.write_bytes(external)
                    (staging / "journal.json").write_text(json.dumps({
                        "record": "incomplete transaction", "entries": [{"path": rel, "replaced": True}]}))
                    active.write_text(self.starter_model(light={"--radius": "24px"}).to_css())
                status, saved, _ = pending.result(timeout=4)
            self.assertEqual(status, 200, saved)
            self.assertEqual(active.read_text(), proposed)
            self.assertFalse(staging.exists())
        # An independently opened session now observes the completed replacement.
        self.assertEqual(self.save(server, fresh, proposed)[0], 409)
        self.assertEqual(self.load(server)["model"]["scopes"][":root"]["--radius"], "20px")
        code, out = self.repo.run("ui", "update")
        self.assertEqual(code, 1, out)
        self.assertIn("theme", out)

        self.repo.ok("approve", "design", "--evidence", "reviewed disposable editor design")
        process_code = textwrap.dedent("""
            import sys
            from pathlib import Path
            sys.path.insert(0, str(Path(sys.argv[1]).parent))
            import sdd
            read_ui_state, load_standard = sdd.Project.ui_state, sdd.load_standard
            def pause_after_snapshot(project, **kwargs):
                state = read_ui_state(project, **kwargs)
                if kwargs.get('read_active_theme'):
                    print('snapshot ready', flush=True)
                    sys.stdin.readline()
                return state
            sdd.Project.ui_state = pause_after_snapshot
            sdd.load_standard = lambda: ('1.8.3', load_standard()[1])
            sys.exit(sdd.main(['--root', sys.argv[2], 'ui', 'update']))
        """)
        with self.editor_process() as other:
            edit_view = self.load(other)
            self.update_while_editing(other, edit_view, active, process_code)

    def update_while_editing(self, other, edit_view, active, process_code):
        with subprocess.Popen(
                [sys.executable, "-c", process_code, str(SCRIPT), str(self.repo.root)],
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True) as update:
            try:
                before = active.read_bytes()
                self.assertEqual(update.stdout.readline().strip(), "snapshot ready")
                final_css = self.starter_model(light={"--radius": "28px"}).to_css()
                with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
                    pending = pool.submit(self.save, other, edit_view, final_css)
                    try:
                        with self.assertRaises(concurrent.futures.TimeoutError):
                            pending.result(timeout=0.15)
                        self.assertEqual(active.read_bytes(), before)
                    finally:
                        out, err = update.communicate("\n", timeout=6)
                    self.assertEqual(update.returncode, 0, out + err)
                    self.assertIn("1.8.2 -> 1.8.3", out)
                    self.assertEqual(pending.result(timeout=4)[0], 200)
                self.assertEqual(active.read_text(), final_css)
                self.assertEqual(json.loads((self.repo.root / "specs/ui.json").read_text())["version"], "1.8.3")
            finally:
                if update.poll() is None:
                    update.terminate()
                    update.communicate(timeout=5)

    def test_REQ_UIK_014_N4_require_authorization_and_origin(self):
        active = self.setup_editor()
        before = active.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        css = self.starter_model(light={"--primary": "#0066FF"}).to_css()
        attacks = ({"Authorization": None}, {"Authorization": "Bearer another-session"},
                   {"Host": "localhost"}, {"Origin": None}, {"Origin": "http://example.test"})
        sink = io.StringIO()
        with contextlib.redirect_stderr(sink):
            for headers in attacks:
                with self.subTest(headers=headers):
                    changed = [{"scope": ":root", "key": "--primary", "value": "#0066FF"}]
                    for endpoint, body in (("/api/validate", {"kind": "edit", "css": css, "changes": changed}),
                                           ("/api/save", {"kind": "edit", "css": css, "view": view["view"],
                                                           "revision": view["revision"]})):
                        status, data, returned = self.request(server, endpoint, body, headers=headers)
                        self.assertEqual(status, 403, data)
                        self.assertNotIn(server.secret, str(data) + str(returned))
                        self.assertNotIn("Access-Control-Allow-Origin", returned)
            self.assertEqual(self.request(server, "/api/theme", headers={"Origin": "http://example.test"})[0], 403)
            self.assertEqual(self.request(server, "/" + server.secret)[0], 404)
            self.assertEqual(self.request(server, "/", headers={"Host": "evil.test"})[0], 403)
        self.assertNotIn(server.secret, sink.getvalue())
        bad_request = [{"scope": ":root", "key": server.secret, "value": "red"}]
        code, response, _ = self.validate(server, css, changes=bad_request)
        self.assertEqual(code, 422, response)
        self.assertNotIn(server.secret, str(response))
        self.assertEqual(active.read_bytes(), before)

    def assert_theme_drift(self, kind):
        active = self.setup_editor(approval=True)
        approval = self.repo.root / "specs/design-approvals.md"
        record = self.repo.root / "specs/ui.json"
        approved, configured = approval.read_bytes(), record.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        css = self.starter_model(light={"--primary": "#0066FF"}).to_css()
        status, saved, _ = self.save(server, view, css, kind)
        self.assertEqual(status, 200, saved)
        self.assertEqual(saved["outcome"], "saved")
        self.assertIn("--primary: #0066FF;", active.read_text())
        self.assertEqual(approval.read_bytes(), approved)
        self.assertEqual(record.read_bytes(), configured)
        expected = "the theme (client/design/theme.css) changed"
        self.assertIn(expected, self.repo.ok("status"))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        self.assertIn(expected, out)
        code, out = self.repo.run("ui", "update")
        self.assertEqual(code, 1, out)
        self.assertIn(expected, out)
        self.new()
        code, out = self.repo.run("approve", "plan", "--evidence", "disposable editor scenario")
        self.assertEqual(code, 1, out)
        self.assertIn(expected, out)
        self.repo.ok("approve", "design", "--evidence", "reviewed fixture with revised primary")
        self.assertIn("design: client", self.repo.ok("status"))
        self.assertNotIn(expected, self.repo.ok("status"))
        self.assertNotEqual(approval.read_bytes(), approved)

    def test_REQ_UIK_014_S2_edit_preserves_approval_and_reports_drift(self):
        self.assert_theme_drift("edit")

    def test_REQ_UIK_016_S1_transfer_complete_theme(self):
        model = self.starter_model(light={"--primary": "#FF6600", "--font-sans": "Georgia, serif"},
                                   dark={"--primary": "#0066FF"}, shared={"--extension-length": "25px"})
        model.types["--extension-length"] = "length"
        source = self.setup_editor(model.to_css())
        before = source.read_bytes()
        target_repo = Repo()
        self.addCleanup(target_repo.close)
        target = self.setup_editor(repo=target_repo)
        source_server, target_server = self.editor_api(), self.editor_api(target_repo)
        exported = self.load(source_server)["css"]
        view = self.load(target_server)
        code, valid, _ = self.validate(target_server, exported)
        self.assertEqual(code, 200, valid)
        self.assertEqual(self.save(target_server, view, valid["css"], "import")[0], 200)
        self.assertEqual(target.read_text(), exported)
        restored = self.load(target_server)
        self.assertEqual(restored["model"], {"scopes": model.scopes, "types": model.types})
        self.assertEqual(restored["model"]["scopes"][":root"]["--font-heading"], "var(--font-sans)")
        self.assertEqual(source.read_bytes(), before)

    def test_REQ_UIK_016_N1_refuse_incompatible_upload(self):
        active = self.setup_editor()
        before = active.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        css = view["css"]
        cases = ((re.sub(r"(\.dark \{.*?)--primary:[^;]+;", r"\1", css, flags=re.S), "--primary"),
                 (re.sub(r"--primary:[^;]+;", "--primary: #FG6600;", css, count=1), "--primary"),
                 (css.replace("--radius:", "--radius: 16px; --radius:", 1), "duplicate"),
                 (css.replace("var(--font-sans)", "var(--missing-font)", 1), "--missing-font"),
                 (css.replace("var(--font-sans)", "var(--font-heading)", 1), "cycle"),
                 ('@import "other.css";' + css, "@import"),
                 (r'@\69mport "other.css";' + css, "@import"),
                 (css.replace("@sdd-type --primary color", "@sdd-type --primary number"), "--primary"))
        with mock.patch.object(sdd, "write_atomic") as write:
            for text, diagnostic in cases:
                with self.subTest(diagnostic=diagnostic):
                    status, invalid, _ = self.validate(server, text)
                    self.assertEqual(status, 422, invalid)
                    self.assertIn(diagnostic, invalid["message"])
                    self.assertNotIn("model", invalid)
                    self.assertEqual(self.save(server, view, text, "import")[0], 422)
                    self.assertEqual(active.read_bytes(), before)
            write.assert_not_called()
        self.assertEqual(self.load(server)["model"], view["model"])

    def test_REQ_UIK_016_N2_upload_save_failure_does_not_replace_active(self):
        active = self.setup_editor()
        before = active.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        css = self.starter_model(light={"--primary": "#0066FF"}).to_css()
        code, valid, _ = self.validate(server, css)
        self.assertEqual(code, 200, valid)
        with mock.patch.object(sdd, "write_atomic", side_effect=PermissionError("test upload write refused")):
            code, failed, _ = self.save(server, view, valid["css"], "import")
        self.assertEqual(code, 500, failed)
        self.assertIn("test upload write refused", failed["message"])
        self.assertNotIn("model", failed)
        self.assertEqual(active.read_bytes(), before)
        self.assertEqual(self.load(server)["model"], view["model"])

    def test_REQ_UIK_016_N3_conflicted_import_requires_reload(self):
        active = self.setup_editor()
        server = self.editor_api()
        view = self.load(server)
        original = active.read_bytes()
        new_css = self.starter_model(light={"--primary": "#0066FF"}).to_css()
        external = self.starter_model(light={"--primary": "#FF6600"}).to_css().encode()
        active.write_bytes(external)
        code, failed, _ = self.save(server, view, new_css, "import")
        self.assertEqual(code, 409, failed)
        self.assertNotIn("model", failed)
        active.write_bytes(original)
        self.assertEqual(self.save(server, view, new_css, "import")[0], 409)
        active.write_bytes(external)
        fresh = self.load(server)
        self.assertNotEqual(fresh["view"], view["view"])
        self.assertEqual(fresh["model"]["scopes"][":root"]["--primary"], "#FF6600")
        self.assertEqual(self.save(server, view, new_css, "import", fields={"revision": fresh["revision"]})[0], 409)
        self.assertEqual(active.read_bytes(), external)
        self.assertEqual(self.save(server, fresh, new_css, "import")[0], 200)

    def test_REQ_UIK_016_N4_upload_requires_authorization_and_binding(self):
        active = self.setup_editor()
        sibling = Repo()
        self.addCleanup(sibling.close)
        other = self.setup_editor(repo=sibling)
        before, other_before = active.read_bytes(), other.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        css = self.starter_model(light={"--primary": "#0066FF"}).to_css()
        for headers in ({"Authorization": None}, {"Origin": "http://example.test"}):
            self.assertEqual(self.request(server, "/api/validate", {"kind": "import", "css": css}, headers=headers)[0], 403)
            self.assertEqual(self.save(server, view, css, "import", headers=headers)[0], 403)
        self.assertEqual(self.save(server, view, css, "import", fields={"path": str(other)})[0], 400)
        self.assertEqual(self.validate(server, css, path=str(other))[0], 400)
        foreign_server = self.editor_api(sibling)
        foreign_view = self.load(foreign_server)
        self.assertEqual(self.save(server, foreign_view, css, "import")[0], 409)
        self.assertEqual(active.read_bytes(), before)
        self.assertEqual(other.read_bytes(), other_before)

    def test_REQ_UIK_016_B1_equivalent_import_is_exact_noop(self):
        active = self.setup_editor()
        before = active.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        self.assertNotEqual(view["css"].encode(), before)
        with mock.patch.object(sdd, "write_atomic") as write:
            code, outcome, _ = self.save(server, view, "/* reformatted */\n" + view["css"], "import")
            self.assertEqual(code, 200, outcome)
            self.assertEqual(outcome["outcome"], "already matched")
            self.assertEqual(outcome["revision"], view["revision"])
            write.assert_not_called()
        self.assertEqual(active.read_bytes(), before)

    def test_REQ_UIK_016_S2_import_preserves_approval_and_reports_drift(self):
        self.assert_theme_drift("import")


    def browser(self, case, *, css=None, transfer=False):
        page = sdd.UI_DIR / "app" / THEME_EDITOR_FIXTURE
        expected = {
            "export": 'id="download-theme"', "empty": 'id="download-theme"',
            "draft": 'id="download-theme"', "import-order": 'id="upload-theme"',
            "import-failures": 'id="upload-theme"',
            "dogfood": 'id="font-dialog"',
            "preview-coverage": 'id="preview-frame"',
        }[case]
        # Browser checks are opt-in for the standard-library suite. Always check shipped wiring.
        self.assertIn(expected, page.read_text(), "the editor does not ship the required control")
        playwright = os.environ.get("SDD_EDITOR_PLAYWRIGHT")
        if not playwright:
            return
        self.assertIsNotNone(shutil.which("node"), "Node is required for the browser checks")
        active = self.setup_editor(css, approval=case == "dogfood")
        server = self.editor_api()
        urls = [f"{server.origin}/#{server.secret}"]
        if transfer:
            repo = Repo()
            self.addCleanup(repo.close)
            target = self.setup_editor(repo=repo)
            other = self.editor_api(repo)
            urls += [f"{other.origin}/#{other.secret}", str(target)]
        completed = subprocess.run(["node", str(Path(__file__).with_name("theme_editor_browser.cjs")),
                                    case, str(active), *urls], capture_output=True, text=True, timeout=60)
        self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
        if case == "dogfood":
            self.assertIn("the theme (client/design/theme.css) changed", self.repo.ok("status"))
            self.repo.ok("approve", "design", "--evidence", "dogfood fixture reviewed in browser")
            self.assertNotIn("unapproved changes", self.repo.ok("status"))

    def test_REQ_UIK_015_S1_REQ_UIK_015_B1_download_complete_custom_and_default_themes(self):
        model = self.starter_model(light={"--primary": "#FF6600", "--radius": "16px",
                                          "--font-sans": "Georgia, serif"},
                                   dark={"--primary": "#0066FF"},
                                   shared={"--action-hover-background": "#111111", "--action-disabled-opacity": "0.42"})
        self.browser("export", css=model.to_css(), transfer=True)

    def test_REQ_UIK_015_N1_download_requires_loaded_theme(self):
        self.browser("empty")

    def test_REQ_UIK_015_S2_download_pending_failed_and_conflicted_drafts(self):
        self.browser("draft", css=self.starter_model(light={"--radius": "16px"}).to_css())

    def test_REQ_UIK_016_S3_import_follows_earlier_edits(self):
        self.browser("import-order", css=self.starter_model(light={"--primary": "#111111"}).to_css(), transfer=True)

    def test_REQ_UIK_013_S1_REQ_UIK_014_S1_editor_controls_and_components(self):
        model = self.starter_model(light={"--primary": "#111111", "--radius": "16px"},
                                   dark={"--primary": "#111111"}, shared={"--studio-inset": "22px"})
        model.types["--studio-inset"] = "length"
        self.browser("dogfood", css=model.to_css(), transfer=True)

    def test_REQ_UIK_013_S1_REQ_UIK_014_S1_render_workspace_states_and_effective_tokens(self):
        custom = {
            "--studio-inset": ("length", "22px"),
            "--studio-tint": ("color", "var(--accent)"),
            "--studio-face": ("font-family", "Georgia, serif"),
            "--studio-weight": ("number", "650"),
            "--studio-align": ("alignment", "center"),
            "--studio-shadow": ("shadow", "0 2px 6px #00000080"),
        }
        model = self.starter_model(
            light={"--accent": "#DDF5CC", "--accent-foreground": "#1D3D25", "--radius": "16px", "--border": "#AABBCC"},
            dark={"--accent": "#533B76", "--accent-foreground": "#F9E5FF", "--studio-dark-only": "#FEB453"},
            shared={key: value for key, (_, value) in custom.items()},
        )
        model.types.update({key: kind for key, (kind, _) in custom.items()})
        model.types["--studio-dark-only"] = "color"
        self.browser("preview-coverage", css=model.to_css())

    def test_REQ_UIK_013_B1_REQ_UIK_014_N2_REQ_UIK_014_B1_REQ_UIK_015_S2_preserve_visible_draft_and_status(self):
        for name in ("test_REQ_UIK_015_S1_REQ_UIK_015_B1_download_complete_custom_and_default_themes",
                     "test_REQ_UIK_015_S2_download_pending_failed_and_conflicted_drafts",
                     "test_REQ_UIK_016_S3_import_follows_earlier_edits"):
            fixture = ThemeEditorTests()
            fixture.setUp()
            self.addCleanup(fixture.doCleanups)
            getattr(fixture, name)()

    def test_REQ_UIK_016_N1_REQ_UIK_016_N2_REQ_UIK_016_N3_keep_previous_theme_through_import_failures(self):
        model = self.starter_model(light={"--primary": "#0066FF"}, dark={"--primary": "#111111"})
        self.browser("import-failures", css=model.to_css())

    def test_REQ_UIK_016_B1_download_and_import_reports_same_values(self):
        self.test_REQ_UIK_015_S1_REQ_UIK_015_B1_download_complete_custom_and_default_themes()


    def test_REQ_UIK_012_N2_REQ_UIK_013_N4_REQ_UIK_014_N1_REQ_UIK_016_N1_reject_empty_relative_colors(self):
        active = self.setup_editor()
        original = active.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        for value in ("rgb(from )", "color(from )", "rgb(from / .5)", "color(from red invalid-space 1 0 0)"):
            with self.subTest(value=value):
                theme = self.starter_model(light={"--primary": value})
                css = theme.to_css()
                try:
                    sdd.ui_theme.read(css, sdd.read_theme_starter()[1])
                except ValueError as exc:
                    self.assertIsInstance(exc, sdd.ui_theme.ThemeError, f"malformed {value} escaped typed validation")
                    self.assertIn("--primary", str(exc))
                else:
                    self.fail(f"accepted malformed relative color {value}")
                legacy = ThemeFoundationTests()
                self.addCleanup(legacy.doCleanups)
                legacy.legacy()
                legacy.active_theme.write_text(legacy.active_theme.read_text().replace("#FF6600", value))
                legacy.repo.ok("approve", "design", "--evidence", "approved invalid profile fixture")
                before = snapshot(legacy.repo.root)
                code, out = legacy.run_with(legacy.standard(), "ui", "update")
                self.assertEqual(code, 1, out)
                self.assertIn("web/design/theme.css", out)
                self.assertIn("--primary", out)
                self.assertNotIn("Traceback", out)
                self.assertEqual(snapshot(legacy.repo.root), before)
                active.write_text(css)
                before = snapshot(self.repo.root)
                out = self.refused_launch()
                self.assertIn("client/design/theme.css", out)
                self.assertIn("--primary", out)
                self.assertNotIn("Traceback", out)
                self.assertEqual(snapshot(self.repo.root), before)
                active.write_bytes(original)
                changed = [{"scope": ":root", "key": "--primary", "value": value}]
                with mock.patch.object(sdd, "write_atomic") as write:
                    for changes in (changed, None):
                        status, failure, _ = self.validate(server, css, changes=changes)
                        self.assertEqual(status, 422, failure)
                        self.assertIn("--primary", failure["message"])
                        self.assertNotIn("model", failure)
                    write.assert_not_called()
                self.assertEqual(self.load(server)["model"], view["model"])
                self.assertEqual(active.read_bytes(), original)

    def test_REQ_UIK_012_S2_REQ_UIK_013_S1_REQ_UIK_014_S1_REQ_UIK_016_S1_round_trip_native_color_syntax(self):
        native = ("hsl(120 100 50)", "hsla(120 100 50 / 0.5)", "rgb(0 0 0 / calc(50%))",
                  "rgb(calc(100% - 10%) 0 0)", "color-mix(in    srgb, red, blue)",
                  "rgb(from\tred r g b)", "rgb(10%, calc(50% - 10%), 30%)")
        active = self.setup_editor()
        server = self.editor_api()
        view = self.load(server)
        defaults = sdd.read_theme_starter()[1]
        for value in native:
            with self.subTest(value=value):
                css = self.starter_model(light={"--primary": value}).to_css()
                try:
                    parsed = sdd.parse_theme_file(css.encode(), "test theme", defaults)
                except sdd.SddError as exc:
                    self.fail(f"valid CSS color was refused: {exc}")
                self.assertEqual(parsed.scopes[":root"]["--primary"], value)
                before = active.read_bytes()
                for kind in ("edit", "import"):
                    changed = [{"scope": ":root", "key": "--primary", "value": value}] if kind == "edit" else None
                    status, validated, _ = self.validate(server, css, changes=changed)
                    self.assertEqual(status, 200, validated)
                    self.assertEqual(validated["model"]["scopes"][":root"]["--primary"], value)
                    self.assertEqual(active.read_bytes(), before if kind == "edit" else css.encode())
                    status, saved, _ = self.save(server, view, validated["css"], kind)
                    self.assertEqual(status, 200, saved)
                    view.update(saved)
                    self.assertEqual(active.read_bytes(), css.encode())
                self.assertEqual(self.load(server)["model"]["scopes"][":root"]["--primary"], value)
        with self.editor_process() as reopened:
            self.assertEqual(self.load(reopened)["model"]["scopes"][":root"]["--primary"], native[-1])
        legacy = ThemeFoundationTests()
        self.addCleanup(legacy.doCleanups)
        values = dict(zip(("--primary", "--secondary", "--accent", "--muted", "--ring", "--border", "--input"), native))
        def native_profile(css):
            additions = "".join(f"  {key}: {value};\n" for key, value in values.items() if key != "--primary")
            return css.replace(":root {\n", ":root {\n" + additions, 1)
        legacy.legacy(light=native[0], changes=native_profile)
        legacy.repo.ok("ui", "update")
        migrated = sdd.parse_theme_file(legacy.active_theme.read_bytes(), "upgraded theme", defaults)
        self.assertEqual({key: migrated.scopes[":root"][key] for key in values}, values)
        for value in ("hsl(120, 100, 50)", "hsl(120, calc(100), 50%)", "rgb(calc(1px) 0 0)",
                      "rgb(0 0 0 / calc(1px))", "rgb(10%, calc(50 - 10), 30%)",
                      "color-mix(in invalid-space, red, blue)"):
            with self.subTest(value=value), self.assertRaisesRegex(sdd.SddError, "--primary"):
                css = self.starter_model(light={"--primary": value}).to_css()
                sdd.parse_theme_file(css.encode(), "test theme", defaults)


    def test_REQ_UIK_011_S1_REQ_UIK_012_N2_REQ_UIK_016_N1_refuse_malformed_theme_structure(self):
        active = self.setup_editor()
        original = active.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        legacy = ThemeFoundationTests()
        self.addCleanup(legacy.doCleanups)
        legacy.legacy()
        candidate = legacy.standard()
        original_legacy = legacy.active_theme.read_text()
        cases = (
            (lambda css: css + '\n.dark { --primary: red;', "unclosed block"),
            (lambda css: css + '\n:root { --primary: rgb(1 2 3; }', "unclosed string or CSS function"),
            (lambda css: css + '\n:root { --primary: "red; }', "unclosed string or CSS function"),
            (lambda css: css + '\n:root { --primary: red); }', "unexpected ')'"),
            (lambda css: css + '\n:root { primary red; }', "incompatible declaration"),
            (lambda css: '/* @sdd-type --primary */\n' + css, "invalid type definition"),
            (lambda css: '/* @sdd-type --custom gauge */\n' + css, "unsupported type gauge"),
            (lambda css: '/* @sdd-type --custom number */\n' * 2 + css, "duplicate or unsupported type"),
            (lambda css: css + '\n:root { --custom: red; }', "declare its theme value type"),
            (lambda css: re.sub(r"--font-heading:[^;]+;", "--font-heading: var(--body-alignment);", css, count=1),
             "is a alignment, expected font-family"),
        )
        for create, message in cases:
            with self.subTest(message=message):
                bad = create(view["css"])
                with mock.patch.object(sdd, "write_atomic") as write:
                    code, response, _ = self.validate(server, bad)
                    self.assertEqual(code, 422, response)
                    self.assertIn(message, response["message"])
                    self.assertNotIn("model", response)
                    self.assertEqual(self.save(server, view, bad, "import")[0], 422)
                    write.assert_not_called()
                self.assertEqual(self.load(server)["model"], view["model"])
                self.assertEqual(active.read_bytes(), original)
                legacy.active_theme.write_text(create(original_legacy))
                legacy.repo.ok("approve", "design", "--evidence", "approved malformed profile fixture")
                before = snapshot(legacy.repo.root)
                code, out = legacy.run_with(candidate, "ui", "update")
                self.assertEqual(code, 1, out)
                self.assertIn("web/design/theme.css", out)
                self.assertIn(message, out)
                self.assertEqual(snapshot(legacy.repo.root), before)
        starter = candidate / "profile/theme.css"
        starter.write_text('/* @sdd-type --unused length */\n' + starter.read_text())
        unconfigured = Repo()
        self.addCleanup(unconfigured.close)
        unconfigured.ok("init", "--assurance", "internal")
        before = snapshot(unconfigured.root)
        with mock.patch.object(sdd, "UI_DIR", candidate):
            code, out = unconfigured.run("ui", "setup", "client")
        self.assertEqual(code, 1, out)
        self.assertIn("profile/theme.css", out)
        self.assertIn("--unused: bundled type has no default declaration", out)
        self.assertEqual(snapshot(unconfigured.root), before)

    def test_REQ_UIK_013_N3_REQ_UIK_014_N2_reject_bad_record_and_lock_failure(self):
        active = self.setup_editor()
        record = self.repo.root / "specs/ui.json"
        original = record.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        theme = self.starter_model(light={"--primary": "#0066FF"}).to_css()
        for invalid in (b"{", b'{"folder":7,"bases":{}}'):
            with self.subTest(invalid=invalid):
                record.write_bytes(invalid)
                before = snapshot(self.repo.root)
                self.assertIn("cannot read specs/ui.json: invalid UI record", self.refused_launch())
                code, failed, _ = self.save(server, view, theme)
                self.assertEqual(code, 500, failed)
                self.assertIn("specs/ui.json", failed["message"])
                self.assertEqual(snapshot(self.repo.root), before)
        record.write_bytes(original)
        before = snapshot(self.repo.root)
        with mock.patch.object(sdd, "ui_write_lock", side_effect=PermissionError("writer lock refused")):
            self.assertIn("could not access the UI files: writer lock refused", self.refused_launch())
            code, failed, _ = self.save(server, view, theme)
            self.assertEqual(code, 500, failed)
            self.assertIn("writer lock refused", failed["message"])
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertEqual(active.read_bytes(), before["client/design/theme.css"])

    def test_REQ_UIK_013_N3_reject_identity_substitution_during_read(self):
        active = self.setup_editor()
        server = self.editor_api()
        self.load(server)
        source = self.repo.root / "sibling.css"
        source.write_text(self.starter_model(light={"--primary": "#0066FF"}).to_css())
        real_open, fdopen = os.open, os.fdopen
        before = snapshot(self.repo.root)

        def open_other(path, *args, **kwargs):
            return real_open(source if Path(path) == active else path, *args, **kwargs)

        @contextlib.contextmanager
        def watch_sibling_reads(fd, *args, **kwargs):
            with fdopen(fd, *args, **kwargs) as handle:
                observed = mock.Mock(wraps=handle)
                try:
                    yield observed
                finally:
                    if os.fstat(fd).st_ino == source.stat().st_ino:
                        sibling_read_count.append(observed.read.call_count)

        sibling_read_count = []
        with mock.patch.object(os, "open", open_other), mock.patch.object(os, "fdopen", watch_sibling_reads):
            code, failed, _ = self.request(server, "/api/theme")
            self.assertEqual(code, 409, failed)
            self.assertIn("client/design/theme.css", failed["message"])
        self.assertEqual(sibling_read_count, [0])
        self.assertEqual(snapshot(self.repo.root), before)

        for directory in (False, True):
            item = active.parent if directory else active
            displaced = item.with_suffix(".displaced")
            with self.subTest(directory=directory):
                @contextlib.contextmanager
                def replace_after_read(fd, *args, **kwargs):
                    with fdopen(fd, *args, **kwargs) as handle:
                        reading_theme = os.fstat(fd).st_ino == active.stat().st_ino
                        yield handle
                    if reading_theme:
                        item.rename(displaced)
                        if directory:
                            item.mkdir()
                            os.link(displaced / active.name, active)
                        else:
                            os.link(source, active)
                try:
                    with mock.patch.object(os, "fdopen", replace_after_read):
                        code, failed, _ = self.request(server, "/api/theme")
                        self.assertEqual(code, 409, failed)
                        self.assertIn("client/design", failed["message"])
                    self.assertEqual(active.read_bytes(), before["client/design/theme.css"] if directory
                                     else before["sibling.css"])
                finally:
                    if displaced.exists():
                        if directory:
                            shutil.rmtree(item)
                        else:
                            item.unlink()
                        displaced.rename(item)
                self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_UIK_014_N4_REQ_UIK_016_N4_refuse_malformed_request_framing_and_fields(self):
        active = self.setup_editor()
        before = active.read_bytes()
        server = self.editor_api()
        view = self.load(server)
        theme = self.starter_model(light={"--primary": "#0066FF"}).to_css()
        host, port = server.server_address
        frames = (
            ([("Content-Type", "application/json")], b"{}"),
            ([("Content-Type", "application/json"), ("Content-Length", "2"), ("Content-Length", "2")], b"{}"),
            ([("Content-Type", "application/json"), ("Transfer-Encoding", "chunked"), ("Content-Length", "2")], b"{}"),
            ([("Content-Type", "text/plain"), ("Content-Length", "2")], b"{}"),
            ([("Content-Type", "application/json"), ("Content-Length", "0")], b""),
            ([("Content-Type", "application/json"), ("Content-Length", "3")], b"{?}"),
            ([("Content-Type", "application/json"), ("Content-Length", "1")], b"\xff"),
        )
        with mock.patch.object(sdd, "write_atomic") as write:
            for path in ("/api/validate", "/api/save"):
                for headers, body in frames:
                    with self.subTest(path=path, headers=headers):
                        conn = http.client.HTTPConnection(host, port, timeout=4)
                        try:
                            conn.putrequest("POST", path)
                            conn.putheader("Authorization", f"Bearer {server.secret}")
                            conn.putheader("Origin", server.origin)
                            for key, value in headers:
                                conn.putheader(key, value)
                            conn.endheaders(body)
                            response = conn.getresponse()
                            self.assertEqual(response.status, 400)
                            self.assertIn(b"Expected a JSON theme submission", response.read())
                        finally:
                            conn.close()
            for bad in ([], 1, [{"scope": [], "key": "--primary", "value": "red"}],
                        [{"scope": ":root", "key": "--primary", "value": 14}]):
                self.assertEqual(self.validate(server, theme, changes=bad)[0], 400)
            for bad in ({"kind": []}, {"css": {}}, {"view": []}, {"revision": 0}):
                self.assertEqual(self.save(server, view, theme, "import", fields=bad)[0], 400)
            write.assert_not_called()
        self.assertEqual(self.load(server)["model"], view["model"])
        self.assertEqual(active.read_bytes(), before)


    def test_REQ_UIK_012_S2_REQ_UIK_012_S3_REQ_UIK_016_S1_installed_upgrade_and_theme_transfer(self):
        """Use the production assets after a 1.8.1 fixture update, with preinstalled Node dependencies."""
        playwright = os.environ.get("SDD_EDITOR_PLAYWRIGHT")
        dependencies = os.environ.get("SDD_EDITOR_APP_NODE_MODULES")
        if not playwright or not dependencies:
            self.skipTest("set SDD_EDITOR_PLAYWRIGHT and SDD_EDITOR_APP_NODE_MODULES for installed-app checks")
        dependencies = Path(dependencies).resolve(strict=True)
        stock = sdd.UI_DIR / "app"
        layout = "app/layout.tsx"
        button = "components/ui/button.tsx"
        block = "components/blocks/admin/shared/metric-card/index.tsx"
        files = {path: (stock / path).read_text() for path in (layout, button, block)}
        older = fake_standard(self.repo.root / "historical-standard", "1.8.1", files, FAKE_THEME)
        self.init()
        with mock.patch.object(sdd, "UI_DIR", older):
            self.repo.ok("ui", "setup", "web")
        web = self.repo.root / "web"
        active = web / "design/theme.css"
        legacy = (
            "/* @sdd-type --studio-inset length */\n"
            ":root { --primary: #FF6600; --font-sans: Georgia, serif; --font-heading: var(--font-sans); --radius: 16px; }\n"
            ".dark { --primary: rgb(0 102 255 / 90%); }\n"
            "@theme { --shadow-sm: 0 2px 6px rgb(0 0 0 / 40%); --weight-medium: 640; --studio-inset: 22px; }\n"
        )
        active.write_text(legacy)
        provider = files[layout].replace('import "./globals.css"', 'import localFont from "next/font/local"\nimport "./globals.css"')
        provider = provider.replace("export const metadata", 'const fixtureFont = localFont({ src: "./fixture.ttf" })\n\nexport const metadata')
        provider = provider.replace("suppressHydrationWarning>", "data-font-provider={fixtureFont.style.fontFamily} suppressHydrationWarning>")
        (web / layout).write_text(provider)
        font_source = dependencies / "next/dist/compiled/@vercel/og/Geist-Regular.ttf"
        shutil.copyfile(font_source, web / "app/fixture.ttf")
        (web / button).write_text(files[button].replace("bg-action-background", "bg-[#0066FF]", 1))
        (web / block).write_text(files[block].replace('className="text-2xl"', 'className="text-2xl bg-[#0066FF]"', 1))
        approved = self.repo.root / "specs/design-approvals.md"
        self.repo.ok("approve", "design", "--evidence", "reviewed historical installed-app fixture")
        protected = {path: (web / path).read_bytes() for path in (layout, button, block, "app/fixture.ttf")}
        approval_bytes = approved.read_bytes()
        self.repo.ok("ui", "update")
        self.assertIn("the theme (web/design/theme.css) changed", self.repo.ok("status"))
        self.assertEqual(approved.read_bytes(), approval_bytes)
        for path, data in protected.items():
            self.assertEqual((web / path).read_bytes(), data, path)
        # Webpack can consume dependencies from the already installed app without modifying them.
        try:
            (web / "node_modules").symlink_to(dependencies, target_is_directory=True)
        except OSError:
            shutil.copytree(dependencies, web / "node_modules", symlinks=True)
        def lint():
            return subprocess.run(["npm", "run", "lint"], cwd=web, capture_output=True, text=True, timeout=90)
        refused = lint()
        self.assertEqual(refused.returncode, 1, refused.stdout + refused.stderr)
        for path in (button, block):
            diagnostic = re.search(re.escape(path) + r"[^\n]*\n[^\n]*#0066FF[^\n]*", refused.stdout)
            self.assertIsNotNone(diagnostic, refused.stdout + refused.stderr)
        for path in (button, block):
            (web / path).write_text(files[path])
        accepted = lint()
        self.assertEqual(accepted.returncode, 0, accepted.stdout + accepted.stderr)
        self.assertEqual(approved.read_bytes(), approval_bytes)
        self.assertEqual((web / layout).read_bytes(), protected[layout])
        self.repo.ok("approve", "design", "--evidence", "reviewed fixture after migrating local overrides")
        self.assertNotIn("unapproved changes", self.repo.ok("status"))
        source_repo = Repo()
        self.addCleanup(source_repo.close)
        source_theme = self.starter_model(light={"--primary": "#0066FF", "--font-sans": "Georgia, serif",
                                                 "--radius": "20px"}, dark={"--primary": "#FF6600"},
                                          shared={"--weight-medium": "680", "--studio-inset": "28px"})
        source_theme.types["--studio-inset"] = "length"
        source = self.setup_editor(source_theme.to_css(), repo=source_repo)
        source_server, upgraded = self.editor_api(source_repo), self.editor_api()
        with socket.socket() as reservation:
            reservation.bind(("127.0.0.1", 0))
            port = reservation.getsockname()[1]
        node_environment = dict(os.environ, NEXT_TELEMETRY_DISABLED="1")
        with tempfile.TemporaryFile(mode="w+") as log, subprocess.Popen(
                ["node", str(dependencies / "next/dist/bin/next"), "dev", "--webpack", "--hostname", "127.0.0.1", "--port", str(port)],
                cwd=web, stdout=log, stderr=subprocess.STDOUT, env=node_environment) as process:
            try:
                for _ in range(120):
                    try:
                        with socket.create_connection(("127.0.0.1", port), timeout=0.25):
                            break
                    except OSError:
                        if process.poll() is not None:
                            break
                        time.sleep(0.25)
                output = subprocess.run(["node", str(Path(__file__).with_name("theme_editor_browser.cjs")),
                    "installed", str(source), f"{source_server.origin}/#{source_server.secret}",
                    f"{upgraded.origin}/#{upgraded.secret}", str(active), f"http://127.0.0.1:{port}"],
                    capture_output=True, text=True, timeout=120)
                log.seek(0)
                self.assertEqual(output.returncode, 0, output.stdout + output.stderr + log.read())
            finally:
                process.terminate()
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)


class UiBase(Base):
    """An initialized project with the fake standard installed as sdd.UI_DIR."""

    def setUp(self):
        super().setUp()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.ui = fake_standard(Path(tmp.name) / "ui")
        patcher = mock.patch.object(sdd, "UI_DIR", self.ui)
        patcher.start()
        self.addCleanup(patcher.stop)

    def record(self):
        return json.loads((self.repo.root / "specs" / "ui.json").read_text())

    def refused(self, *args, error):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("ui", "setup", *args)
        self.assertEqual(code, 1, out)
        self.assertIn("error: ", out)
        self.assertIn(error, out)
        self.assertNotIn("Traceback", out)
        self.assertEqual(snapshot(self.repo.root), before)
        return out


class UiSetupTests(UiBase):
    """REQ-UIK-001: ui setup writes the shipped app, the design profile and the UI record."""

    def assert_set_up(self, out, folder="web"):
        web = self.repo.root / folder
        for rel, content in FAKE_APP.items():
            self.assertEqual((web / rel).read_text(), content, rel)
            self.assertIn(f"{folder}/{rel}", out)
        self.assertEqual((web / "design" / "theme.css").read_text(), FAKE_THEME)
        self.assertIn(f"{folder}/design/theme.css", out)
        record = self.record()
        self.assertEqual(record["folder"], folder)
        self.assertEqual(record["version"], "1.2.0")
        self.assertEqual(record["bases"], json.loads((self.ui / "manifest.json").read_text())["files"])
        self.assertEqual(record["kept"], {})
        self.assertEqual(record["review"], {})
        self.assertNotIn("approved", record)
        text = (self.repo.root / "specs" / "ui.json").read_text()
        self.assertEqual(text, json.dumps(record, indent=2, sort_keys=True) + "\n")
        self.assertIn("specs/ui.json", out)
        self.assertIn(f"install: cd {folder} && npm install", out)
        self.assertFalse((self.repo.root / "specs" / ".sdd" / "ui-staging").exists())

    def test_REQ_UIK_001_S1_B1_sets_up_every_shipped_file(self):
        """REQ-UIK-001.S1 and REQ-UIK-001.B1."""
        self.init()
        code, out = self.repo.run("ui", "setup", "web")  # S1: no folder yet
        self.assertEqual(code, 0, out)
        self.assert_set_up(out)
        (self.repo.root / "specs" / "ui.json").unlink()
        (self.repo.root / "site").mkdir()  # B1: an empty folder
        code, out = self.repo.run("ui", "setup", "site")
        self.assertEqual(code, 0, out)
        self.assert_set_up(out, "site")

    def test_REQ_UIK_001_S1_the_real_standard_matches_its_manifest(self):
        real = Path(sdd.__file__).resolve().parent.parent / "ui"
        with mock.patch.object(sdd, "UI_DIR", real):
            version, files = sdd.load_standard()
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        on_disk = {p.relative_to(real / "app").as_posix() for p in (real / "app").rglob("*") if p.is_file()}
        self.assertEqual(set(files), on_disk)
        self.assertTrue((real / "profile" / "theme.css").is_file())


class AdminCatalogReleaseTests(unittest.TestCase):
    """Use a disposable copy so the independently approved input survives mutations."""

    def setUp(self):
        repo = Path(__file__).resolve().parents[1]
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.ui = self.root / "skill/sdd/ui"
        shutil.copytree(repo / "skill/sdd/ui", self.ui)
        (self.root / "tools").mkdir()
        for name in ("admin_catalog.py", "admin_catalog_baseline.json", "ui_release.py"):
            shutil.copyfile(repo / "tools" / name, self.root / "tools" / name)
        change = "0045-bundled-ui-blocks"
        origin = next(path for part in ("changes", "archive") for path in
                      [repo / "specs" / part / change] if path.is_dir())
        shutil.copytree(origin, self.root / "specs/changes" / change)
        self.app = self.ui / "app"
        self.key = "ecommerce/product-list/thumbnail-table"
        self.folder = self.app / "components/compositions/admin" / self.key

    def cli(self, *args):
        return subprocess.run([sys.executable, "tools/admin_catalog.py", *args],
                              cwd=self.root, capture_output=True, text=True)

    def rejected(self, message):
        result = self.cli("--check", "--scope", "products")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)

    def test_REQ_UIK_009_S1_release_detects_coordinated_option_omission(self):
        shutil.rmtree(self.folder)
        shutil.rmtree(self.app / "app/gallery/admin" / self.key)
        regenerated = self.cli()
        self.assertEqual(regenerated.returncode, 0, regenerated.stderr)
        path = self.ui / "manifest.json"
        manifest = json.loads(path.read_text())
        manifest["files"] = {p.relative_to(self.app).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                             for p in self.app.rglob("*") if p.is_file()}
        path.write_text(json.dumps(manifest))
        self.rejected(self.key)

    def test_REQ_UIK_009_S1_release_names_unknown_block_reference(self):
        path = self.folder / "composition.json"
        meta = json.loads(path.read_text())
        meta["blockIds"].append("shared/missing-component")
        path.write_text(json.dumps(meta))
        self.rejected("unresolved blocks: ['shared/missing-component']")

    def test_REQ_UIK_009_S1_release_names_duplicate_record(self):
        shutil.copytree(self.folder, self.folder.with_name("zz-duplicate"))
        self.rejected("duplicate compositions ID " + self.key)

    def test_REQ_UIK_009_S1_release_names_missing_entry(self):
        (self.folder / "index.tsx").unlink()
        self.rejected("unresolved entry")

    def test_REQ_UIK_009_S1_release_names_stale_index(self):
        (self.app / "ADMIN-CATALOG.md").write_text("stale")
        self.rejected("stale generated index: ADMIN-CATALOG.md")

    def test_REQ_UIK_009_S1_release_names_manifest_drift(self):
        path = self.app / "CATALOG.md"
        path.write_text(path.read_text() + "\nextra\n")
        self.rejected("hash differs: CATALOG.md")


class AdminUiSetupDeliveryTests(Base):
    """Exercise setup through the real installed standard and verify its recorded bytes."""

    def assert_admin_setup(self):
        self.repo.ok("ui", "setup", "web")
        web = self.repo.root / "web"
        bases = json.loads((self.repo.root / "specs/ui.json").read_text())["bases"]
        manifest = json.loads((sdd.UI_DIR / "manifest.json").read_text())["files"]
        for name in ("ADMIN-CATALOG.md", "ADMIN-BLOCKS.md", "app/gallery/admin/page.tsx"):
            self.assertTrue((web / name).is_file(), f"setup omitted {name}")
        self.assertEqual(bases, manifest)
        for name, digest in manifest.items():
            self.assertEqual(hashlib.sha256((web / name).read_bytes()).hexdigest(), digest, name)
        expected = json.loads((Path(__file__).resolve().parents[1] /
                               "tools/admin_catalog_baseline.json").read_text())
        for kind, filename, group in (("blocks", "block.json", "blocks"),
                                      ("compositions", "composition.json", "compositions")):
            records = {record["id"]: (path, record) for path in
                       (web / "components" / group / "admin").rglob(filename)
                       for record in [json.loads(path.read_text())]}
            for entry in expected[kind]:
                self.assertTrue(entry in records, f"setup omitted {kind} entry {entry}")
                path, record = records[entry]
                self.assertIn((path.parent / record["entry"]).relative_to(web).as_posix(), bases)
                if kind == "compositions":
                    self.assertIn("app" + record["gallery"] + "/page.tsx", bases)

    def test_REQ_UIK_009_S1_setup_installs_admin_catalog(self):
        self.init()
        self.assert_admin_setup()

    def test_REQ_UIK_009_B1_setup_in_empty_web_installs_admin_catalog(self):
        self.init()
        (self.repo.root / "web").mkdir()
        self.assert_admin_setup()


class AdminUiLifecycleTests(Base):
    """The candidate bundle goes through the normal setup and update entry points."""

    product_block = "components/blocks/admin/ecommerce/products/product-list-table/index.tsx"

    def setUp(self):
        super().setUp()
        self.init()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.scratch = Path(tmp.name)
        self.web = self.repo.root / "web"
        self.record = self.repo.root / "specs/ui.json"
        self.candidate = sdd.UI_DIR
        self.manifest = json.loads((self.candidate / "manifest.json").read_text())

    def missing_product_block(self):
        broken = self.scratch / "incomplete"
        shutil.copytree(self.candidate, broken)
        self.assertIn(self.product_block, self.manifest["files"])
        (broken / "app" / self.product_block).unlink()
        return mock.patch.object(sdd, "UI_DIR", broken)

    def test_REQ_UIK_009_N1_setup_refuses_missing_admin_block(self):
        before = snapshot(self.repo.root)
        with self.missing_product_block():
            code, out = self.repo.run("ui", "setup", "web")
        self.assertEqual(code, 1, out)
        self.assertIn("missing " + self.product_block, out)
        self.assertFalse(self.web.exists())
        self.assertFalse(self.record.exists())
        self.assertEqual(snapshot(self.repo.root), before)


    def approve_fixture(self):
        self.repo.ok("approve", "design", "--evidence", "scenario fixture: design accepted")

    def pre_catalog_app(self, project_file=None):
        earlier = fake_standard(self.scratch / "earlier", files={
            **FAKE_APP, "CATALOG.md": "# Pre-catalog standard", "app/gallery/page.tsx": "// Earlier gallery",
        })
        with mock.patch.object(sdd, "UI_DIR", earlier):
            self.repo.ok("ui", "setup", "web")
            self.assertFalse((self.web / "ADMIN-CATALOG.md").exists())
            if project_file is not None:
                path = self.web / self.product_block
                path.parent.mkdir(parents=True)
                path.write_bytes(project_file)
            self.approve_fixture()

    def assert_updated_bundle(self, preserved=None):
        record = json.loads(self.record.read_text())
        self.assertEqual(record["version"], self.manifest["version"])
        self.assertEqual(record["bases"], self.manifest["files"])
        for rel, expected in self.manifest["files"].items():
            content = (self.web / rel).read_bytes()
            if preserved is not None and rel == self.product_block:
                self.assertEqual(content, preserved)
            else:
                self.assertEqual(hashlib.sha256(content).hexdigest(), expected, rel)
        return record

    def test_REQ_UIK_010_S1_update_adds_admin_catalog(self):
        self.pre_catalog_app()
        out = self.repo.ok("ui", "update")
        for rel in ["ADMIN-CATALOG.md", "ADMIN-BLOCKS.md", self.product_block,
                    "components/compositions/admin/todo/tasks/task-editor/index.tsx",
                    "app/gallery/admin/todo/tasks/task-editor/page.tsx"]:
            self.assertIn("added web/" + rel, out)
        self.assertIn("replaced web/app/gallery/page.tsx", out)
        self.assert_updated_bundle()
        self.assertIs(json.loads(self.repo.ok("status", "--json"))["design_drift"], True)


    def test_REQ_UIK_010_S2_update_preserves_admin_block_clash(self):
        project_file = b"// Project-owned product table\n"
        self.pre_catalog_app(project_file)
        out = self.repo.ok("ui", "update")
        self.assertIn("kept web/" + self.product_block + " (clash: review it)", out)
        record = self.assert_updated_bundle(preserved=project_file)
        self.assertEqual(record["review"][self.product_block], "clash")
        self.assertEqual(record["kept"][self.product_block], "clash")


    def test_REQ_UIK_010_N1_update_refuses_missing_admin_block(self):
        self.pre_catalog_app()
        before = snapshot(self.repo.root)
        with self.missing_product_block():
            code, out = self.repo.run("ui", "update")
        self.assertEqual(code, 1, out)
        self.assertIn("missing " + self.product_block, out)
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_UIK_010_B1_update_current_admin_catalog_is_noop(self):
        self.repo.ok("ui", "setup", "web")
        self.approve_fixture()
        self.assert_updated_bundle()
        paths = [self.record, *(p for p in self.web.rglob("*") if p.is_file())]
        stamps = {p: (p.stat().st_ino, p.stat().st_mtime_ns) for p in paths}
        before = snapshot(self.repo.root)
        out = self.repo.ok("ui", "update")
        self.assertIn("already up to date (standard " + self.manifest["version"] + ")", out)
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertEqual(stamps, {p: (p.stat().st_ino, p.stat().st_mtime_ns) for p in paths})


class UiSetupRefusalTests(UiBase):
    """REQ-UIK-001: ui setup refuses, writing nothing, in the contract's order."""

    def no_record(self):
        self.assertFalse((self.repo.root / "specs" / "ui.json").exists())

    def test_REQ_UIK_001_S2_installs_nothing_and_runs_nothing(self):
        self.init()
        calls = []
        def forbidden(*args, **kwargs):
            calls.append(args)
            raise AssertionError("set-up ran a command")
        with mock.patch.object(subprocess, "Popen", forbidden), \
                mock.patch.object(subprocess, "run", forbidden), \
                mock.patch.object(os, "system", forbidden):
            code, out = self.repo.run("ui", "setup", "web")
        self.assertEqual(code, 0, out)
        self.assertEqual(calls, [])
        self.assertFalse((self.repo.root / "web" / "node_modules").exists())
        self.assertEqual(sorted(p.name for p in (self.repo.root / "web").iterdir()),
                         ["UI-RULES.md", "app", "components", "design", "package.json"])

    def test_REQ_UIK_001_N1_a_folder_is_required(self):
        self.init()
        self.refused(error="a folder is required")
        self.refused("", error="a folder is required")
        self.no_record()

    def test_REQ_UIK_001_N2_folder_must_be_inside_the_project(self):
        self.init()
        outside = self.repo.root.parent / (self.repo.root.name + "-web")
        self.addCleanup(lambda: outside.exists() and shutil.rmtree(outside))
        self.refused(f"../{outside.name}", error="folder must be inside the project")
        self.assertFalse(outside.exists())
        self.refused(str(self.repo.root / "web"), error="folder must be inside the project")
        self.assertFalse((self.repo.root / "web").exists())
        outside.mkdir()
        os.symlink(outside, self.repo.root / "link")
        self.refused("link/web", error="folder must be inside the project")
        self.assertEqual(list(outside.iterdir()), [])
        self.no_record()

    def test_REQ_UIK_001_N8_folder_must_be_outside_specs(self):
        self.init()
        self.refused("specs/web", error="folder must be outside specs/")
        self.refused("specs", error="folder must be outside specs/")
        self.refused("./specs/web/../web", error="folder must be outside specs/")
        if (self.repo.root / "SPECS").exists():  # a case-insensitive disk
            self.refused("SPECS/web", error="folder must be outside specs/")
        self.assertFalse((self.repo.root / "specs" / "web").exists())
        self.no_record()

    def test_REQ_UIK_001_N7_a_file_is_not_a_folder(self):
        self.init()
        self.repo.write("web", "a file\n")
        self.refused("web", error="web is not a folder")
        self.assertEqual((self.repo.root / "web").read_text(), "a file\n")
        self.no_record()

    def test_REQ_UIK_001_N3_a_folder_that_is_not_empty(self):
        self.init()
        self.repo.write("web/notes.txt", "mine\n")
        self.refused("web", error="web is not empty")
        self.assertEqual([p.name for p in (self.repo.root / "web").iterdir()], ["notes.txt"])
        self.no_record()

    def test_REQ_UIK_001_N4_a_second_ui_is_refused(self):
        self.init()
        self.repo.ok("ui", "setup", "web")
        record = (self.repo.root / "specs" / "ui.json").read_bytes()
        self.refused("app", error="this project already has a UI")
        self.assertFalse((self.repo.root / "app").exists())
        self.assertEqual((self.repo.root / "specs" / "ui.json").read_bytes(), record)

    def test_REQ_UIK_001_N5_not_initialized(self):
        self.refused("web", error="not initialized")
        self.assertFalse((self.repo.root / "web").exists())
        self.assertFalse((self.repo.root / "specs").exists())

    def test_REQ_UIK_001_N6_a_manifest_file_the_standard_does_not_ship(self):
        self.init()
        (self.ui / "app" / "components" / "ui" / "dialog.tsx").unlink()
        out = self.refused("web", error="components/ui/dialog.tsx")
        self.assertIn("missing", out)
        self.assertFalse((self.repo.root / "web").exists())
        self.no_record()

    def test_REQ_UIK_001_N9_a_shipped_file_that_does_not_match_the_manifest(self):
        self.init()
        (self.ui / "app" / "components" / "ui" / "button.tsx").write_text("export const Button = 1\n")
        out = self.refused("web", error="components/ui/button.tsx does not match the manifest")
        self.assertFalse((self.repo.root / "web").exists())
        self.no_record()

    def test_REQ_UIK_001_N10_set_up_is_all_or_nothing(self):
        self.init()
        real_copy, calls = sdd.copy_file, []
        def fail_fifth(source, target):
            calls.append(target)
            if len(calls) == 5:
                raise OSError(28, "No space left on device")
            real_copy(source, target)
        with mock.patch.object(sdd, "copy_file", fail_fifth):
            out = self.refused("web", error="web/components/ui/dialog.tsx")
        self.assertFalse((self.repo.root / "web").exists())
        self.no_record()
        self.assertFalse((self.repo.root / "specs" / ".sdd" / "ui-staging").exists())
        # the move onto an empty folder fails, then the UI record's write fails
        (self.repo.root / "web").mkdir()
        real_replace = os.replace
        for failing in (1, 2):
            count = []
            def fail_nth(src, dst):
                count.append(dst)
                if len(count) == failing:
                    raise OSError(13, "Permission denied")
                real_replace(src, dst)
            with mock.patch.object(sdd.os, "replace", fail_nth):
                out = self.refused("web", error="could not write")
            self.assertIn("web" if failing == 1 else "specs/ui.json", out)
            self.assertTrue((self.repo.root / "web").is_dir())
            self.assertEqual(list((self.repo.root / "web").iterdir()), [])
            self.no_record()
        code, out = self.repo.run("ui", "setup", "web")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.record()["folder"], "web")


# ---------------------------------------------------------------- approve design (REQ-UIK-002)

DESIGN_ROW_TEST = re.compile(r"· fingerprint ([0-9a-f]{12})\s*$")


def expected_design_fingerprint(root):
    """The design fingerprint per the design.md contract, computed independently of sdd.py."""
    root = Path(root)
    record = json.loads((root / "specs" / "ui.json").read_text())
    folder = record["folder"]
    web = root / folder
    shipped = set(record["bases"]) - set(record["kept"])
    entries = {"specs/ui.json": (root / "specs" / "ui.json").read_bytes()}
    for path in web.rglob("*"):
        rel = path.relative_to(web).as_posix()
        if path.is_file() and rel not in shipped and rel != "design/approved.json":
            entries[f"{folder}/{rel}"] = path.read_bytes()
    for rel in shipped:
        path = web / rel
        if not path.is_file():
            entries[f"{folder}/{rel}"] = None
        elif hashlib.sha256(path.read_bytes()).hexdigest() != record["bases"][rel]:
            entries[f"{folder}/{rel}"] = path.read_bytes()
    digest = hashlib.sha256()
    for path in sorted(entries):
        data = entries[path]
        digest.update(path.encode() + b"\0" + (b"r\0" if data is None else b"f%d\0" % len(data) + data))
    return digest.hexdigest()[:12]


class DesignBase(UiBase):
    """A project with the fake standard set up in web/."""

    def set_up_ui(self):
        self.init()
        self.repo.ok("ui", "setup", "web")

    def fresh(self):
        self.repo = Repo()
        self.addCleanup(self.repo.close)
        self.set_up_ui()

    @property
    def web(self):
        return self.repo.root / "web"

    def edit(self, rel, extra="// edited\n"):
        path = self.web / rel
        path.write_text(path.read_text() + extra)

    def set_theme(self, old, new):
        theme = self.web / "design" / "theme.css"
        theme.write_text(theme.read_text().replace(old, new))

    def design_rows(self):
        path = self.repo.root / "specs" / "design-approvals.md"
        return [line for line in path.read_text().splitlines()
                if line.startswith("| design")] if path.exists() else []

    def approved_record(self):
        return json.loads((self.web / "design" / "approved.json").read_text())


class DesignApproveTests(DesignBase):
    """REQ-UIK-002: approve design records a row, the changed-files record and clears the review list."""

    def assert_approved(self, out, changed):
        rows = self.design_rows()
        self.assertEqual(len(rows), 1, rows)
        match = DESIGN_ROW_TEST.search(rows[0].rstrip("|").rstrip())
        self.assertTrue(match, rows[0])
        self.assertEqual(match.group(1), expected_design_fingerprint(self.repo.root))
        self.assertTrue(rows[0].startswith("| design | "), rows[0])
        self.assertEqual(self.approved_record(), {"changed": changed})
        record = self.record()
        self.assertEqual(record["review"], {})
        self.assertIn("approved", record)
        status = self.repo.ok("status")
        self.assertIn("design: web · standard 1.2.0 · approved", status)
        self.assertNotIn("unapproved", status)
        return match.group(1)

    def test_REQ_UIK_002_S1_B1_B2_approve_records_row_fingerprint_and_changed_files(self):
        """REQ-UIK-002.S1, REQ-UIK-002.B1 and REQ-UIK-002.B2."""
        self.set_up_ui()  # S1: the theme's primary color changed and the stock button edited
        self.set_theme("oklch(0.5 0.2 260)", "oklch(0.6 0.1 30)")
        self.edit("components/ui/button.tsx")
        code, out = self.repo.run("approve", "design", "--evidence", "operator: approved")
        self.assertEqual(code, 0, out)
        self.assertIn("operator: approved · fingerprint ", self.design_rows()[0])
        self.assert_approved(out, ["components/ui/button.tsx"])
        self.fresh()  # B1: just set up, nothing edited
        code, out = self.repo.run("approve", "design", "--evidence", "operator: approved")
        self.assertEqual(code, 0, out)
        self.assert_approved(out, [])
        self.fresh()  # B2: three edited stock components
        for rel in ("components/ui/table.tsx", "components/ui/button.tsx", "components/ui/dialog.tsx"):
            self.edit(rel)
        code, out = self.repo.run("approve", "design", "--evidence", "operator: approved")
        self.assertEqual(code, 0, out)
        self.assert_approved(out, ["components/ui/button.tsx", "components/ui/dialog.tsx",
                                   "components/ui/table.tsx"])


    def test_REQ_UIK_002_S2_re_approval_after_a_change(self):
        self.set_up_ui()
        self.repo.ok("approve", "design", "--evidence", "operator: approved")
        first = DESIGN_ROW_TEST.search(self.design_rows()[0].rstrip("|").rstrip()).group(1)
        self.set_theme("--radius: 0.5rem", "--radius: 1rem")
        code, out = self.repo.run("approve", "design", "--evidence", "operator: approved again")
        self.assertEqual(code, 0, out)
        rows = self.design_rows()
        self.assertEqual(len(rows), 2, rows)
        self.assertTrue(rows[1].startswith("| design (re-approval) | "), rows[1])
        self.assertIn("operator: approved again · fingerprint ", rows[1])
        second = DESIGN_ROW_TEST.search(rows[1].rstrip("|").rstrip()).group(1)
        self.assertNotEqual(second, first)
        self.assertEqual(second, expected_design_fingerprint(self.repo.root))
        status = self.repo.ok("status")
        self.assertIn("design: web · standard 1.2.0 · approved", status)
        self.assertNotIn("unapproved", status)


    def test_REQ_UIK_002_N1_no_evidence_is_refused_with_exit_1_at_every_gate(self):
        self.set_up_ui()
        self.set_theme("oklch(0.5 0.2 260)", "oklch(0.6 0.1 30)")  # a UI with drift
        before = snapshot(self.repo.root)
        for gate in ("design", "constitution", "spec", "plan", "results", "amend"):
            for extra in ([], ["--evidence", "  "]):
                with self.subTest(gate=gate, extra=extra):
                    code, out = self.repo.run("approve", gate, *extra)
                    self.assertEqual(code, 1, out)
                    self.assertIn("error: approval needs --evidence", out)
                    self.assertNotIn("Traceback", out)
        self.assertEqual(self.design_rows(), [])
        self.assertFalse((self.web / "design" / "approved.json").exists())
        self.assertEqual(snapshot(self.repo.root), before)


    def refused_design(self, error):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "design", "--evidence", "operator: approved")
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {error}", out)
        self.assertNotIn("Traceback", out)
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def test_REQ_UIK_002_N2_nothing_changed_since_approval(self):
        self.set_up_ui()
        self.edit("components/ui/button.tsx")
        self.repo.ok("approve", "design", "--evidence", "operator: approved")
        rows = self.design_rows()
        self.refused_design("nothing changed since approval")
        self.assertEqual(self.design_rows(), rows)


    def test_REQ_UIK_002_N3_no_ui_is_set_up(self):
        self.init()
        self.refused_design("no UI is set up")
        self.assertFalse((self.repo.root / "specs" / "ui.json").exists())
        self.assertFalse((self.repo.root / "specs" / "design-approvals.md").exists())


    def test_REQ_UIK_002_N4_the_design_profile_is_missing(self):
        self.set_up_ui()
        shutil.rmtree(self.web / "design")
        out = self.refused_design("the design profile is missing")
        self.assertIn("web/design", out)
        self.assertEqual(self.design_rows(), [])
        self.assertFalse((self.repo.root / "specs" / "design-approvals.md").exists())


    def test_REQ_UIK_002_N5_the_ui_record_is_missing(self):
        self.set_up_ui()
        self.repo.ok("approve", "design", "--evidence", "operator: approved")
        self.edit("components/ui/button.tsx")
        (self.repo.root / "specs" / "ui.json").unlink()
        rows = self.design_rows()
        self.refused_design("the UI record is missing (specs/ui.json)")
        self.assertEqual(self.design_rows(), rows)
        self.assertFalse((self.repo.root / "specs" / "ui.json").exists())



DRIFT = "the design has unapproved changes"


class DesignDriftTests(DesignBase):
    """REQ-UIK-003: status, check and next report design drift and name each drifted item."""

    def approved(self):
        self.set_up_ui()
        self.repo.ok("approve", "design", "--evidence", "operator: approved")

    def drift_line(self, out):
        lines = [line for line in out.splitlines() if DRIFT in line]
        self.assertEqual(len(lines), 1, out)
        return lines[0]

    def status_drift(self, *names):
        """status reports the drift naming each of names, exits 0 and rewrites nothing."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("status")
        self.assertEqual(code, 0, out)
        self.assertNotIn("Traceback", out)
        line = self.drift_line(out)
        for name in names:
            self.assertIn(name, line)
        self.assertNotIn("· approved", out)
        self.assertEqual(snapshot(self.repo.root), before)
        return line

    def test_REQ_UIK_003_S1_status_names_the_theme_and_json_has_design_drift(self):
        self.approved()
        self.set_theme("oklch(0.5 0.2 260)", "oklch(0.6 0.1 30)")
        line = self.status_drift("theme")
        self.assertNotIn("button", line)
        self.assertNotIn("ui.json", line)
        code, out = self.repo.run("status", "--json")
        self.assertEqual(code, 0, out)
        self.assertIs(json.loads(out)["design_drift"], True)


    def change_ready(self):
        self.repo.ok("new", "demo", "--title", "Demo", "--capability", "duration=DUR")
        cid = sorted(p.name for p in (self.repo.root / "specs/changes").iterdir() if p.is_dir())[-1]
        self.repo.fill(cid)
        return cid

    def check_drift(self, *names):
        """check reports the drift as an error naming each of names, exits 1 and rewrites nothing."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        self.assertNotIn("Traceback", out)
        line = self.drift_line(out)
        for name in names:
            self.assertIn(name, line)
        self.assertEqual(snapshot(self.repo.root), before)
        return out, line

    def test_REQ_UIK_003_S2_check_reports_drift_as_an_error_naming_the_theme(self):
        self.approved()
        self.change_ready()
        self.assertEqual(self.repo.run("check")[0], 0)
        self.set_theme("oklch(0.5 0.2 260)", "oklch(0.6 0.1 30)")
        out, line = self.check_drift("theme")
        self.assertIn("errors (1):", out)
        self.assertIn("result: FAIL", out)


    def no_drift(self):
        """status shows the approved design line and no drift note, exit 0, nothing rewritten."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("status")
        self.assertEqual(code, 0, out)
        self.assertNotIn(DRIFT, out)
        self.assertIn("design: web · standard 1.2.0 · approved", out)
        self.assertIs(json.loads(self.repo.run("status", "--json")[1])["design_drift"], False)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_UIK_003_S3_restoring_the_theme_clears_the_drift(self):
        self.approved()
        self.set_theme("oklch(0.5 0.2 260)", "oklch(0.6 0.1 30)")
        self.status_drift("theme")
        self.set_theme("oklch(0.6 0.1 30)", "oklch(0.5 0.2 260)")
        self.no_drift()


    CARD = "components/ProductCard.tsx"

    def test_REQ_UIK_003_N1_status_names_an_added_project_component(self):
        self.approved()
        self.repo.write(f"web/{self.CARD}", "export function ProductCard() { return null }\n")
        line = self.status_drift("ProductCard", f"web/{self.CARD} added")
        self.assertNotIn("theme", line)

    def approved_with_card(self):
        self.set_up_ui()
        self.repo.write(f"web/{self.CARD}", "export function ProductCard() { return null }\n")
        self.repo.ok("approve", "design", "--evidence", "operator: approved")
        self.no_drift()

    def test_REQ_UIK_003_N5_status_names_a_changed_project_component(self):
        self.approved_with_card()
        self.edit(self.CARD)
        line = self.status_drift("ProductCard", f"web/{self.CARD} changed")
        self.assertNotIn("added", line)

    def test_REQ_UIK_003_N6_status_names_a_removed_project_component(self):
        self.approved_with_card()
        (self.web / self.CARD).unlink()
        line = self.status_drift("ProductCard", f"web/{self.CARD} removed")
        self.assertNotIn("changed", line)


    def test_REQ_UIK_003_N9_check_names_a_component_added_anywhere_in_the_folder(self):
        self.approved()
        self.repo.write("web/components/cart/cart-line.tsx", "export function CartLine() { return null }\n")
        out, line = self.check_drift("web/components/cart/cart-line.tsx added")
        self.assertIn("error", out)
        self.assertNotIn("theme", line)

    def test_REQ_UIK_003_N2_check_names_a_changed_shipped_file(self):
        self.approved()
        self.edit("components/ui/dialog.tsx")
        out, line = self.check_drift("web/components/ui/dialog.tsx changed")
        self.assertNotIn("button", line)

    def test_REQ_UIK_003_N3_check_names_a_removed_shipped_file(self):
        self.approved()
        (self.web / "components/ui/table.tsx").unlink()
        out, line = self.check_drift("web/components/ui/table.tsx removed")
        self.assertNotIn("dialog", line)

    def test_REQ_UIK_003_B1_a_one_character_edit_to_a_shipped_file_is_drift(self):
        self.approved()
        self.edit("components/ui/button.tsx", extra=" ")
        out, line = self.check_drift("web/components/ui/button.tsx changed")
        self.assertNotIn("dialog", line)


    def test_REQ_UIK_003_N7_a_rewritten_base_names_the_ui_record_and_the_file(self):
        self.approved()
        self.edit("components/ui/button.tsx")
        path = self.repo.root / "specs" / "ui.json"
        record = self.record()
        record["bases"]["components/ui/button.tsx"] = hashlib.sha256(
            (self.web / "components/ui/button.tsx").read_bytes()).hexdigest()
        path.write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
        out, line = self.check_drift("specs/ui.json", "web/components/ui/button.tsx changed")
        self.assertIn("UI record", line)
        self.assertNotIn("dialog", line)


    def test_REQ_UIK_003_N4_check_says_the_design_profile_is_missing(self):
        self.approved()
        shutil.rmtree(self.web / "design")
        self.check_drift("the design profile is missing", "web/design")

    def test_REQ_UIK_003_N8_check_says_the_ui_record_is_missing(self):
        self.approved()
        (self.repo.root / "specs" / "ui.json").unlink()
        self.check_drift("the UI record is missing (specs/ui.json)")

    def test_REQ_UIK_003_N10_an_unreadable_ui_record_is_drift(self):
        self.approved()
        (self.repo.root / "specs" / "ui.json").write_text("{not json")
        line = self.status_drift("specs/ui.json", "can't be read")
        self.assertIn("UI record", line)

    def test_REQ_UIK_003_N10_a_malformed_ui_record_is_unreadable_drift(self):
        self.approved()
        path = self.repo.root / "specs" / "ui.json"
        good = json.loads(path.read_text())
        outside = self.repo.root.parent / "outside-ui"
        bads = [dict(good, review=["x"]), dict(good, kept=5), dict(good, bases="x"),
                dict(good, folder=5), dict(good, version=3), dict(good, approved="x"),
                dict(good, folder="/"), dict(good, folder=str(self.repo.root / good["folder"])), dict(good, folder=str(outside)), dict(good, folder="../../x"),
                dict(good, folder="web/../../x")]
        for bad in bads:
            with self.subTest(bad={k: v for k, v in bad.items() if good.get(k) != v}):
                path.write_text(json.dumps(bad))
                def no_walk(*args, **kwargs):
                    raise AssertionError("the folder was walked")
                with mock.patch.object(sdd, "design_entries", no_walk):
                    line = self.status_drift("specs/ui.json", "can't be read")
                    self.assertIn("UI record", line)
                    self.check_drift("specs/ui.json", "can't be read")

    def test_REQ_UIK_003_N11_an_unreadable_approvals_file_is_an_error(self):
        self.approved()
        (self.repo.root / "specs" / "design-approvals.md").write_bytes(b"\xff\xfe\x00bad")
        self.check_drift("specs/design-approvals.md", "can't be read")


    def test_REQ_UIK_003_B3_B2_junk_lock_packages_build_output_and_pages_never_count(self):
        """REQ-UIK-003.B3 and REQ-UIK-003.B2."""
        self.approved()  # B3: OS and editor junk
        for rel in (".DS_Store", "components/x.tsx~", "components/.x.tsx.swp", "components/Thumbs.db",
                    "components/x.tsx.bak", "components/x.tsx.orig"):
            self.repo.write(f"web/{rel}", "junk\n")
        self.no_drift()
        self.fresh()  # B2: a lock and a project page exist at approval
        self.repo.write("web/package-lock.json", '{"lockfileVersion": 3}\n')
        self.repo.write("web/app/shop/page.tsx", "export default function Shop() { return null }\n")
        self.repo.ok("approve", "design", "--evidence", "operator: approved")
        self.no_drift()
        self.repo.write("web/package-lock.json", '{"lockfileVersion": 3, "packages": {}}\n')
        self.edit("app/shop/page.tsx")
        for rel in ("node_modules/react/index.js", ".next/build-manifest.json", "out/index.html",
                    "tsconfig.tsbuildinfo", "next-env.d.ts", "pnpm-lock.yaml", "yarn.lock", "bun.lockb",
                    "app/blog/[slug]/page.mdx", ".git/HEAD"):
            self.repo.write(f"web/{rel}", "x\n")
        self.no_drift()


    def test_REQ_UIK_003_S4_next_prints_only_the_design_line(self):
        self.approved()
        self.change_ready()
        self.set_theme("oklch(0.5 0.2 260)", "oklch(0.6 0.1 30)")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("next")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.splitlines(), [f"{DRIFT}: review the gallery, then sdd approve design"])
        self.assertEqual(snapshot(self.repo.root), before)


class DesignGateTests(DesignBase):
    """REQ-UIK-004: unapproved design drift refuses every gate; approve design, approve constitution and new pass."""

    def approved(self):
        self.set_up_ui()
        self.approve_design()

    def approve_design(self):
        self.repo.ok("approve", "design", "--evidence", "operator: approved")

    def drift(self):
        self.set_theme("oklch(0.5 0.2 260)", "oklch(0.6 0.1 30)")

    def mini_ready(self):
        """A mini draft ready for plan approval; returns its spec.md."""
        self.repo.ok("new", "demo", "--title", "Demo", "--capability", "duration=DUR")
        cid = sorted(p.name for p in (self.repo.root / "specs/changes").iterdir() if p.is_dir())[-1]
        self.repo.fill(cid)
        return self.repo.main_file(cid)

    def status_of(self, path):
        return re.search(r"^status: (\S+)", path.read_text(), re.M).group(1)

    def refused(self, *args, says=(DRIFT,)):
        """The gate exits 1 with each of says in its output, no traceback, and changes no file."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run(*args)
        self.assertEqual(code, 1, out)
        self.assertNotIn("Traceback", out)
        for text in says:
            self.assertIn(text, out)
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def plan_refused(self, spec, says=(DRIFT,)):
        """approve plan refuses: the change stays draft, no plan row, spec.md unchanged."""
        out = self.refused("approve", "plan", "--evidence", "ok", says=says)
        self.assertEqual(self.status_of(spec), "draft")
        self.assertNotIn("| plan |", spec.read_text())
        return out

    def plan_passes(self, spec):
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.assertEqual(self.status_of(spec), "planned")
        self.assertIn("| plan |", spec.read_text())

    def test_REQ_UIK_004_S1_S2_S3_gates_pass_with_an_approved_design(self):
        """REQ-UIK-004.S1, REQ-UIK-004.S2 and REQ-UIK-004.S3."""
        self.approved()  # S1: an approved design with no drift
        self.plan_passes(self.mini_ready())
        self.fresh()  # S2: design drift, then the design approved
        self.approve_design()
        spec = self.mini_ready()
        self.drift()
        self.approve_design()
        self.plan_passes(spec)
        self.fresh()  # S3: a never-approved UI, the design approved, then approve plan
        spec = self.mini_ready()
        self.approve_design()
        self.plan_passes(spec)


    def test_REQ_UIK_004_N1_approve_plan_refuses_with_drift(self):
        self.approved()
        spec = self.mini_ready()
        self.drift()
        out = self.plan_refused(spec)
        self.assertIn("theme", out)


    def standard_verifying(self):
        """A standard change in verifying, verify check OK, "Verdict: PASS"; returns its folder."""
        self.repo.ok("new", "x", "--title", "X", "--size", "standard", "--capability", "duration=DUR")
        folder = sorted(p for p in (self.repo.root / "specs/changes").iterdir() if p.is_dir())[-1]
        set_file_section(folder / "spec.md", "Requirements", VALID_REQS)
        set_file_section(folder / "spec.md", "Known gaps", "- None\n")
        set_file_section(folder / "clarifications.md", "Clarifications", ROUND_DONE)
        self.repo.ok("approve", "spec", "--evidence", "ok")
        set_file_section(folder / "design.md", "Test strategy", "- Test command: `python3 -m unittest`\n")
        self.repo.ok("advance", "designed")
        set_file_section(folder / "tasks.md", "Tasks", STD_DONE_TASKS)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        set_file_section(folder / "verification.md", "Verification", "Verdict: PASS\n")
        self.repo.ok("check", "--stage", "verify")
        return folder

    def test_REQ_UIK_004_N2_approve_results_refuses_with_drift(self):
        self.approved()
        folder = self.standard_verifying()
        self.drift()
        self.refused("approve", "results", "--evidence", "ok")
        proposal = (folder / "proposal.md").read_text()
        self.assertIn("status: verifying", proposal)
        self.assertNotIn("| results |", proposal)

    def test_REQ_UIK_004_N3_archive_refuses_with_drift(self):
        self.approved()
        cid = self.mini_ready().parent.name
        self.repo.fill(cid, design_and_tasks=DONE_TASKS)
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("approve", "plan", "--evidence", "ok")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.ok("advance", "verified")
        self.drift()
        self.refused("archive")
        self.assertTrue((self.repo.root / "specs/changes" / cid).is_dir())
        self.assertFalse((self.repo.root / "specs/archive" / cid).exists())
        self.assertFalse((self.repo.root / "specs/capabilities/duration").exists())

    def test_REQ_UIK_004_N5_a_never_approved_ui_refuses_the_gates(self):
        self.set_up_ui()
        out = self.plan_refused(self.mini_ready())
        self.assertIn("never approved", out)

    def test_REQ_UIK_004_N7_both_reasons_when_the_constitution_also_changed(self):
        self.approved()
        self.repo.ok("approve", "constitution", "--evidence", "Operator: ok")
        spec = self.mini_ready()
        self.drift()
        constitution = self.repo.root / "specs/constitution.md"
        constitution.write_text(constitution.read_text().replace("## Approvals", "10. Anything goes.\n\n## Approvals", 1))
        self.plan_refused(spec, says=(DRIFT, "the constitution changed since approval"))

    def test_REQ_UIK_004_N4_a_missing_design_profile_refuses_the_gates(self):
        self.approved()
        spec = self.mini_ready()
        shutil.rmtree(self.web / "design")
        self.assertTrue((self.repo.root / "specs/ui.json").is_file())
        self.plan_refused(spec, says=(DRIFT, "the design profile is missing"))

    def test_REQ_UIK_004_N6_a_missing_ui_record_with_approval_rows_refuses_the_gates(self):
        self.approved()
        spec = self.mini_ready()
        (self.repo.root / "specs/ui.json").unlink()
        self.assertTrue(self.design_rows())
        self.plan_refused(spec, says=(DRIFT, "the UI record is missing"))

    def test_REQ_UIK_004_N8_an_unreadable_ui_record_refuses_the_gates_with_no_traceback(self):
        self.approved()
        spec = self.mini_ready()
        (self.repo.root / "specs/ui.json").write_text("{not json")
        self.plan_refused(spec, says=(DRIFT, "the UI record can't be read (specs/ui.json)"))

    def test_REQ_UIK_004_B1_B2_new_and_approve_constitution_are_not_blocked(self):
        """REQ-UIK-004.B1 and REQ-UIK-004.B2."""
        self.approved()  # B1: design drift and an active draft, then new demo
        self.mini_ready()
        self.drift()
        changes = self.repo.root / "specs/changes"
        before = {p.name for p in changes.iterdir() if p.is_dir()}
        code, out = self.repo.run("new", "demo", "--title", "Demo again", "--capability", "duration=DUR")
        self.assertEqual(code, 0, out)
        self.assertEqual(len({p.name for p in changes.iterdir() if p.is_dir()} - before), 1)
        constitution = self.repo.root / "specs/constitution.md"  # B2: drift and an edited constitution
        constitution.write_text(constitution.read_text().replace("## Approvals", "10. Anything goes.\n\n## Approvals", 1))
        rows = constitution.read_text().count("| constitution")
        code, out = self.repo.run("approve", "constitution", "--evidence", "Operator: ok")
        self.assertEqual(code, 0, out)
        self.assertEqual(constitution.read_text().count("| constitution"), rows + 1)
        self.assertIn(DRIFT, self.repo.run("status")[1])  # the design drift is still there



# ---------------------------------------------------------------- ui update (REQ-UIK-005)

NEW_BUTTON = "export function Button() { return 'v1.3' }\n"
NEW_DIALOG = "export function Dialog() { return 'v1.3' }\n"
APP_13 = dict(FAKE_APP, **{"components/ui/button.tsx": NEW_BUTTON, "components/ui/dialog.tsx": NEW_DIALOG})
STOCK = ("components/ui/button.tsx", "components/ui/carousel.tsx", "components/ui/dialog.tsx",
         "components/ui/table.tsx")


class UiUpdateTests(DesignBase):
    """REQ-UIK-005: ui update brings the shipped files to the installed standard, keeping the project's edits."""

    def set_up_ui(self):
        sdd.UI_DIR = self.ui  # the 1.2.0 standard; UiBase's patcher restores the real one
        super().set_up_ui()

    def approved(self):
        self.set_up_ui()
        self.approve_design()

    def approve_design(self):
        self.repo.ok("approve", "design", "--evidence", "operator: approved")

    def install(self, version="1.3.0", files=None):
        """Install another shipped standard as sdd.UI_DIR."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        sdd.UI_DIR = fake_standard(Path(tmp.name) / "ui", version, APP_13 if files is None else files)
        return json.loads((sdd.UI_DIR / "manifest.json").read_text())["files"]

    def update(self):
        code, out = self.repo.run("ui", "update")
        self.assertEqual(code, 0, out)
        self.assertNotIn("Traceback", out)
        self.assertFalse((self.repo.root / "specs" / ".sdd" / "ui-staging").exists())
        return out

    def to_review(self):
        out = self.repo.ok("status")
        return [line for line in out.splitlines() if line.startswith("to review:")], out

    def test_REQ_UIK_005_S1_B1_B2_update_replaces_unchanged_files_keeps_and_flags_changed_ones(self):
        """REQ-UIK-005.S1, REQ-UIK-005.B1 and REQ-UIK-005.B2."""
        self.set_up_ui()  # S1: the stock button changed, then approved
        self.edit("components/ui/button.tsx")
        edited = (self.web / "components/ui/button.tsx").read_text()
        self.approve_design()
        files = self.install()
        out = self.update()
        self.assertEqual((self.web / "components/ui/dialog.tsx").read_text(), NEW_DIALOG)
        self.assertEqual((self.web / "components/ui/button.tsx").read_text(), edited)
        self.assertIn("web/components/ui/dialog.tsx", out)
        self.assertIn("web/components/ui/button.tsx", out)
        record = self.record()
        self.assertEqual(record["version"], "1.3.0")
        self.assertEqual(record["bases"], files)
        self.assertEqual(record["review"], {"components/ui/button.tsx": "changed"})
        review, status = self.to_review()
        self.assertEqual(len(review), 1, status)
        self.assertIn("web/components/ui/button.tsx", review[0])
        self.assertNotIn("dialog", review[0])
        drift = [line for line in status.splitlines() if DRIFT in line]
        self.assertEqual(len(drift), 1, status)
        self.assertIn("the UI record (specs/ui.json)", drift[0])
        self.fresh()  # B1: no shipped file changed
        self.approve_design()
        files = self.install()
        self.update()
        for rel, content in APP_13.items():
            self.assertEqual((self.web / rel).read_text(), content, rel)
        self.assertEqual(self.record()["review"], {})
        self.assertEqual(self.record()["bases"], files)
        self.assertEqual(self.to_review()[0], [])
        self.fresh()  # B2: every stock component changed
        for rel in STOCK:
            self.edit(rel)
        edited = {rel: (self.web / rel).read_text() for rel in STOCK}
        self.approve_design()
        self.install()
        self.update()
        for rel in STOCK:
            self.assertEqual((self.web / rel).read_text(), edited[rel], rel)
        self.assertEqual(self.record()["review"], {rel: "changed" for rel in STOCK})
        review = self.to_review()[0]
        self.assertEqual(len(review), 1)
        for rel in STOCK:
            self.assertIn(f"web/{rel}", review[0])


    def test_REQ_UIK_005_S2_approving_the_design_clears_the_review_list(self):
        self.set_up_ui()
        self.edit("components/ui/button.tsx")
        self.approve_design()
        self.install()
        self.update()
        self.assertTrue(self.to_review()[0])
        self.approve_design()
        review, status = self.to_review()
        self.assertEqual(review, [], status)
        self.assertNotIn(DRIFT, status)
        self.assertIn("design: web · standard 1.3.0 · approved", status)
        self.assertEqual(self.record()["review"], {})


    def updated_without_carousel(self):
        """An approved 1.2.0 UI updated to a 1.3.0 that no longer ships the carousel."""
        self.approved()
        self.install(files={k: v for k, v in APP_13.items() if k != "components/ui/carousel.tsx"})
        return self.update()

    def test_REQ_UIK_005_S3_update_keeps_a_file_the_new_version_no_longer_ships(self):
        stock = FAKE_APP["components/ui/carousel.tsx"]
        out = self.updated_without_carousel()
        self.assertEqual((self.web / "components/ui/carousel.tsx").read_text(), stock)
        self.assertIn("web/components/ui/carousel.tsx", out)
        record = self.record()
        self.assertEqual(record["kept"], {"components/ui/carousel.tsx": "removed upstream"})
        self.assertEqual(record["review"], {"components/ui/carousel.tsx": "removed upstream"})
        self.assertNotIn("components/ui/carousel.tsx", record["bases"])
        review, status = self.to_review()
        self.assertEqual(len(review), 1, status)
        self.assertIn("web/components/ui/carousel.tsx (removed upstream)", review[0])


    RATING = "components/ui/rating.tsx"

    def test_REQ_UIK_005_S4_update_keeps_a_project_file_at_a_new_shipped_path_and_flags_the_clash(self):
        self.set_up_ui()
        mine = "export function Rating() { return 'mine' }\n"
        self.repo.write(f"web/{self.RATING}", mine)
        self.approve_design()
        files = self.install(files=dict(APP_13, **{self.RATING: "export function Rating() { return null }\n"}))
        out = self.update()
        self.assertEqual((self.web / self.RATING).read_text(), mine)
        self.assertIn(f"web/{self.RATING}", out)
        self.assertIn("clash", out)
        record = self.record()
        self.assertEqual(record["kept"], {self.RATING: "clash"})
        self.assertEqual(record["review"], {self.RATING: "clash"})
        self.assertEqual(record["bases"], files)
        self.assertEqual((self.web / "components/ui/dialog.tsx").read_text(), NEW_DIALOG)
        self.assertEqual((self.web / "components/ui/button.tsx").read_text(), NEW_BUTTON)
        review, status = self.to_review()
        self.assertEqual(len(review), 1, status)
        self.assertIn(f"web/{self.RATING} (clash)", review[0])
        self.assertEqual(review[0].count(self.RATING), 1)


    def test_REQ_UIK_005_S5_update_does_not_re_add_an_approved_deletion(self):
        self.set_up_ui()
        (self.web / "components/ui/table.tsx").unlink()
        self.approve_design()
        files = self.install(files=dict(APP_13, **{"components/ui/table.tsx": "export const Table = 2\n"}))
        out = self.update()
        self.assertFalse((self.web / "components/ui/table.tsx").exists())
        self.assertIn("web/components/ui/table.tsx", out)
        record = self.record()
        self.assertEqual(record["review"], {"components/ui/table.tsx": "deleted"})
        self.assertEqual(record["bases"], files)
        review, status = self.to_review()
        self.assertEqual(len(review), 1, status)
        self.assertIn("web/components/ui/table.tsx (deleted)", review[0])


    def test_REQ_UIK_005_B4_a_kept_removed_upstream_file_is_watched_as_a_project_component(self):
        self.updated_without_carousel()
        self.approve_design()
        self.edit("components/ui/carousel.tsx")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("status")
        self.assertEqual(code, 0, out)
        drift = [line for line in out.splitlines() if DRIFT in line]
        self.assertEqual(len(drift), 1, out)
        self.assertIn("web/components/ui/carousel.tsx changed", drift[0])
        self.assertEqual(drift[0].count("carousel"), 1)
        self.assertEqual(snapshot(self.repo.root), before)


    def at_1_3_0(self):
        """An approved UI set up from 1.3.0."""
        self.install()
        self.ui = sdd.UI_DIR
        self.approved()

    def refused_update(self, *says):
        """ui update exits 1 with each of says, no traceback, and writes nothing."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("ui", "update")
        self.assertEqual(code, 1, out)
        self.assertIn("error: ", out)
        self.assertNotIn("Traceback", out)
        for text in says:
            self.assertIn(text, out)
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def test_REQ_UIK_005_N1_same_version_and_manifest_is_already_up_to_date(self):
        self.at_1_3_0()
        before = snapshot(self.repo.root)
        out = self.update()
        self.assertIn("already up to date", out)
        self.assertNotIn("wrote", out)
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_UIK_005_B5_same_version_with_a_changed_manifest_is_an_update(self):
        self.at_1_3_0()
        dialog = "export function Dialog() { return 'v1.3 rebuilt' }\n"
        files = self.install(files=dict(APP_13, **{"components/ui/dialog.tsx": dialog}))
        out = self.update()
        self.assertNotIn("already up to date", out)
        self.assertEqual((self.web / "components/ui/dialog.tsx").read_text(), dialog)
        record = self.record()
        self.assertEqual(record["version"], "1.3.0")
        self.assertEqual(record["bases"]["components/ui/dialog.tsx"], hashlib.sha256(dialog.encode()).hexdigest())
        self.assertEqual(record["bases"], files)


    def test_REQ_UIK_005_N2_refuse_an_installed_standard_older_than_the_projects(self):
        self.at_1_3_0()
        self.install("1.2.0", FAKE_APP)
        self.refused_update("installed standard 1.2.0 is older than 1.3.0")
        self.assertEqual(self.record()["version"], "1.3.0")
        self.install("1.10.0")  # versions compare as numbers, not text
        self.ui = sdd.UI_DIR
        self.fresh()
        self.approve_design()
        self.install("1.9.0")
        self.refused_update("installed standard 1.9.0 is older than 1.10.0")
        self.assertEqual(self.record()["version"], "1.10.0")


    def test_REQ_UIK_005_N3_refuse_update_when_no_ui_is_set_up(self):
        self.init()
        self.install()
        self.refused_update("no UI is set up")
        self.assertFalse((self.repo.root / "specs" / "ui.json").exists())


    def test_REQ_UIK_005_N5_refuse_update_while_the_design_has_unapproved_changes(self):
        self.approved()
        self.edit("components/ui/dialog.tsx")
        self.install()
        self.refused_update(DRIFT, "web/components/ui/dialog.tsx changed")
        self.assertEqual(self.record()["version"], "1.2.0")


    def test_REQ_UIK_005_B3_refuse_update_with_drift_even_at_the_current_version(self):
        self.at_1_3_0()
        self.set_theme("oklch(0.5 0.2 260)", "oklch(0.6 0.1 30)")
        out = self.refused_update(DRIFT, "theme")
        self.assertNotIn("up to date", out)

    def test_REQ_UIK_005_N6_refuse_update_when_the_design_profile_is_missing(self):
        self.approved()
        shutil.rmtree(self.web / "design")
        self.install()
        self.refused_update(DRIFT, "the design profile is missing", "web/design")
        self.assertEqual(self.record()["version"], "1.2.0")


    def test_REQ_UIK_005_N4_refuse_update_when_a_manifest_file_is_not_shipped(self):
        self.approved()
        self.install()
        (sdd.UI_DIR / "app" / "components/ui/dialog.tsx").unlink()
        out = self.refused_update("components/ui/dialog.tsx", "missing")
        self.assertEqual(self.record()["version"], "1.2.0")


    def test_REQ_UIK_005_N7_rerunning_the_failed_update_exits_0_and_applies_it(self):
        self.approved()
        self.install(files=dict(APP_13, **{self.RATING: "export function Rating() { return null }\n"}))
        real_copy, calls = sdd.copy_file, []
        def fail_third(source, target):
            calls.append(target)
            if len(calls) == 3:
                raise OSError(28, "No space left on device")
            real_copy(source, target)
        with mock.patch.object(sdd, "copy_file", fail_third):
            self.refused_update("could not write")
        self.assertEqual(self.record()["version"], "1.2.0")
        out = self.update()  # the same 1.3.0 update, nothing failing now: exit 0 and applied
        self.assertNotIn("already up to date", out)
        self.assertEqual(self.record()["version"], "1.3.0")
        self.assertEqual((self.web / "components/ui/dialog.tsx").read_text(), NEW_DIALOG)
        self.assertEqual((self.web / self.RATING).read_text(), "export function Rating() { return null }\n")

    def test_REQ_UIK_005_N7_update_is_all_or_nothing_when_a_write_fails(self):
        self.approved()
        self.install(files=dict(APP_13, **{self.RATING: "export function Rating() { return null }\n"}))
        staging = self.repo.root / "specs" / ".sdd" / "ui-staging"
        real_copy, calls = sdd.copy_file, []
        def fail_third(source, target):  # button, dialog, then rating
            calls.append(target)
            if len(calls) == 3:
                raise OSError(28, "No space left on device")
            real_copy(source, target)
        with mock.patch.object(sdd, "copy_file", fail_third):
            out = self.refused_update("could not write", f"web/{self.RATING}")
        self.assertFalse(staging.exists())
        self.assertEqual(self.record()["version"], "1.2.0")
        # the swap fails at the 3rd file, then the UI record's write fails: both are undone
        real_replace = os.replace
        for failing, named in ((self.web / self.RATING, f"web/{self.RATING}"),
                               (self.repo.root / "specs" / "ui.json", "specs/ui.json")):
            def fail_at(src, dst, failing=failing):
                if Path(dst).resolve() == failing.resolve():
                    raise OSError(13, "Permission denied")
                real_replace(src, dst)
            with self.subTest(failing=named), mock.patch.object(sdd.os, "replace", fail_at):
                self.refused_update("could not write", named)
            self.assertFalse(staging.exists())
        # a killed run leaves its staging folder: the next update undoes it first
        before = snapshot(self.repo.root)
        def killed(src, dst):
            if Path(dst).resolve() == (self.web / self.RATING).resolve():
                raise KeyboardInterrupt
            real_replace(src, dst)
        with mock.patch.object(sdd.os, "replace", killed), self.assertRaises(KeyboardInterrupt):
            self.repo.run("ui", "update")
        self.assertTrue((staging / "journal.json").is_file())
        self.assertEqual((self.web / "components/ui/dialog.tsx").read_text(), NEW_DIALOG)
        sdd.UI_DIR = self.ui  # 1.2.0 again: the leftover is undone, then the same version is up to date
        out = self.update()
        self.assertIn("already up to date", out)
        self.assertEqual(snapshot(self.repo.root), before)
        self.install(files=dict(APP_13, **{self.RATING: "export function Rating() { return null }\n"}))
        real_clear = sdd.clear_staging
        def killed_after_the_record(project):
            if (staging / "journal.json").is_file() and self.record()["version"] == "1.3.0":
                raise KeyboardInterrupt  # stopped after the UI record was written
            real_clear(project)
        with mock.patch.object(sdd, "clear_staging", killed_after_the_record), \
                self.assertRaises(KeyboardInterrupt):
            self.repo.run("ui", "update")
        self.assertTrue((staging / "journal.json").is_file())
        code, out = self.repo.run("ui", "update")  # complete, so not undone: it awaits approval
        self.assertEqual(code, 1, out)
        self.assertIn(DRIFT, out)
        self.assertFalse(staging.exists())
        self.assertEqual(self.record()["version"], "1.3.0")
        self.assertEqual((self.web / "components/ui/dialog.tsx").read_text(), NEW_DIALOG)
        self.assertEqual((self.web / self.RATING).read_text(), "export function Rating() { return null }\n")



# ---------------------------------------------------------------- no UI (REQ-UIK-006)

class NoUiTests(Base):
    """REQ-UIK-006: a project with no UI record and no design row behaves as before."""

    def mini_ready(self):
        self.repo.ok("new", "demo", "--title", "Demo", "--capability", "duration=DUR")
        cid = sorted(p.name for p in (self.repo.root / "specs/changes").iterdir() if p.is_dir())[-1]
        self.repo.fill(cid)
        return self.repo.main_file(cid)

    def no_design(self, out):
        """No design finding: no drift, no design line, nothing about a UI record, profile or approval
        (the plan's own design notes may still be mentioned)."""
        self.assertNotIn(DRIFT, out)
        self.assertNotRegex(out, r"(?mi)^design:|design profile|design approval|approve design|ui\.json"
                                 r"|UI record|no UI|to review:")
        self.assertNotIn("Traceback", out)

    def test_REQ_UIK_006_S1_S2_B1_a_project_without_a_ui_sees_no_design_line_and_no_refusal(self):
        """REQ-UIK-006.S1, REQ-UIK-006.S2 and REQ-UIK-006.B1."""
        self.init()  # S2: status
        code, out = self.repo.run("status", "--json")
        self.assertEqual(code, 0, out)
        data = json.loads(out)
        self.assertNotIn("design", data)
        self.assertFalse(data.get("design_drift", False))
        code, out = self.repo.run("status")
        self.assertEqual(code, 0, out)
        self.no_design(out)
        spec = self.mini_ready()  # S1: approve plan
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 0, out)
        self.no_design(out)
        self.assertRegex(spec.read_text(), r"(?m)^status: planned")
        self.repo = Repo()  # B1: a hand-made Next.js app in web/, no UI record
        self.addCleanup(self.repo.close)
        self.init()
        self.repo.write("web/package.json", '{"name": "shop", "dependencies": {"next": "15.0.0"}}\n')
        self.repo.write("web/app/page.tsx", "export default function Page() { return null }\n")
        self.repo.write("web/components/ui/button.tsx", "export function Button() { return null }\n")
        self.mini_ready()
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.no_design(out)
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_UIK_006_N1_check_reports_nothing_about_a_design_without_a_ui(self):
        self.init()
        self.mini_ready()
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.no_design(out)
        code, out = self.repo.run("check", "--json")
        self.assertEqual(code, 0, out)
        self.assertFalse([e for e in json.loads(out)["errors"] if "design" in e.lower()])
        self.assertEqual(snapshot(self.repo.root), before)


# ---------------------------------------------------------------- proposal topics (REQ-PRP-001, REQ-PRP-002)

CONDITIONAL_NAMES = ("terms", "data", "systems", "constraints", "quality", "ui", "risk", "impact")


def covered_except(*names, extra=(), replace=None):
    """The covered rows without the named topics, with the extra rows appended and some rows replaced."""
    replace = replace or {}
    rows = [replace.get(row[0], row) for row in COVERED_ROWS if row[0] not in names]
    return topics_table(*rows, *extra)


class TopicsBase(Base):
    """A feature change 0001-x, otherwise ready for its gate, with a Topics table of the test's choosing."""

    cid = "0001-x"

    def standard(self, topics=COVERED_TOPICS, kind="feature"):
        """A standard draft 0001-x, otherwise ready for spec approval, whose Topics section holds
        `topics` (None: no Topics section)."""
        self.init()
        self.repo.ok("new", "x", "--title", "X", "--size", "standard", "--type", kind, "--capability", "duration=DUR")
        folder = self.repo.change_dir(self.cid)
        reqs = MODIFIED_WITH_REGRESSION if kind == "defect" else VALID_REQS
        set_file_section(folder / "spec.md", "Requirements", reqs)
        set_file_section(folder / "spec.md", "Known gaps", "- None\n")
        set_file_section(folder / "clarifications.md", "Clarifications", ROUND_DONE)
        self.repo.set_topics(self.cid, topics)
        return self.cid

    def mini(self, topics=COVERED_TOPICS, kind="feature"):
        """A mini draft 0001-x, otherwise ready for plan approval, whose Topics section holds `topics`."""
        self.init()
        self.repo.ok("new", "x", "--title", "X", "--type", kind, "--capability", "duration=DUR")
        self.repo.fill(self.cid, verdict=None)
        self.repo.set_section(self.cid, "Clarifications", ROUND_DONE)
        self.repo.set_topics(self.cid, topics)
        return self.cid

    def topic_lines(self, out):
        return [line for line in out.splitlines() if "topic" in line.lower()]

    def check(self, *args):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", "spec", *args)
        self.assertEqual(snapshot(self.repo.root), before, "check changed a file")
        return code, out

    def refused_with(self, error):
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertIn(f"  - {error}", out.splitlines())
        return out



class TopicsCheckTests(TopicsBase):
    """REQ-PRP-001: check reads the Topics table of a feature or hardening draft."""

    def test_REQ_PRP_001_S1_S2_B1_B2_B3_B4_a_covered_table_passes(self):
        cases = {
            "REQ-PRP-001.S1": ("standard", COVERED_TOPICS),
            "REQ-PRP-001.S2": ("mini", covered_except(replace={
                "must-never": ("must-never", "N/A: nothing can be lost here", "product owner")})),
            "REQ-PRP-001.B1": ("standard", covered_except(replace={
                "priority": ("priority", "N/A: nothing is scheduled", "product owner")})),
            "REQ-PRP-001.B2": ("standard", covered_except(replace={
                "why": ("Why", "the why answer", "product owner"),
                "users": ("USERS", "the users answer", "product owner")})),
            "REQ-PRP-001.B3": ("standard", COVERED_TOPICS),
            "REQ-PRP-001.B4": ("standard", covered_except(extra=[
                (name, f"the {name} answer", "product owner") if name != "impact"
                else ("impact", "N/A: nothing existing changes", "product owner") for name in CONDITIONAL_NAMES])),
        }
        for scenario, (size, topics) in cases.items():
            with self.subTest(scenario):
                self.repo = Repo()
                self.addCleanup(self.repo.close)
                getattr(self, size)(topics)
                code, out = self.check()
                self.assertEqual(self.topic_lines(out), [], out)


    def test_REQ_PRP_001_N1_a_missing_core_topic_is_refused(self):
        self.standard(covered_except("stakeholders"))
        out = self.refused_with("topic stakeholders is not covered: answer it or write N/A: <reason>")
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N2_a_standard_draft_needs_a_topics_section(self):
        self.standard(None)
        out = self.refused_with("missing '## Topics' section: record the proposal interview")
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N11_the_table_needs_the_source_column(self):
        rows = "".join(f"| {name} | the {name} answer |\n" for name in TOPIC_NAMES)
        self.standard("| Topic | Answer |\n| --- | --- |\n" + rows)
        out = self.refused_with("the Topics table needs the header | Topic | Answer | Source |")
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N3_a_placeholder_answer_is_refused(self):
        self.standard(covered_except(replace={"users": ("users", "TBD", "product owner")}))
        out = self.refused_with("topic users has no answer")
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N12_a_placeholder_conditional_answer_is_refused(self):
        self.standard(covered_except(extra=[("risk", "TBD", "product owner")]))
        out = self.refused_with("topic risk has no answer")
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N4_an_na_reason_needs_three_words(self):
        self.standard(covered_except(replace={"priority": ("priority", "N/A: not relevant", "product owner")}))
        out = self.refused_with("topic priority: N/A needs a reason of at least 3 words")
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N5_a_topic_needs_a_source(self):
        self.standard(covered_except(replace={"why": ("why", "the why answer", "")}))
        out = self.refused_with("topic why has no source")
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N6_a_topic_recorded_twice_is_refused(self):
        self.standard(covered_except(extra=[("outcome", "another outcome", "product owner")]))
        out = self.refused_with("topic outcome is recorded twice")
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N7_an_unknown_topic_is_a_warning(self):
        self.standard(covered_except(extra=[("vision", "the vision answer", "product owner")]))
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("  - unknown topic vision", out.splitlines())
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N13_a_second_topics_section_is_refused(self):
        self.standard()
        delta = self.repo.change_dir(self.cid) / "spec.md"
        fenced = "```markdown\n## Topics\n```\n"  # a quoted heading in a fence does not count
        delta.write_text(delta.read_text() + "\n## Topics\n" + covered_except() + "\n" + fenced)
        out = self.refused_with("the change has two '## Topics' sections")
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N13_a_fenced_topics_heading_does_not_count(self):
        self.standard()
        delta = self.repo.change_dir(self.cid) / "spec.md"
        delta.write_text(delta.read_text() + "\n```markdown\n## Topics\n| why | x | y |\n```\n")
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertEqual(self.topic_lines(out), [], out)

    def test_REQ_PRP_001_N8_approve_spec_refuses_an_uncovered_topic(self):
        self.standard(covered_except("scope"))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "spec", "--evidence", "ok")
        self.assertEqual(code, 1, out)
        self.assertIn("spec approval refused", out)
        self.assertIn("topic scope is not covered: answer it or write N/A: <reason>", out)
        self.assertEqual(snapshot(self.repo.root), before)
        text = self.repo.main_file(self.cid).read_text()
        self.assertIn("status: draft", text)
        self.assertNotIn("spec_hash", text)
        self.assertNotIn("| spec |", text)

    def test_REQ_PRP_001_N9_approve_plan_refuses_a_mini_with_an_uncovered_topic(self):
        self.mini(covered_except("scope"))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 1, out)
        self.assertIn("plan approval refused", out)
        self.assertIn("topic scope is not covered: answer it or write N/A: <reason>", out)
        self.assertEqual(snapshot(self.repo.root), before)
        text = self.repo.main_file(self.cid).read_text()
        self.assertIn("status: draft", text)
        self.assertNotIn("| plan |", text)

    def test_REQ_PRP_001_N10_a_hardening_draft_needs_a_topics_section(self):
        self.standard(None, kind="hardening")
        out = self.refused_with("missing '## Topics' section: record the proposal interview")
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_N14_a_change_blocked_from_draft_needs_a_topics_section(self):
        self.standard(None)
        self.repo.ok("advance", "blocked")
        out = self.refused_with("missing '## Topics' section: record the proposal interview")
        self.assertIn("status: blocked", self.repo.main_file(self.cid).read_text())
        self.assertEqual(len(self.topic_lines(out)), 1, out)

    def test_REQ_PRP_001_S3_a_defect_draft_needs_no_topics_section(self):
        self.standard(None, kind="defect")
        self.assertIn("## Defect", self.repo.main_file(self.cid).read_text())
        code, out = self.check()
        self.assertEqual(self.topic_lines(out), [], out)

    def test_REQ_PRP_001_S4_a_spec_approved_change_needs_no_topics_section(self):
        self.standard()
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec ok")
        path = self.repo.main_file(self.cid)
        self.repo.set_topics(self.cid, None)  # approved before this version: no Topics section,
        path.write_text(re.sub(r"^spec_hash: \S+$", "spec_hash: " + sdd.spec_hash(sdd.change_text(path)),
                               path.read_text(), flags=re.M))  # and the lock written without it
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertEqual(self.topic_lines(out), [], out)

LOCK_LINE = ("  - the spec changed since it was approved (Intent, Defect, Scope, Requirements, Known gaps, Topics, "
             "Terms or Stakeholder input): log it under ## Amendments and get the operator's approval (sdd amend)")
TERMS = "| Term | Meaning | Source |\n| --- | --- | --- |\n| lexicon | the project's list of terms | product owner |\n"


def spec_hash_121(text):
    """The spec_hash formula of version 1.2.1, copied: the five locked sections, whitespace-normalized."""
    secs = sdd.sections(re.sub(r"<!--.*?-->", "", text, flags=re.S))
    parts = []
    for name in ("Intent", "Defect", "Scope", "Requirements", "Known gaps"):
        lines = [" ".join(line.split()) for line in secs.get(name, "").splitlines() if line.strip()]
        parts.append(name + "\n" + "\n".join(lines))
    return hashlib.sha256("\n\n".join(parts).encode()).hexdigest()[:12]


def spec_hash_160(text, main=None):
    """The spec_hash formula of version 1.6.0, copied: the five locked sections, then Topics and Terms of the
    main file each only when it holds text."""
    secs = sdd.sections(sdd.strip_comments(text))
    main_secs = sdd.sections(sdd.blank_fences(sdd.strip_comments(main))) if main is not None else {}
    locked = ("Intent", "Defect", "Scope", "Requirements", "Known gaps")
    named = [(name, secs) for name in locked] + [(name, main_secs) for name in ("Topics", "Terms")]
    parts = []
    for name, source in named:
        lines = [" ".join(line.split()) for line in source.get(name, "").splitlines() if line.strip()]
        if lines or name in locked:
            parts.append(name + "\n" + "\n".join(lines))
    return hashlib.sha256("\n\n".join(parts).encode()).hexdigest()[:12]


def intent_hash_160(main):
    """The intent_hash formula of version 1.6.0, copied: Intent, Defect without its Root cause line, Scope,
    then Topics and Terms each only when it holds text."""
    secs = sdd.sections(sdd.strip_comments(main))
    main_secs = sdd.sections(sdd.blank_fences(sdd.strip_comments(main)))
    named = [(name, secs) for name in ("Intent", "Defect", "Scope")] + [(name, main_secs) for name in ("Topics", "Terms")]
    parts = []
    for name, source in named:
        lines = [" ".join(line.split()) for line in source.get(name, "").splitlines() if line.strip()]
        if name == "Defect":
            lines = [line for line in lines
                     if (sdd.DEFECT_FIELD.match(line) or [None, ""])[1].strip().lower() != "root cause"]
        if lines or name in ("Intent", "Defect", "Scope"):
            parts.append(name + "\n" + "\n".join(lines))
    return hashlib.sha256("\n\n".join(parts).encode()).hexdigest()[:12]


class TopicsLockTests(TopicsBase):
    """REQ-PRP-002: Topics and Terms are locked with the spec."""

    def approved(self, terms=None):
        self.standard()
        path = self.repo.main_file(self.cid)
        if terms:
            path.write_text(path.read_text().replace("## Open questions\n", "## Terms\n" + terms + "\n## Open questions\n", 1))
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec ok")
        return path

    def edit(self, path, old, new):
        text = path.read_text()
        self.assertEqual(text.count(old), 1, old)
        path.write_text(text.replace(old, new))

    def as_121(self, path):
        """The change as 1.2.1 left it: no Topics section, its lock written with the 1.2.1 formula."""
        self.repo.set_topics(self.cid, None)
        text = path.read_text()
        path.write_text(re.sub(r"^spec_hash: \S+$", "spec_hash: " + spec_hash_121(sdd.change_text(path)), text,
                               flags=re.M))

    def lock_lines(self, out):
        return [line for line in out.splitlines() if "the spec changed since it was approved" in line]

    def refused_as_edited(self, status):
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertEqual(self.lock_lines(out), [LOCK_LINE], out)
        self.assertIn(f"status: {status}", self.repo.main_file(self.cid).read_text())

    def test_REQ_PRP_002_S1_S2_topics_and_terms_edits_are_spec_changes(self):
        with self.subTest("REQ-PRP-002.S1"):
            path = self.approved()
            self.edit(path, "| priority | the priority answer |", "| priority | another priority |")
            self.refused_as_edited("spec-approved")
        with self.subTest("REQ-PRP-002.S2"):
            self.repo = Repo()
            self.addCleanup(self.repo.close)
            path = self.approved(TERMS)
            self.edit(path, "the project's list of terms", "the project's glossary")
            self.refused_as_edited("spec-approved")

    def test_REQ_PRP_002_N1_a_planned_mini_topics_row_added_is_a_spec_change(self):
        self.mini()
        self.repo.ok("approve", "plan", "--evidence", "Operator: plan ok")
        path = self.repo.main_file(self.cid)
        self.edit(path, "| stakeholders | the stakeholders answer | product owner |\n",
                  "| stakeholders | the stakeholders answer | product owner |\n| risk | a risk | product owner |\n")
        self.refused_as_edited("planned")

    def test_REQ_PRP_002_S3_a_121_lock_without_topics_or_terms_holds(self):
        path = self.approved()
        self.as_121(path)
        code, out = self.check()
        self.assertEqual(self.lock_lines(out), [], out)
        self.assertEqual(code, 0, out)

    def test_REQ_PRP_002_B2_a_comment_only_terms_heading_keeps_a_121_lock(self):
        path = self.approved()
        self.as_121(path)
        self.edit(path, "## Open questions\n", "## Terms\n<!-- the change's terms, none yet -->\n\n## Open questions\n")
        code, out = self.check()
        self.assertEqual(self.lock_lines(out), [], out)
        self.assertEqual(code, 0, out)

    def test_REQ_PRP_002_B1_spacing_inside_a_topics_row_keeps_the_lock(self):
        path = self.approved()
        self.edit(path, "| priority | the priority answer | product owner |",
                  "|  priority  |   the  priority   answer | product   owner  |")
        code, out = self.check()
        self.assertEqual(self.lock_lines(out), [], out)
        self.assertEqual(code, 0, out)

    def test_REQ_PRP_002_B3_a_160_spec_lock_without_stakeholder_input_holds(self):
        path = self.approved(TERMS)
        text = path.read_text()
        self.assertNotIn("## Stakeholder input", text)
        path.write_text(re.sub(r"^spec_hash: \S+$", "spec_hash: " + spec_hash_160(sdd.change_text(path), text),
                               text, flags=re.M))  # the lock as 1.6.0 wrote it
        code, out = self.check()
        self.assertEqual(self.lock_lines(out), [], out)
        self.assertEqual(code, 0, out)
        self.assertIn("status: spec-approved", path.read_text())


# ---------------------------------------------------------------- the lexicon (REQ-LEX-001 to REQ-LEX-003)

LEXICON = "# Lexicon\n\n## Terms\n| Term | Meaning | Source |\n| --- | --- | --- |\n"  # the 5 lines init writes


class LexiconInitTests(Base):
    """REQ-LEX-001: init creates specs/lexicon.md."""

    def lexicon(self):
        return self.repo.root / "specs" / "lexicon.md"

    def test_REQ_LEX_001_S1_init_writes_the_lexicon_and_names_it(self):
        code, out = self.repo.run("init", "--assurance", "internal")
        self.assertEqual(code, 0, out)
        self.assertTrue(self.lexicon().is_file(), "init wrote no specs/lexicon.md")
        self.assertEqual(self.lexicon().read_bytes(), LEXICON.encode())
        self.assertIn("created specs/lexicon.md", out.splitlines())

    def as_121(self):
        """A project initialized by 1.2.1: no lexicon. Returns the constitution's bytes."""
        self.repo.ok("init", "--assurance", "internal")
        self.lexicon().unlink()
        return (self.repo.root / "specs" / "constitution.md").read_bytes()

    def test_REQ_LEX_001_S2_init_force_creates_a_missing_lexicon(self):
        constitution = self.as_121()
        code, out = self.repo.run("init", "--assurance", "internal", "--force")
        self.assertEqual(code, 0, out)
        self.assertTrue(self.lexicon().is_file(), "init --force wrote no specs/lexicon.md")
        self.assertEqual(self.lexicon().read_bytes(), LEXICON.encode())
        self.assertEqual((self.repo.root / "specs" / "constitution.md").read_bytes(), constitution)

    def test_REQ_LEX_001_N1_init_force_leaves_an_existing_lexicon(self):
        self.repo.ok("init", "--assurance", "internal")
        kept = LEXICON + "| cart | the items a customer will buy | product owner |\n"
        self.lexicon().write_text(kept)
        code, out = self.repo.run("init", "--assurance", "internal", "--force")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.lexicon().read_bytes(), kept.encode())
        self.assertNotIn("created specs/lexicon.md", out)

    def test_REQ_LEX_001_B1_init_force_leaves_an_empty_lexicon_empty(self):
        self.repo.ok("init", "--assurance", "internal")
        self.lexicon().write_text("")
        code, out = self.repo.run("init", "--assurance", "internal", "--force")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.lexicon().read_bytes(), b"")

    def test_REQ_LEX_001_N2_plain_init_is_refused_with_the_lexicon_named(self):
        self.as_121()
        code, out = self.repo.run("init", "--assurance", "internal")
        self.assertEqual(code, 1, out)
        self.assertIn("error: already initialized (specs/constitution.md exists); use --force to refresh the "
                      "folders, AGENTS.md/CLAUDE.md and a missing specs/lexicon.md only", out.splitlines())
        self.assertFalse(self.lexicon().exists())

    def test_REQ_LEX_001_N3_init_force_refuses_a_lexicon_folder_and_writes_nothing(self):
        self.as_121()
        self.lexicon().mkdir()
        (self.repo.root / "AGENTS.md").unlink()  # init --force would write it again
        before = snapshot(self.repo.root)
        code, out = self.repo.run("init", "--assurance", "internal", "--force")
        self.assertEqual(code, 1, out)
        self.assertIn("error: specs/lexicon.md is not a file", out.splitlines())
        self.assertEqual(snapshot(self.repo.root), before, "init wrote a file")
        self.assertTrue(self.lexicon().is_dir())


def terms_table(*rows, header="| Term | Meaning | Source |"):
    """A Terms table body: the header, its separator and one line per (term, meaning, source) row."""
    return header + "\n| --- | --- | --- |\n" + "".join("| " + " | ".join(row) + " |\n" for row in rows)


CART = ("cart", "a list", "docs/glossary.md")


class TermsBase(TopicsBase):
    """A change 0001-x with a Terms table of the test's choosing, and helpers for specs/lexicon.md."""

    def fresh(self):
        """A new empty repository, for the next case of a multi-scenario test."""
        self.repo = Repo()
        self.addCleanup(self.repo.close)

    def lexicon(self):
        return self.repo.root / "specs" / "lexicon.md"

    def write_lexicon(self, *rows, text=None):
        """Write specs/lexicon.md: the given text, or the skeleton init writes with the rows."""
        self.lexicon().write_text(text if text is not None else LEXICON + "".join(
            "| " + " | ".join(row) + " |\n" for row in rows))

    def set_terms(self, cid, body, path=None):
        """Add a `## Terms` section holding `body` right after the Topics section of the main file (or `path`)."""
        path = path or self.repo.main_file(cid)
        text = path.read_text()
        pattern = re.compile(r"(^## Topics\n.*?)(?=^## )", re.S | re.M)
        assert pattern.search(text), f"section Topics missing in {path.name}"
        path.write_text(pattern.sub(lambda m: m.group(1) + "## Terms\n" + body + "\n", text, count=1))

    def term_errors(self, out):
        return [line for line in out.splitlines() if line.startswith("  - ") and ("term" in line.lower()
                                                                                   or "lexicon" in line)]


    def verified(self, terms=None, status="verified"):
        """A mini change 0001-x taken to `status` (verifying or verified), whose Terms section holds `terms`."""
        self.init()
        cid = self.new("x")
        self.repo.fill(cid, design_and_tasks=DONE_TASKS)
        self.repo.write("tests/test_x.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        if terms is not None:
            self.set_terms(cid, terms)
        self.repo.ok("approve", "plan", "--evidence", "ok")
        for step in ("implementing", "verifying", "verified")[:2 if status == "verifying" else 3]:
            self.repo.ok("advance", step)
        return cid

    def check_verify(self):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(snapshot(self.repo.root), before, "check changed a file")
        return code, out


class TermsCheckTests(TermsBase):
    """REQ-LEX-002: check reads the Terms table of the main change file and the lexicon."""

    def test_REQ_LEX_002_S1_S2_B1_B2_valid_terms_no_terms_and_an_unused_lexicon_give_no_term_error(self):
        cases = {
            "REQ-LEX-002.S1": (terms_table(("topic", "one subject the proposal interview covers", "product owner")),
                               None),
            "REQ-LEX-002.S2": (None, None),
            "REQ-LEX-002.B1": (terms_table(("basket", "the items a customer will buy", "product owner")), "absent"),
            "REQ-LEX-002.B2": (None, "# Lexicon\n\nNo table yet.\n"),
        }
        for number, (terms, lexicon) in cases.items():
            with self.subTest(number):
                self.fresh()
                self.mini()
                if terms is not None:
                    self.set_terms(self.cid, terms)
                if lexicon == "absent":
                    self.lexicon().unlink()
                elif lexicon is not None:
                    self.write_lexicon(text=lexicon)
                code, out = self.check()
                self.assertEqual(self.term_errors(out), [], out)
                self.assertEqual(code, 0, out)

    def refused_for_term(self, rows, error, header="| Term | Meaning | Source |"):
        """A mini draft with the Terms rows is refused with `error` and that error only among term errors."""
        self.mini()
        self.set_terms(self.cid, terms_table(*rows, header=header))
        out = self.refused_with(error)
        self.assertEqual(self.term_errors(out), [f"  - {error}"], out)
        return out

    def test_REQ_LEX_002_N1_a_term_with_no_meaning_is_refused(self):
        self.refused_for_term([("basket", "", "product owner")], "term basket has no meaning")

    def test_REQ_LEX_002_N2_a_term_with_a_placeholder_source_is_refused(self):
        self.refused_for_term([("basket", "the items a customer will buy", "TBD")], "term basket has no source")

    def test_REQ_LEX_002_N3_a_term_listed_twice_is_refused_as_first_written(self):
        self.refused_for_term([("Basket", "the items a customer will buy", "product owner"),
                               ("basket", "a container", "product owner")], "term Basket is listed twice")

    def test_REQ_LEX_002_N4_a_terms_row_with_no_term_is_refused(self):
        self.refused_for_term([("", "the items a customer will buy", "product owner")], "a Terms row has no term")

    def test_REQ_LEX_002_N8_a_terms_table_with_the_wrong_header_is_refused(self):
        self.refused_for_term([("basket", "the items a customer will buy", "product owner")],
                              "the Terms table needs the header | Term | Meaning | Source |",
                              header="| Term | Definition | Source |")

    def test_REQ_LEX_002_N9_a_second_terms_section_is_refused(self):
        self.standard()
        basket = terms_table(("basket", "the items a customer will buy", "product owner"))
        self.set_terms(self.cid, basket)
        delta = self.repo.change_dir(self.cid) / "spec.md"
        delta.write_text(delta.read_text().rstrip("\n") + "\n\n## Terms\n" + basket)
        out = self.refused_with("the change has two '## Terms' sections")
        self.assertEqual(self.term_errors(out), ["  - the change has two '## Terms' sections"], out)

    def refused_for_lexicon(self, lexicon, error):
        """A mini draft with a valid term is refused with the lexicon's `error` only; the lexicon is unchanged
        (check() compares every file)."""
        self.mini()
        self.set_terms(self.cid, terms_table(("basket", "the items a customer will buy", "product owner")))
        self.lexicon().write_bytes(lexicon)
        out = self.refused_with(error)
        self.assertEqual(self.term_errors(out), [f"  - {error}"], out)
        self.assertEqual(self.lexicon().read_bytes(), lexicon)
        return out

    def test_REQ_LEX_002_N5_a_lexicon_with_no_terms_table_is_refused(self):
        self.refused_for_lexicon(b"# Lexicon\n\nNo table yet.\n",
                                 "specs/lexicon.md is not a valid lexicon: no Terms table")

    def test_REQ_LEX_002_N6_a_lexicon_row_with_a_placeholder_source_is_named(self):
        self.refused_for_lexicon((LEXICON + "| cart | a list | TBD |\n").encode(),
                                 "specs/lexicon.md: term cart has no source")

    def test_REQ_LEX_002_N10_a_lexicon_listing_a_term_twice_is_named(self):
        self.refused_for_lexicon((LEXICON + "| cart | a list | docs/glossary.md |\n"
                                  "| Cart | a basket | docs/glossary.md |\n").encode(),
                                 "specs/lexicon.md: term cart is listed twice")

    def test_REQ_LEX_002_N7_an_unreadable_lexicon_is_named_with_no_traceback(self):
        self.mini()
        self.set_terms(self.cid, terms_table(("basket", "the items a customer will buy", "product owner")))
        lexicon = LEXICON.encode() + b"| caf\xe9 | a list | docs/glossary.md |\n"
        self.lexicon().write_bytes(lexicon)
        try:
            code, out = self.check()
        except UnicodeDecodeError as exc:
            self.fail(f"check raised {exc!r}")
        self.assertEqual(code, 1, out)
        lines = [line for line in out.splitlines() if line.startswith("  - specs/lexicon.md")]
        self.assertEqual(len(lines), 1, out)
        self.assertNotIn("Traceback", out)
        self.assertEqual(self.lexicon().read_bytes(), lexicon)

    def cart_lines(self, row):
        """Check a mini draft with the Terms row `row` against a lexicon holding CART: (code, the cart lines)."""
        self.mini()
        self.set_terms(self.cid, terms_table(row))
        self.write_lexicon(CART)
        code, out = self.check()
        return code, out, [line for line in out.splitlines() if "cart" in line.lower()]

    def test_REQ_LEX_002_N11_a_term_whose_meaning_differs_is_warned(self):
        code, out, lines = self.cart_lines(("cart", "the items a customer will buy", "product owner"))
        self.assertEqual(code, 0, out)
        self.assertEqual(lines, ["  - term cart changes the lexicon's entry"], out)
        self.assertIn("warnings (1):", out)

    def test_REQ_LEX_002_N12_a_term_whose_source_alone_differs_is_warned(self):
        code, out, lines = self.cart_lines(("cart", "a list", "product owner"))
        self.assertEqual(code, 0, out)
        self.assertEqual(lines, ["  - term cart changes the lexicon's entry"], out)

    def test_REQ_LEX_002_B3_a_spacing_only_difference_is_not_warned(self):
        code, out, lines = self.cart_lines(("Cart", "a  list", "docs/glossary.md"))
        self.assertEqual(code, 0, out)
        self.assertEqual(lines, [], out)

    def test_REQ_LEX_002_S4_a_verified_change_is_not_warned_about_a_changed_term(self):
        self.verified(terms_table(("cart", "the items a customer will buy", "product owner")))
        self.write_lexicon(CART)
        code, out = self.check_verify()
        self.assertEqual(code, 0, out)
        self.assertEqual([line for line in out.splitlines() if "cart" in line.lower()], [], out)

    def test_REQ_LEX_002_S3_a_verifying_change_still_refuses_a_placeholder_source(self):
        self.verified(terms_table(("basket", "the items a customer will buy", "product owner")), "verifying")
        path = self.repo.main_file(self.cid)
        text = path.read_text().replace("| basket | the items a customer will buy | product owner |",
                                        "| basket | the items a customer will buy | TBD |")
        path.write_text(text)  # the lock follows the edit, so only the term is wrong
        path.write_text(re.sub(r"^spec_hash: \S+$", "spec_hash: " + sdd.spec_hash(sdd.change_text(path), text),
                               text, flags=re.M))
        code, out = self.check_verify()
        self.assertEqual(code, 1, out)
        self.assertIn("  - term basket has no source", out.splitlines())
        self.assertEqual(self.term_errors(out), ["  - term basket has no source"], out)
        self.assertIn("status: verifying", path.read_text())


BASKET = ("basket", "the items a customer will buy", "product owner")


class LexiconArchiveTests(TermsBase):
    """REQ-LEX-003: archive merges the change's terms into specs/lexicon.md."""

    def rows(self):
        """The term cells of the lexicon's Terms table, in order."""
        body = sdd.sections(self.lexicon().read_text())["Terms"]
        return [row[0] for row in sdd.read_table(body, sdd.TERM_HEADER)]

    def archive(self):
        code, out = self.repo.run("archive")
        self.assertEqual(code, 0, out)
        self.assertTrue((self.repo.root / "specs" / "archive" / self.cid).is_dir(), out)
        return out

    def lexicon_lines(self, out):
        return [line for line in out.splitlines() if line.startswith("specs/lexicon.md")]

    def test_REQ_LEX_003_S1_B2_new_terms_are_appended_in_the_change_order(self):
        with self.subTest("REQ-LEX-003.S1"):
            self.verified(terms_table(BASKET))
            self.write_lexicon(CART)
            out = self.archive()
            self.assertEqual(self.rows(), ["cart", "basket"])
            self.assertEqual(self.lexicon_lines(out), ["specs/lexicon.md: added basket"], out)
        with self.subTest("REQ-LEX-003.B2"):
            self.fresh()
            self.verified(terms_table(*[(name, f"the {name} meaning", "product owner") for name in "abc"]))
            out = self.archive()
            self.assertEqual(self.rows(), ["a", "b", "c"])
            self.assertEqual(self.lexicon_lines(out), ["specs/lexicon.md: added a, b, c"], out)

    def test_REQ_LEX_003_S4_archive_creates_a_missing_lexicon(self):
        self.verified(terms_table(BASKET))
        self.lexicon().unlink()
        out = self.archive()
        self.assertTrue(self.lexicon().is_file(), "archive wrote no specs/lexicon.md")
        self.assertEqual(self.lexicon().read_text(), LEXICON + "| basket | the items a customer will buy | product owner |\n")
        self.assertEqual(self.lexicon_lines(out), ["specs/lexicon.md: added basket"], out)

    def test_REQ_LEX_003_S2_S5_a_changed_term_is_replaced_in_place(self):
        new_cart = ("Cart", "the items a customer will buy", "product owner")
        tax = ("tax", "a levy", "docs/glossary.md")
        with self.subTest("REQ-LEX-003.S2"):
            self.verified(terms_table(new_cart))
            self.write_lexicon(CART, tax)
            out = self.archive()
            self.assertEqual(self.lexicon().read_text(), LEXICON + "| Cart | the items a customer will buy | product owner |\n"
                             "| tax | a levy | docs/glossary.md |\n")
            self.assertEqual(self.lexicon_lines(out), ["specs/lexicon.md: changed Cart"], out)
        with self.subTest("REQ-LEX-003.S5"):
            self.fresh()
            self.verified(terms_table(BASKET, new_cart))
            self.write_lexicon(CART, tax)
            out = self.archive()
            self.assertEqual(self.rows(), ["Cart", "tax", "basket"])
            self.assertEqual(self.lexicon_lines(out), ["specs/lexicon.md: added basket; changed Cart"], out)

    def test_REQ_LEX_003_N1_an_invalid_lexicon_refuses_archive_and_moves_nothing(self):
        self.verified(terms_table(BASKET))
        self.write_lexicon(text="# Lexicon\n\nNo table yet.\n")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("archive")
        self.assertEqual(code, 1, out)
        self.assertIn("error: archive refused: the verify check fails", out.splitlines())
        self.assertIn("  - specs/lexicon.md is not a valid lexicon: no Terms table", out.splitlines())
        self.assertEqual(snapshot(self.repo.root), before, "archive changed a file")
        self.assertTrue((self.repo.root / "specs" / "changes" / self.cid).is_dir())
        self.assertFalse((self.repo.root / "specs" / "capabilities" / "duration").exists())

    def test_REQ_LEX_003_S3_B3_a_same_meaning_term_leaves_the_lexicon_byte_for_byte(self):
        cases = {"REQ-LEX-003.S3": CART, "REQ-LEX-003.B3": ("Cart", "a  list", "docs/glossary.md")}
        for number, row in cases.items():
            with self.subTest(number):
                self.fresh()
                self.verified(terms_table(row))
                self.write_lexicon(CART)
                before = self.lexicon().read_bytes()
                out = self.archive()
                self.assertEqual(self.lexicon().read_bytes(), before)
                self.assertEqual(self.lexicon_lines(out), [], out)
                self.assertNotIn("cart", out.lower())

    def test_REQ_LEX_003_B1_B5_a_change_with_no_terms_writes_and_creates_no_lexicon(self):
        with self.subTest("REQ-LEX-003.B1"):
            self.verified()
            self.write_lexicon(CART)
            before = self.lexicon().read_bytes()
            out = self.archive()
            self.assertEqual(self.lexicon().read_bytes(), before)
            self.assertEqual(self.lexicon_lines(out), [], out)
        with self.subTest("REQ-LEX-003.B5"):
            self.fresh()
            self.verified()
            self.lexicon().unlink()
            out = self.archive()
            self.assertFalse(self.lexicon().exists(), out)
            self.assertEqual(self.lexicon_lines(out), [], out)

    def test_REQ_LEX_003_B4_archive_keeps_every_other_line_and_crlf_endings(self):
        self.verified(terms_table(BASKET))
        head = (b"# Lexicon\r\n\r\nThe project's terms.\r\n\r\n## Terms\r\n| Term | Meaning | Source |\r\n"
                b"| --- | --- | --- |\r\n| cart | a list | docs/glossary.md |\r\n")
        tail = b"\r\n## Notes\r\nKept as is.\r\n"
        self.lexicon().write_bytes(head + tail)
        out = self.archive()
        self.assertEqual(self.lexicon().read_bytes(),
                         head + b"| basket | the items a customer will buy | product owner |\r\n" + tail)
        self.assertEqual(self.lexicon_lines(out), ["specs/lexicon.md: added basket"], out)


VISION_NOTE = "the constitution has no vision: ask the operator for the vision, or record 'declined'"
DOMAIN_NOTE = "the constitution has no domain: ask the operator for the domain and its sources, or record 'declined'"


def constitution_sections(path, **bodies):
    """Replace the body of each named `## ` section of the constitution; None removes the section."""
    text = Path(path).read_text()
    for name, body in bodies.items():
        pattern = re.compile(rf"^## {re.escape(name)}\n.*?(?=^## |\Z)", re.S | re.M)
        assert pattern.search(text), f"section {name} missing"
        new = "" if body is None else f"## {name}\n{body}\n\n"
        text = pattern.sub(lambda m: new, text, count=1)
    Path(path).write_text(text)


class ConstitutionVisionTests(DesignBase):
    """REQ-APR-004: the constitution names the vision and the domain."""

    @property
    def c(self):
        return self.repo.root / "specs/constitution.md"

    def rows(self):
        return [line for line in self.c.read_text().splitlines() if line.startswith("| constitution")]

    def approved(self, **bodies):
        self.init(declined=False)
        constitution_sections(self.c, **bodies)
        code, out = self.repo.run("approve", "constitution", "--evidence", "ok")
        self.assertEqual(code, 0, out)
        self.assertEqual(len(self.rows()), 1, self.c.read_text())
        self.assertIn("fingerprint", self.rows()[0])
        self.assertIn("approved: yes", self.c.read_text())

    def refused(self, error, **bodies):
        self.init(declined=False)
        constitution_sections(self.c, **bodies)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "constitution", "--evidence", "ok")
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {error}", out.splitlines())
        self.assertEqual(self.rows(), [])
        self.assertEqual(snapshot(self.repo.root), before, "the refusal changed a file")

    def test_REQ_APR_004_S1_init_writes_vision_and_domain_headings(self):
        code, out = self.repo.run("init", "--assurance", "internal")
        self.assertEqual(code, 0, out)
        lines = self.c.read_text().splitlines()
        self.assertIn("## Vision", lines)
        self.assertIn("## Domain", lines)
        self.assertIn("approved: no", lines)

    def test_REQ_APR_004_S2_S4_B2_B3_B4_valid_forms_are_approved(self):
        cases = {
            "REQ-APR-004.S2": dict(Vision="A spec-first helper for agent teams", Domain="- Source: the SDD method docs"),
            "REQ-APR-004.S4": dict(Vision="declined", Domain="declined"),
            "REQ-APR-004.S4 case and period": dict(Vision="declined", Domain="<!-- The domain. -->\nDeclined."),
            "REQ-APR-004.B2": dict(Vision="A helper", Domain="Specs and changes.\n- Source: the SDD method docs\n"
                                                    "- Source: the operator"),
            "REQ-APR-004.B3": dict(Vision="A helper", Domain="* source: the SDD method docs"),
            "REQ-APR-004.B4": dict(Vision="<!-- What the project is for. -->\nDeclined.",
                       Domain="- Source: the SDD method docs"),
        }
        for sid, bodies in cases.items():
            with self.subTest(sid):
                self.fresh_repo()
                self.approved(**bodies)

    def test_REQ_APR_004_S4_sdd_py_uses_no_python_39_string_methods(self):
        # constitution rule 2 (Python 3.8+): is_declined once used str.removesuffix, which 3.8 lacks
        source = SCRIPT.read_text()
        for name in ("removeprefix", "removesuffix"):
            self.assertIsNone(re.search(r"\." + name + r"\(", source), name + " is Python 3.9+")

    def fresh_repo(self):
        self.repo = Repo()
        self.addCleanup(self.repo.close)

    def test_REQ_APR_004_N1_refuse_an_empty_vision(self):
        self.refused("the constitution's Vision is empty",
                     Vision="<!-- What the project is for. -->", Domain="- Source: the SDD method docs")

    def test_REQ_APR_004_N2_refuse_a_domain_without_a_source_line(self):
        self.refused("the constitution's Domain names no source",
                     Vision="A helper", Domain="Specs, changes and approvals.")

    def test_REQ_APR_004_B1_refuse_a_source_line_with_nothing_after_it(self):
        self.refused("the constitution's Domain names no source", Vision="A helper", Domain="- Source:   ")

    def test_REQ_APR_004_S3_a_121_constitution_with_neither_heading_is_reapproved(self):
        self.init(declined=False)
        constitution_sections(self.c, Vision=None, Domain=None)  # as written by 1.2.1
        self.repo.ok("approve", "constitution", "--evidence", "first")
        text = self.c.read_text()
        self.c.write_text(text.replace("## Project rules", "## Project rules\n10. Anything goes.", 1))
        code, out = self.repo.run("approve", "constitution", "--evidence", "ok")
        self.assertEqual(code, 0, out)
        self.assertTrue(any(r.startswith("| constitution (re-approval) |") for r in self.rows()), self.rows())

    def test_REQ_APR_004_S5_a_vision_with_no_domain_heading_is_approved(self):
        self.approved(Vision="A spec-first helper for agent teams", Domain=None)

    def status_notes(self):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("status")
        self.assertEqual(code, 0, out)
        self.assertEqual(snapshot(self.repo.root), before, "status changed a file")
        return [n for n in (VISION_NOTE, DOMAIN_NOTE) if n in out], out

    def test_REQ_APR_004_S9_status_prints_both_notes_after_init(self):
        self.init(declined=False)
        json_before = json.loads(self.repo.ok("status", "--json"))
        notes, out = self.status_notes()
        self.assertEqual(notes, [VISION_NOTE, DOMAIN_NOTE], out)
        self.assertNotIn(VISION_NOTE, json.dumps(json_before))
        self.assertNotIn(DOMAIN_NOTE, json.dumps(json_before))

    def test_REQ_APR_004_S6_status_prints_both_notes_for_an_older_constitution(self):
        self.approved(Vision=None, Domain=None)
        notes, out = self.status_notes()
        self.assertEqual(notes, [VISION_NOTE, DOMAIN_NOTE], out)

    def test_REQ_APR_004_S8_status_prints_no_note_when_both_read_declined(self):
        self.approved(Vision="declined", Domain="Declined.")
        notes, out = self.status_notes()
        self.assertEqual(notes, [], out)

    def check(self, *args):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", *args)
        self.assertEqual(snapshot(self.repo.root), before, "check changed a file")
        return code, out

    def test_REQ_APR_004_S7_check_warns_with_the_domain_note_only(self):
        self.approved(Vision="A spec-first helper for agent teams", Domain=None)
        cid = self.new()
        self.repo.fill(cid)
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn(f"  - {DOMAIN_NOTE}", out.splitlines())
        self.assertNotIn(VISION_NOTE, out)
        data = json.loads(self.check("--json")[1])
        self.assertIn(DOMAIN_NOTE, data["warnings"])
        self.assertTrue(data["ok"])
        # FM30: no active change in a project with a UI
        self.fresh_repo()
        self.set_up_ui()
        self.repo.ok("approve", "design", "--evidence", "ok")
        constitution_sections(self.c, Vision="A helper", Domain=None)
        self.repo.ok("approve", "constitution", "--evidence", "ok")
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn(f"  - {DOMAIN_NOTE}", out.splitlines())
        self.assertNotIn(VISION_NOTE, out)
        data = json.loads(self.check("--json")[1])
        self.assertEqual(data["warnings"], [DOMAIN_NOTE])
        self.assertTrue(data["ok"])


UI_ERROR = "the constitution's UI section must be empty or 'declined'"
UI_DECLINED_LINE = "ui: declined in the constitution (screens are not built from the UI standard)"


class ConstitutionUiTests(DesignBase):
    """REQ-UIK-007 and REQ-UIK-008: the constitution's UI section records the operator's opt-out."""

    @property
    def c(self):
        return self.repo.root / "specs/constitution.md"

    def rows(self):
        return [line for line in self.c.read_text().splitlines() if line.startswith("| constitution")]

    def ui_comment(self):
        return re.search(r"^## UI\n(<!--.*?-->)", self.c.read_text(), re.S | re.M).group(1)

    def write_constitution(self, extra="", ui=True):
        """The S2 constitution: a Vision, a Domain Source line and the template's UI comment, then `extra`;
        ui=False removes the UI heading."""
        self.init(declined=False)
        bodies = dict(Vision="A helper", Domain="- Source: the SDD method docs")
        if ui:
            bodies["UI"] = self.ui_comment() + extra
        else:
            bodies["UI"] = None
        constitution_sections(self.c, **bodies)

    def approved(self, extra="", ui=True):
        self.write_constitution(extra, ui)
        self.repo.ok("approve", "constitution", "--evidence", "ok")

    def set_ui(self, text):
        comment = self.ui_comment()
        constitution_sections(self.c, UI=comment + text)

    def fresh_repo(self):
        self.repo = Repo()
        self.addCleanup(self.repo.close)

    def test_REQ_UIK_007_S1_init_writes_an_empty_ui_section_after_the_domain(self):
        code, out = self.repo.run("init", "--assurance", "internal")
        self.assertEqual(code, 0, out)
        text = self.c.read_text()
        lines = text.splitlines()
        self.assertIn("## UI", lines)
        self.assertLess(lines.index("## Domain"), lines.index("## UI"))
        self.assertLess(lines.index("## UI"), lines.index("## Assurance level: `internal`"))
        body = sdd.constitution_parts(text)["UI"]
        self.assertEqual(body.strip(), "")
        self.assertIn("approved: no", lines)


    def test_REQ_UIK_007_S2_S3_B1_B2_an_empty_or_declined_ui_section_is_approved(self):
        """REQ-UIK-007.S2, REQ-UIK-007.S3, REQ-UIK-007.B1 and REQ-UIK-007.B2."""
        cases = {
            "REQ-UIK-007.S2 only the template comment": "",
            "REQ-UIK-007.S3 declined": "\ndeclined",
            "REQ-UIK-007.B1 Declined. under the comment": "\nDeclined.",
            "REQ-UIK-007.B2 a blank line and a comment": "\n\n",
        }
        for name, extra in cases.items():
            with self.subTest(name):
                self.fresh_repo()
                self.write_constitution(extra)
                code, out = self.repo.run("approve", "constitution", "--evidence", "ok")
                self.assertEqual(code, 0, out)
                self.assertEqual(len(self.rows()), 1, self.c.read_text())
                self.assertIn("fingerprint", self.rows()[0])
                self.assertIn("approved: yes", self.c.read_text())


    def refused(self, extra):
        self.write_constitution(extra)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "constitution", "--evidence", "ok")
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {UI_ERROR}", out.splitlines())
        self.assertEqual(self.rows(), [])
        self.assertEqual(snapshot(self.repo.root), before, "the refusal changed a file")
        self.assertIn("approved: no", self.c.read_text())

    def test_REQ_UIK_007_N1_other_text_in_the_ui_section_is_refused_and_nothing_changes(self):
        self.refused("\nwe use our own components")


    def test_REQ_UIK_007_N2_a_reason_after_declined_is_refused(self):
        self.refused("\ndeclined: we use our own components")

    def test_REQ_UIK_007_S4_a_constitution_without_the_ui_heading_is_reapproved(self):
        self.approved(ui=False)  # as approved by 1.5.0
        self.assertNotIn("## UI", self.c.read_text())
        text = self.c.read_text()
        self.c.write_text(text.replace("## Project rules", "## Project rules\n10. Anything goes.", 1))
        code, out = self.repo.run("approve", "constitution", "--evidence", "ok")
        self.assertEqual(code, 0, out)
        self.assertTrue(any(r.startswith("| constitution (re-approval) |") for r in self.rows()), self.rows())

    def mini_ready(self, slug="demo"):
        self.repo.ok("new", slug, "--title", "Demo", "--capability", "duration=DUR")
        cid = sorted(p.name for p in (self.repo.root / "specs/changes").iterdir() if p.is_dir())[-1]
        self.repo.fill(cid)
        return self.repo.main_file(cid)

    def test_REQ_UIK_007_N3_an_edited_ui_section_is_a_constitution_change(self):
        self.approved()
        spec = self.mini_ready()
        self.set_ui("\ndeclined")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "plan", "--evidence", "ok")
        self.assertEqual(code, 1, out)
        self.assertIn("the constitution changed since approval", out)
        self.assertNotIn("Traceback", out)
        self.assertEqual(snapshot(self.repo.root), before)
        text = spec.read_text()
        self.assertEqual(re.search(r"^status: (\S+)", text, re.M).group(1), "draft")
        self.assertNotIn("| plan |", text)


    def status(self, *args):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("status", *args)
        self.assertEqual(code, 0, out)
        self.assertEqual(snapshot(self.repo.root), before, "status changed a file")
        return out

    def test_REQ_UIK_008_S1_status_prints_the_declined_line(self):
        self.approved("\ndeclined")
        out = self.status()
        self.assertEqual(out.splitlines().count(UI_DECLINED_LINE), 1, out)


    def assert_no_ui_mention(self, out):
        """No line mentions the UI choice or the UI, in any case ("ui:", "UI: ...", "the UI standard")."""
        for text in (UI_DECLINED_LINE, "declined in the constitution", UI_ERROR):
            self.assertNotIn(text, out)
        mentions = [line for line in out.splitlines()
                    if re.search(r"\bui\b|user interface", line, re.I)]
        self.assertEqual(mentions, [], out)

    def test_REQ_UIK_008_S3_S4_status_says_nothing_about_a_missing_or_empty_ui_section(self):
        """REQ-UIK-008.S3 and REQ-UIK-008.S4."""
        with self.subTest("REQ-UIK-008.S3"):
            self.approved(ui=False)  # an approved constitution with no UI heading
            out = self.status()
            self.assert_no_ui_mention(out)  # no "ui:" line and no note about the UI
            self.assertNotIn("UI", out)
        with self.subTest("REQ-UIK-008.S4"):
            self.fresh_repo()  # a project just initialized
            self.init(declined=False)
            out = self.status()
            self.assert_no_ui_mention(out)  # no "ui:" line and no note about the UI
            self.assertNotIn("UI", out)

    def check_run(self, *args):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", *args)
        self.assertEqual(snapshot(self.repo.root), before, "check changed a file")
        return code, out

    def check_mini(self, extra="", ui=True):
        """check on an approved constitution (UI body `extra`, or no UI heading) and an active mini draft."""
        self.fresh_repo()
        self.approved(extra, ui)
        self.repo.fill(self.new())
        code, out = self.check_run()
        code_json, raw = self.check_run("--json")
        return code, out, json.loads(raw)

    def test_REQ_UIK_008_S2_S5_check_never_reports_the_ui_choice(self):
        """REQ-UIK-008.S2 and REQ-UIK-008.S5; the baseline is the same repository without the UI heading."""
        _, base_out, base = self.check_mini(ui=False)
        self.assert_no_ui_mention(base_out)
        for name, extra in (("REQ-UIK-008.S2 empty", ""), ("REQ-UIK-008.S5 declined", "\ndeclined")):
            with self.subTest(name):
                code, out, data = self.check_mini(extra)
                self.assertEqual(code, 0, out)
                self.assert_no_ui_mention(out)
                self.assertTrue(data["ok"])
                self.assertEqual(data["warnings"], base["warnings"])  # no warning added
                self.assertEqual(out, base_out)  # line for line the output without the UI heading

    def test_REQ_UIK_008_N1_status_json_is_unchanged_by_the_ui_section(self):
        data = {}
        for name, extra in (("empty", ""), ("declined", "\ndeclined")):
            self.fresh_repo()
            self.approved(extra)
            data[name] = json.loads(self.status("--json"))
        self.assertEqual(data["declined"], data["empty"])
        self.assertNotIn("ui", data["declined"])
        self.assertNotIn("declined in the constitution", json.dumps(data["declined"]))


    def test_REQ_UIK_008_B1_the_declined_line_sits_beside_the_design_line(self):
        self.fresh_repo()
        self.set_up_ui()
        self.repo.ok("approve", "design", "--evidence", "ok")
        constitution_sections(self.c, Vision="A helper", Domain="- Source: the SDD method docs")
        self.set_ui("\ndeclined")
        self.repo.ok("approve", "constitution", "--evidence", "ok")
        lines = self.status().splitlines()
        self.assertEqual(sum(1 for line in lines if line.startswith("design: web · standard ")
                             and line.endswith(" · approved")), 1, lines)
        self.assertEqual(lines.count(UI_DECLINED_LINE), 1, lines)

    def test_REQ_UIK_008_B2_ui_setup_ignores_the_declined_section(self):
        self.approved("\ndeclined")
        code, out = self.repo.run("ui", "setup", "web")
        self.assertEqual(code, 0, out)
        for rel in FAKE_APP:
            self.assertTrue((self.web / rel).is_file(), rel)
        self.assertEqual(self.record()["folder"], "web")
        self.assertNotIn("declined", out)

    def test_REQ_UIK_008_B3_B4_approve_plan_ignores_the_ui_section(self):
        """REQ-UIK-008.B3 and REQ-UIK-008.B4."""
        for name, extra in (("REQ-UIK-008.B3 empty", ""), ("REQ-UIK-008.B4 declined", "\ndeclined")):
            with self.subTest(name):
                self.fresh_repo()
                self.approved(extra)
                spec = self.mini_ready()
                code, out = self.repo.run("approve", "plan", "--evidence", "ok")
                self.assertEqual(code, 0, out)
                self.assertEqual(re.search(r"^status: (\S+)", spec.read_text(), re.M).group(1), "planned")

    def test_REQ_UIK_008_B5_check_without_a_change_says_nothing_about_the_ui_choice(self):
        self.fresh_repo()
        self.set_up_ui()
        self.repo.ok("approve", "design", "--evidence", "ok")
        constitution_sections(self.c, Vision="A helper", Domain="- Source: the SDD method docs")
        self.set_ui("\ndeclined")
        self.repo.ok("approve", "constitution", "--evidence", "ok")
        (self.repo.root / "specs/.sdd/active").write_text("\n")  # no active change
        code, out = self.check_run()
        self.assertEqual(code, 0, out)
        self.assertIn("check design (no active change)", out)
        self.assert_no_ui_mention(out)
        self.assertNotIn("warning", out.replace("0 warnings", ""))
        self.assertIn("result: OK", out)



# ---------------------------------------------------------------- change 0040 ultra mode: approve intent (REQ-APR-008)

INTENT_TEXT = "Operators want durations parsed so reports add up.\n"
SCOPE_TEXT = "- In: hours and minutes\n- Out: seconds\n"


class IntentApproveTests(TopicsBase):
    """REQ-APR-008: approve intent records an "intent" row on an open change and leaves the status alone."""

    def intent_draft(self, size="standard", kind="feature", topics=COVERED_TOPICS):
        """The S1 change: a draft 0001-x with covered topics, an Intent and a Scope with text,
        no marker and no requirement yet."""
        self.init()
        extra = ["--size", "standard"] if size == "standard" else []
        self.repo.ok("new", "x", "--title", "X", "--type", kind, "--capability", "duration=DUR", *extra)
        main = self.repo.main_file(self.cid)
        set_file_section(main, "Intent", INTENT_TEXT)
        set_file_section(main, "Scope", SCOPE_TEXT)
        self.repo.set_topics(self.cid, topics)
        return main

    def intent_rows(self, main):
        return [cells for cells in sdd.approval_rows(main.read_text()) if cells[0] == "intent"]

    def test_REQ_APR_008_S1_S2_S4_approve_intent_records_the_row_and_keeps_the_status(self):
        cases = {
            "REQ-APR-008.S1": ("standard", "feature", None, "Approve intent (operator, chat 2026-12-03)"),
            "REQ-APR-008.S2": ("mini", "hardening", None, "ok (operator)"),
            "REQ-APR-008.S4": ("standard", "feature", "clarifying", "ok (operator)"),
        }
        for scenario, (size, kind, move, evidence) in cases.items():
            with self.subTest(scenario):
                self.repo = Repo()
                self.addCleanup(self.repo.close)
                main = self.intent_draft(size, kind)
                if move:
                    self.repo.ok("advance", move)
                status = move or "draft"
                code, out = self.repo.run("approve", "intent", "--evidence", evidence)
                self.assertEqual(code, 0, out)
                rows = self.intent_rows(main)
                self.assertEqual(len(rows), 1, main.read_text())
                self.assertEqual(rows[0][2], evidence)
                fm = sdd.read_front_matter(main.read_text())
                self.assertEqual(fm["status"], status)
                self.assertNotIn("spec_hash", fm)
                self.assertEqual(out.strip(),
                                 f"{self.cid}: intent approved; the intent is locked (status stays '{status}')")

    def defect_draft(self, defect=DEFECT):
        """The S3 change: a standard defect draft, Defect fields filled but Root cause, no Topics section."""
        self.init()
        self.repo.ok("new", "x", "--title", "X", "--type", "defect", "--size", "standard",
                     "--capability", "duration=DUR")
        main = self.repo.main_file(self.cid)
        set_file_section(main, "Intent", INTENT_TEXT)
        set_file_section(main, "Scope", SCOPE_TEXT)
        set_file_section(main, "Defect", defect)
        self.repo.set_topics(self.cid, None)
        return main

    def test_REQ_APR_008_S3_approve_intent_on_a_defect_checks_its_fields_not_its_topics(self):
        main = self.defect_draft()
        code, out = self.repo.run("approve", "intent", "--evidence", "ok (operator)")
        self.assertEqual(code, 0, out)
        self.assertEqual(len(self.intent_rows(main)), 1, main.read_text())
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "draft")

    def refused(self, main, error, *lines, evidence="ok (operator)"):
        """approve intent exits 1 with the error, prints the lines, writes no row and leaves the file as it was."""
        before = main.read_bytes()
        code, out = self.repo.run("approve", "intent", "--evidence", evidence)
        self.assertEqual(code, 1, out)
        self.assertIn(error, out)
        for line in lines:
            self.assertIn(line, out.splitlines())
        self.assertEqual(self.intent_rows(main), [])
        self.assertEqual(main.read_bytes(), before, "approve intent changed the change file")
        return out

    def test_REQ_APR_008_N1_empty_evidence_is_refused_and_the_file_is_unchanged(self):
        main = self.intent_draft()
        out = self.refused(main, "--evidence", evidence="")
        self.assertIn("evidence", out)

    def test_REQ_APR_008_N2_an_uncovered_interview_is_refused_with_the_topic_line(self):
        main = self.intent_draft(topics=covered_except("must-never"))
        self.refused(main, "intent approval refused: the interview is not covered",
                     "topic must-never is not covered: answer it or write N/A: <reason>")

    def test_REQ_APR_008_N3_an_open_marker_in_the_scope_is_refused(self):
        main = self.intent_draft()
        set_file_section(main, "Scope", SCOPE_TEXT + "- In: guests [NEEDS CLARIFICATION: guests too?]\n")
        self.refused(main, "intent approval refused: 1 open question(s) in the intent must be answered first")

    def test_REQ_APR_008_N4_an_intent_with_only_the_template_comment_is_refused(self):
        main = self.intent_draft()
        set_file_section(main, "Intent", "<!-- what the operator wants, in their words -->\n")
        self.refused(main, "intent approval refused: the Intent section is empty")

    def test_REQ_APR_008_N8_an_intent_with_only_the_template_comment_in_the_scope_is_refused(self):
        main = self.intent_draft()
        set_file_section(main, "Scope", "<!-- what is in and out of the change -->\n")
        self.refused(main, "intent approval refused: the Scope section is empty")

    def test_REQ_APR_008_N5_a_defect_with_an_empty_field_is_refused_with_the_defect_line(self):
        main = self.defect_draft(DEFECT.replace("- Expected behavior: returns 90; spaces between parts are allowed",
                                                "- Expected behavior:"))
        self.refused(main, "intent approval refused: the Defect section is incomplete",
                     "Defect: 'Expected behavior' is empty")

    def test_REQ_APR_008_N6_a_change_past_clarifying_is_refused(self):
        main = self.intent_draft()
        main.write_text(sdd.set_front_matter(main.read_text(), "status", "spec-approved"))
        self.refused(main, "change is 'spec-approved': intent approval applies to an open change (draft or clarifying)")
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "spec-approved")

    def test_REQ_APR_008_N7_a_second_intent_approval_is_refused(self):
        main = self.intent_draft()
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        before = main.read_bytes()
        code, out = self.repo.run("approve", "intent", "--evidence", "again (operator)")
        self.assertEqual(code, 1, out)
        self.assertIn("the intent is already approved: change it through an amendment (sdd amend)", out)
        self.assertEqual(len(self.intent_rows(main)), 1)
        self.assertEqual(main.read_bytes(), before)

    def test_REQ_APR_008_B1_a_marker_outside_the_intent_does_not_block_it(self):
        main = self.intent_draft()
        spec = self.repo.change_dir(self.cid) / "spec.md"
        set_file_section(spec, "Requirements", VALID_REQS + "\n[NEEDS CLARIFICATION: guests too?]\n")
        code, out = self.repo.run("approve", "intent", "--evidence", "ok (operator)")
        self.assertEqual(code, 0, out)
        self.assertEqual(len(self.intent_rows(main)), 1)

    def test_REQ_APR_008_B2_an_unknown_topic_is_a_warning_not_a_refusal(self):
        main = self.intent_draft(topics=covered_except(extra=[("budget", "no budget set", "product owner")]))
        code, out = self.repo.run("approve", "intent", "--evidence", "ok (operator)")
        self.assertEqual(code, 0, out)
        self.assertEqual(len(self.intent_rows(main)), 1)



class IntentLockTests(TopicsBase):
    """REQ-APR-009: the approved intent is locked until an amendment is approved."""

    intent_draft = IntentApproveTests.intent_draft
    intent_rows = IntentApproveTests.intent_rows

    def locked_draft(self):
        """The REQ-APR-008.S1 change after its intent approval, then requirements added to spec.md
        (ready for spec approval) and design.md edited."""
        main = self.intent_draft()
        self.repo.ok("approve", "intent", "--evidence", "Approve intent (operator, chat 2026-12-03)")
        folder = self.repo.change_dir(self.cid)
        set_file_section(folder / "spec.md", "Requirements", VALID_REQS)
        set_file_section(folder / "spec.md", "Known gaps", "- None\n")
        set_file_section(folder / "clarifications.md", "Clarifications", ROUND_DONE)
        design = folder / "design.md"
        design.write_text(design.read_text() + "\n- Parse with one regular expression.\n")
        return main

    def amended_draft(self):
        """The S2 change: one Scope line edited and the A1 entry logged, then approve amend."""
        main = self.locked_draft()
        set_file_section(main, "Scope", SCOPE_TEXT.replace("- Out: seconds", "- Out: seconds and days"))
        set_file_section(main, "Amendments", "- A1 2026-12-03: scope narrowed → one Out line added\n")
        before = sdd.read_front_matter(main.read_text())["intent_hash"]
        code, out = self.repo.run("approve", "amend", "--evidence", "Approve amendment (operator, chat)")
        return main, before, code, out

    def test_REQ_APR_009_S1_requirements_and_design_edits_raise_no_lock_error(self):
        self.locked_draft()
        code, out = self.check()
        self.assertNotIn(sdd.LOCK_ERROR, out)

    def test_REQ_APR_009_S2_approve_amend_relocks_the_intent_of_an_open_change(self):
        main, before, code, out = self.amended_draft()
        self.assertEqual(code, 0, out)
        self.assertEqual(out.strip(),
                         f"{self.cid}: amendment approved; the intent is locked again (status stays 'draft')")
        text = main.read_text()
        amends = [cells for cells in sdd.approval_rows(text) if cells[0] == "amend"]
        self.assertEqual(len(amends), 1, text)
        self.assertEqual(amends[0][2], "Approve amendment (operator, chat)")
        fm = sdd.read_front_matter(text)
        self.assertEqual(fm["status"], "draft")
        self.assertNotEqual(fm["intent_hash"], before)
        self.assertEqual(fm["intent_hash"], sdd.intent_hash(text))
        self.assertNotIn("spec_hash", fm)
        code, out = self.repo.run("check")
        self.assertNotIn(sdd.LOCK_ERROR, out)

    def test_REQ_APR_009_S3_after_the_amendment_the_spec_gate_approves(self):
        main, _, code, out = self.amended_draft()
        self.assertEqual(code, 0, out)
        code, out = self.repo.run("approve", "spec", "--evidence", "ok (operator)")
        self.assertEqual(code, 0, out)
        text = main.read_text()
        self.assertEqual(sdd.read_front_matter(text)["status"], "spec-approved")
        self.assertEqual([cells[0] for cells in sdd.approval_rows(text)], ["intent", "amend", "spec"])

    def test_REQ_APR_009_N1_an_edited_intent_word_is_the_lock_error(self):
        main = self.locked_draft()
        set_file_section(main, "Intent", INTENT_TEXT.replace("want", "need"))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        self.assertIn(f"  - {sdd.INTENT_LOCK_ERROR}", out.splitlines())
        self.assertEqual(snapshot(self.repo.root), before, "check changed a file")

    defect_draft = IntentApproveTests.defect_draft

    def assert_lock_error(self):
        """check exits 1 with the intent lock error and changes no file."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        self.assertIn(f"  - {sdd.INTENT_LOCK_ERROR}", out.splitlines())
        self.assertEqual(snapshot(self.repo.root), before, "check changed a file")
        return out

    def assert_no_lock_error(self):
        code, out = self.repo.run("check")
        self.assertNotIn(sdd.INTENT_LOCK_ERROR, out)
        self.assertNotIn(sdd.LOCK_ERROR, out)

    def test_REQ_APR_009_N2_the_lock_covers_an_edited_topics_answer(self):
        main = self.locked_draft()
        main.write_text(main.read_text().replace("the why answer", "another why answer"))
        self.assert_lock_error()

    def test_REQ_APR_009_N3_the_lock_covers_a_terms_row_added(self):
        main = self.locked_draft()
        main.write_text(main.read_text().rstrip("\n") + "\n\n## Terms\n" + TERMS)
        self.assert_lock_error()

    def test_REQ_APR_009_N4_approve_spec_refuses_an_edited_intent(self):
        main = self.locked_draft()
        set_file_section(main, "Intent", INTENT_TEXT.replace("want", "need"))
        before = main.read_bytes()
        code, out = self.repo.run("approve", "spec", "--evidence", "ok (operator)")
        self.assertEqual(code, 1, out)
        self.assertIn(f"  - {sdd.INTENT_LOCK_ERROR}", out.splitlines())
        self.assertIn("spec approval refused: fix the check errors first", out)
        self.assertEqual(main.read_bytes(), before)
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "draft")
        self.assertEqual([c[0] for c in sdd.approval_rows(main.read_text())], ["intent"])

    def test_REQ_APR_009_N5_approve_amend_without_a_logged_amendment_is_refused(self):
        main = self.locked_draft()
        set_file_section(main, "Intent", INTENT_TEXT.replace("want", "need"))
        before = main.read_bytes()
        code, out = self.repo.run("approve", "amend", "--evidence", "ok (operator)")
        self.assertEqual(code, 1, out)
        self.assertIn("log the amendment first under ## Amendments: '- A<n> <date>: <reason> \u2192 <what changed>'", out)
        self.assertEqual(main.read_bytes(), before)
        self.assertEqual([c for c in sdd.approval_rows(main.read_text()) if c[0] == "amend"], [])
        self.assert_lock_error()

    def test_REQ_APR_009_N6_approve_amend_with_the_intent_unedited_has_nothing_to_amend(self):
        main = self.locked_draft()
        before = main.read_bytes()
        code, out = self.repo.run("approve", "amend", "--evidence", "ok (operator)")
        self.assertEqual(code, 1, out)
        self.assertIn("nothing to amend: the spec hasn't changed since it was last approved", out)
        self.assertEqual(main.read_bytes(), before)
        self.assertEqual([c for c in sdd.approval_rows(main.read_text()) if c[0] == "amend"], [])

    def test_REQ_APR_009_N7_approve_amend_on_a_draft_with_no_intent_row_keeps_the_amendable_refusal(self):
        self.standard()
        main = self.repo.main_file(self.cid)
        set_file_section(main, "Scope", SCOPE_TEXT.replace("- Out: seconds", "- Out: seconds and days"))
        set_file_section(main, "Amendments", "- A1 2026-12-03: scope narrowed \u2192 one Out line added\n")
        before = main.read_bytes()
        code, out = self.repo.run("approve", "amend", "--evidence", "ok (operator)")
        self.assertEqual(code, 1, out)
        self.assertIn("change is 'draft': amendments apply to an approved, unfinished change", out)
        self.assertEqual(main.read_bytes(), before)
        self.assertEqual([c for c in sdd.approval_rows(main.read_text()) if c[0] == "amend"], [])

    def test_REQ_APR_009_N8_the_lock_covers_a_defect_symptom(self):
        main = self.defect_draft()
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        main.write_text(main.read_text().replace('"1h 30m" returns 60 instead of 90', '"2h" returns 60 instead of 120'))
        self.assert_lock_error()

    def test_REQ_APR_009_N9_the_lock_covers_a_mini_intent(self):
        main = self.intent_draft("mini", "hardening")
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        set_file_section(main, "Intent", INTENT_TEXT.replace("want", "need"))
        self.assert_lock_error()

    def test_REQ_APR_009_B1_filling_in_the_root_cause_raises_no_lock_error(self):
        main = self.defect_draft()
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        main.write_text(main.read_text().replace("- Root cause:\n", "- Root cause: the parser drops the space\n"))
        self.assertIn("the parser drops the space", main.read_text())
        self.assert_no_lock_error()

    def test_REQ_APR_009_B2_a_rewrapped_scope_line_and_a_comment_raise_no_lock_error(self):
        main = self.locked_draft()
        set_file_section(main, "Scope", SCOPE_TEXT.replace("- In: hours and minutes", "- In:   hours  and\tminutes"))
        set_file_section(main, "Intent", INTENT_TEXT + "<!-- reviewed with the operator -->\n")
        self.assert_no_lock_error()

    def test_REQ_APR_009_B3_after_approve_spec_an_edited_scope_shows_only_the_spec_lock(self):
        main = self.locked_draft()
        self.repo.ok("approve", "spec", "--evidence", "ok (operator)")
        set_file_section(main, "Scope", SCOPE_TEXT.replace("- Out: seconds", "- Out: seconds and days"))
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        lines = [l for l in out.splitlines() if "the spec changed since it was approved" in l]
        self.assertEqual(len(lines), 1, out)
        self.assertIn("(Intent, Defect, Scope, Requirements, Known gaps, Topics, Terms or Stakeholder input)",
                      lines[0])

    def test_REQ_APR_009_B4_an_edit_undone_exactly_raises_no_lock_error(self):
        main = self.locked_draft()
        set_file_section(main, "Intent", INTENT_TEXT.replace("want", "need"))
        self.assert_lock_error()
        set_file_section(main, "Intent", INTENT_TEXT)
        self.assert_no_lock_error()

    def test_REQ_APR_009_B5_a_160_intent_lock_without_stakeholder_input_holds(self):
        main = self.locked_draft()
        text = main.read_text().rstrip("\n") + "\n\n## Terms\n" + TERMS
        self.assertNotIn("## Stakeholder input", text)
        main.write_text(sdd.set_front_matter(text, "intent_hash", intent_hash_160(text)))  # as 1.6.0 wrote it
        self.assert_no_lock_error()


ULTRA_EVIDENCE = "intent approved (operator, chat 2026-12-03), ultra requested"


class UltraApproveTests(TopicsBase):
    """REQ-APR-005, REQ-APR-006: spec and plan approvals marked ultra; the operator-only gates refuse the mark."""

    def with_intent(self, evidence="Approve intent (operator, chat 2026-12-03)"):
        """Fill the Intent and Scope of 0001-x and record a real "intent" row; returns the main file."""
        main = self.repo.main_file(self.cid)
        set_file_section(main, "Intent", INTENT_TEXT)
        set_file_section(main, "Scope", SCOPE_TEXT)
        self.repo.ok("approve", "intent", "--evidence", evidence)
        return main

    def ultra_standard(self):
        """A standard draft ready for spec approval, with an "intent" row."""
        self.standard()
        return self.with_intent()

    def ultra_designed(self):
        """A standard change at designed, ready for plan approval, with "intent" and "spec" rows."""
        main = self.ultra_standard()
        self.repo.ok("approve", "spec", "--evidence", "ok (operator)")
        folder = self.repo.change_dir(self.cid)
        set_file_section(folder / "design.md", "Test strategy", "- Test command: `python3 -m unittest`\n")
        self.repo.ok("advance", "designed")
        set_file_section(folder / "tasks.md", "Tasks", STD_TASKS)
        return main

    def ultra_mini(self):
        """A mini draft ready for plan approval, with an "intent" row."""
        self.mini()
        return self.with_intent()

    def gates(self, main):
        return [cells[0] for cells in sdd.approval_rows(main.read_text())]

    def test_REQ_APR_005_S1_S2_S3_ultra_approval_records_the_marked_row_and_moves_and_locks(self):
        cases = {
            "REQ-APR-005.S1": (self.ultra_standard, "spec", ULTRA_EVIDENCE, "spec-approved",
                               ["intent", "spec (ultra)"]),
            "REQ-APR-005.S2": (self.ultra_designed, "plan", ULTRA_EVIDENCE, "planned",
                               ["intent", "spec", "plan (ultra)"]),
            "REQ-APR-005.S3": (self.ultra_mini, "plan",
                               "intent approved (operator, chat), /sdd fix the parser ultra mode", "planned",
                               ["intent", "plan (ultra)"]),
        }
        for scenario, (given, gate, evidence, status, gates) in cases.items():
            with self.subTest(scenario):
                self.repo = Repo()
                self.addCleanup(self.repo.close)
                main = given()
                code, out = self.repo.run("approve", gate, "--ultra", "--evidence", evidence)
                self.assertEqual(code, 0, out)
                text = main.read_text()
                fm = sdd.read_front_matter(text)
                self.assertEqual(fm["status"], status)
                self.assertEqual(self.gates(main), gates, text)
                marked = [cells for cells in sdd.approval_rows(text) if cells[0] == f"{gate} (ultra)"]
                self.assertEqual(len(marked), 1, text)
                self.assertEqual(marked[0][2], evidence)
                self.assertNotIn(gate, self.gates(main))
                if scenario != "REQ-APR-005.S2":  # the spec is locked by this approval
                    self.assertEqual(fm.get("spec_hash"), sdd.spec_hash(sdd.change_text(main), text))


    def test_REQ_APR_005_S4_a_marked_spec_row_counts_as_the_spec_approval_in_check(self):
        main = self.ultra_standard()
        self.repo.ok("approve", "spec", "--ultra", "--evidence", ULTRA_EVIDENCE)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertNotIn("no spec approval", out)
        self.assertEqual(self.gates(main), ["intent", "spec (ultra)"])

    def refused_ultra(self, gate, error, evidence=ULTRA_EVIDENCE):
        """`approve <gate> --ultra` exits 1 with `error` on its last line and changes no file."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", gate, "--ultra", "--evidence", evidence)
        self.assertEqual(code, 1, out)
        self.assertIn(error, out)
        self.assertEqual(snapshot(self.repo.root), before, "a refused approval changed a file")

    def test_REQ_APR_005_B1_a_plan_ultra_after_an_unmarked_spec_row_keeps_both_rows(self):
        main = self.ultra_designed()
        self.repo.ok("approve", "plan", "--ultra", "--evidence", ULTRA_EVIDENCE)
        self.assertEqual(self.gates(main), ["intent", "spec", "plan (ultra)"])
        self.assertTrue(sdd.run_in_ultra(main.read_text()))

    def test_REQ_APR_005_B2_an_approval_without_ultra_still_writes_the_unmarked_row(self):
        self.standard()
        main = self.repo.main_file(self.cid)
        self.repo.ok("approve", "spec", "--evidence", "ok (operator)")
        self.assertEqual(self.gates(main), ["spec"])
        self.assertFalse(sdd.run_in_ultra(main.read_text()))
        self.repo = Repo()
        self.addCleanup(self.repo.close)
        main = self.ultra_mini()
        self.repo.ok("approve", "plan", "--evidence", "ok (operator)")
        self.assertEqual(self.gates(main), ["intent", "plan"])
        self.assertFalse(sdd.run_in_ultra(main.read_text()))

    def test_REQ_APR_005_N1_spec_ultra_with_empty_evidence_is_refused(self):
        self.ultra_standard()
        self.refused_ultra("spec", "approval needs --evidence", evidence=" ")

    def test_REQ_APR_005_N2_spec_ultra_with_an_open_question_is_refused(self):
        self.ultra_standard()
        spec = self.repo.change_dir(self.cid) / "spec.md"
        set_file_section(spec, "Requirements", VALID_REQS + "\n[NEEDS CLARIFICATION: guests too?]\n")
        self.refused_ultra("spec", "open question(s) must be answered first")

    def test_REQ_APR_005_N3_spec_ultra_on_an_already_approved_change_is_refused(self):
        main = self.ultra_standard()
        self.repo.ok("approve", "spec", "--ultra", "--evidence", ULTRA_EVIDENCE)
        self.refused_ultra("spec", "change is 'spec-approved': spec approval applies to a draft change")
        self.assertEqual(self.gates(main), ["intent", "spec (ultra)"])
        self.assertEqual(self.status(main), "spec-approved")

    def test_REQ_APR_005_N4_plan_ultra_before_design_is_refused(self):
        self.ultra_standard()
        self.repo.ok("approve", "spec", "--evidence", "ok (operator)")
        self.refused_ultra("plan", "plan approval comes after design")

    def test_REQ_APR_005_N5_plan_ultra_while_the_analysis_has_an_error_is_refused(self):
        self.ultra_designed()
        folder = self.repo.change_dir(self.cid)
        set_file_section(folder / "tasks.md", "Tasks", "")
        self.refused_ultra("plan", "plan approval refused: fix the analyze errors first")

    def test_REQ_APR_005_N6_spec_ultra_with_no_intent_row_is_refused_and_nothing_is_written(self):
        self.standard()
        self.refused_ultra("spec", "an ultra approval needs the operator's intent approval first")

    def test_REQ_APR_005_N7_plan_ultra_on_a_mini_draft_with_no_intent_row_is_refused(self):
        self.mini()
        self.refused_ultra("plan", "an ultra approval needs the operator's intent approval first")

    def test_REQ_APR_005_B4_a_gate_cell_intent_in_another_case_is_not_the_intent_row(self):
        main = self.ultra_standard()
        main.write_text(main.read_text().replace("| intent |", "| Intent |"))
        self.assertEqual(self.gates(main), ["Intent"])
        self.refused_ultra("spec", "an ultra approval needs the operator's intent approval first")

    def test_REQ_APR_005_B3_a_hand_edited_plan_ultra_cell_is_not_marked(self):
        self.mini()
        main = self.repo.main_file(self.cid)
        self.repo.fill(self.cid, design_and_tasks=DONE_TASKS)
        self.repo.ok("approve", "plan", "--evidence", "ok (operator)")
        self.repo.ok("advance", "implementing")
        main.write_text(main.read_text().replace("| plan |", "| Plan (Ultra) |"))
        self.assertEqual(self.gates(main), ["Plan (Ultra)"])
        self.assertEqual(self.status(main), "implementing")
        self.assertFalse(sdd.run_in_ultra(main.read_text()))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        self.assertIn("status is 'implementing' but no plan approval is recorded in ## Approvals", out)
        self.assertEqual(snapshot(self.repo.root), before, "check changed a file")

    def ran_in_ultra_standard(self):
        """A standard change at spec-approved with an "intent" row and a marked spec row."""
        main = self.ultra_standard()
        self.repo.ok("approve", "spec", "--ultra", "--evidence", ULTRA_EVIDENCE)
        return main

    def ran_in_ultra_mini(self):
        """A mini change at planned with an "intent" row and a marked plan row."""
        main = self.ultra_mini()
        self.repo.ok("approve", "plan", "--ultra", "--evidence", ULTRA_EVIDENCE)
        return main

    def verifying_standard(self):
        """A standard change run in ultra ("intent", "spec (ultra)", "plan (ultra)"), verify-ready."""
        return UltraResultsTests.ultra_standard_verifying(self)

    def verifying_mini(self):
        """A mini change run in ultra ("intent", "plan (ultra)"), verify-ready; returns spec.md."""
        return UltraResultsTests.ultra_mini_verifying(self)

    def status(self, main):
        return sdd.read_front_matter(main.read_text())["status"]

    def results_rows(self, main):
        return [cells for cells in sdd.approval_rows(main.read_text()) if cells[0].startswith("results")]

    def operator_refusal(self, gate, *, evidence=ULTRA_EVIDENCE):
        """`approve <gate> --ultra` exits 1 with the operator-only error and changes no file."""
        self.refused_ultra(gate, f"the {gate} approval is the operator's own: it cannot be marked ultra",
                           evidence=evidence)

    def test_REQ_APR_006_N1_N2_results_ultra_is_refused_for_a_standard_and_a_mini_change_run_in_ultra(self):
        for scenario, given in (("REQ-APR-006.N1", self.verifying_standard),
                                ("REQ-APR-006.N2", self.verifying_mini)):
            with self.subTest(scenario):
                self.repo = Repo()
                self.addCleanup(self.repo.close)
                main = given()
                self.assertEqual(self.status(main), "verifying")
                self.assertTrue(sdd.run_in_ultra(main.read_text()))
                self.operator_refusal("results")
                self.assertEqual(self.status(main), "verifying")
                self.assertEqual(self.results_rows(main), [])

    def test_REQ_APR_006_N9_intent_ultra_is_refused_and_no_intent_row_is_written(self):
        self.standard()
        main = self.repo.main_file(self.cid)
        set_file_section(main, "Intent", INTENT_TEXT)
        set_file_section(main, "Scope", SCOPE_TEXT)
        self.operator_refusal("intent")
        self.assertNotIn("intent", self.gates(main))

    def test_REQ_APR_006_N6_the_refusal_comes_before_the_status_error(self):
        main = self.ultra_designed()
        self.repo.ok("approve", "plan", "--ultra", "--evidence", ULTRA_EVIDENCE)
        self.repo.ok("advance", "implementing")
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "implementing")
        self.operator_refusal("results")

    def test_REQ_APR_006_N8_the_refusal_comes_before_the_evidence_error(self):
        main = self.verifying_standard()
        self.assertEqual(self.status(main), "verifying")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "results", "--ultra", "--evidence", "")
        self.assertEqual(code, 1, out)
        self.assertIn("the results approval is the operator's own: it cannot be marked ultra", out)
        self.assertNotIn("needs --evidence", out)
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertEqual(self.status(main), "verifying")
        self.assertEqual(self.results_rows(main), [])

    def test_REQ_APR_006_N3_amend_ultra_is_refused_and_the_spec_hash_and_rows_are_unchanged(self):
        main = self.ultra_designed()
        self.repo.ok("approve", "plan", "--ultra", "--evidence", ULTRA_EVIDENCE)
        self.repo.ok("advance", "implementing")
        self.assertEqual(self.status(main), "implementing")
        spec = self.repo.change_dir(self.cid) / "spec.md"
        set_file_section(spec, "Requirements", VALID_REQS.replace("minutes.", "minutes or hours."))
        set_file_section(main, "Amendments", "- A1 2026-12-03: hours too -> REQ-DUR-001\n")
        text = main.read_text()
        self.operator_refusal("amend")
        self.assertEqual(sdd.read_front_matter(main.read_text()).get("spec_hash"),
                         sdd.read_front_matter(text).get("spec_hash"))
        self.assertEqual(self.gates(main), ["intent", "spec", "plan (ultra)"])
        self.assertEqual(self.status(main), "implementing")

    def test_REQ_APR_006_N4_constitution_ultra_is_refused_and_the_constitution_is_untouched(self):
        self.init()
        before = (self.repo.root / "specs/constitution.md").read_bytes()
        self.operator_refusal("constitution")
        self.assertEqual((self.repo.root / "specs/constitution.md").read_bytes(), before)

    def test_REQ_APR_006_N5_design_ultra_is_refused_and_the_design_approvals_are_untouched(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        patcher = mock.patch.object(sdd, "UI_DIR", fake_standard(Path(tmp.name) / "ui"))
        patcher.start()
        self.addCleanup(patcher.stop)
        self.init()
        self.repo.ok("ui", "setup", "web")
        web = self.repo.root / "web"
        (web / "components/ui/button.tsx").write_text((web / "components/ui/button.tsx").read_text() + "// edited\n")
        self.repo.ok("approve", "design", "--evidence", "operator: approved")
        (web / "components/ui/button.tsx").write_text((web / "components/ui/button.tsx").read_text() + "// again\n")
        approvals = self.repo.root / "specs/design-approvals.md"
        before = approvals.read_bytes()
        self.operator_refusal("design")
        self.assertEqual(approvals.read_bytes(), before)

    def test_REQ_APR_006_N7_a_hand_written_results_ultra_row_does_not_pass_the_results_gate(self):
        main = self.verifying_standard()
        sdd.append_approval(main, "results (ultra)", "hand written")
        main.write_text(sdd.set_front_matter(main.read_text(), "status", "verified"))
        self.assertEqual(self.gates(main), ["intent", "spec (ultra)", "plan (ultra)", "results (ultra)"])
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        self.assertIn("status is 'verified' but no results approval is recorded in ## Approvals", out)
        self.assertEqual(snapshot(self.repo.root), before, "check changed a file")


class UltraResultsTests(TopicsBase):
    """REQ-APR-007: a change run in ultra needs the operator's results approval at any size."""

    def ultra_mini_verifying(self):
        """A mini change 0001-x run in ultra ("intent" and "plan (ultra)" rows), verify-ready; returns spec.md."""
        self.mini()
        main = self.repo.main_file(self.cid)
        self.repo.fill(self.cid, design_and_tasks=DONE_TASKS)  # fill writes Verdict: PASS
        set_file_section(main, "Intent", INTENT_TEXT)
        set_file_section(main, "Scope", SCOPE_TEXT)
        self.repo.ok("approve", "intent", "--evidence", "intent approved (operator)")
        self.repo.ok("approve", "plan", "--ultra", "--evidence", ULTRA_EVIDENCE)
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("check", "--stage", "verify")  # the verify check is OK
        return main

    def status_of(self, main):
        return sdd.read_front_matter(main.read_text()).get("status")

    def results_rows(self, main):
        return [cells for cells in sdd.approval_rows(main.read_text()) if cells[0] == "results"]

    def test_REQ_APR_007_S1_approve_results_is_accepted_for_a_mini_change_run_in_ultra(self):
        main = self.ultra_mini_verifying()
        evidence = "findings F1-F3 accepted (operator, chat 2026-12-04)"
        code, out = self.repo.run("approve", "results", "--evidence", evidence)
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(main), "verified")
        rows = self.results_rows(main)
        self.assertEqual(len(rows), 1, main.read_text())
        self.assertEqual(rows[0][2], evidence)


    def test_REQ_APR_007_S2_archive_accepts_a_mini_change_run_in_ultra_after_its_results_approval(self):
        self.ultra_mini_verifying()
        self.repo.ok("approve", "results", "--evidence", "findings F1-F3 accepted (operator, chat 2026-12-04)")
        code, out = self.repo.run("archive")
        self.assertEqual(code, 0, out)
        archived = self.repo.root / "specs/archive" / self.cid
        self.assertTrue((archived / "spec.md").exists(), out)
        self.assertFalse((self.repo.root / "specs/changes" / self.cid).exists())
        self.assertEqual(sdd.read_front_matter((archived / "proposal.md").read_text()).get("status"), "archived")

    def ultra_standard_verifying(self):
        """A standard change 0001-x run in ultra ("intent", "spec (ultra)", "plan (ultra)"), verify-ready."""
        self.standard()
        main = self.repo.main_file(self.cid)
        set_file_section(main, "Intent", INTENT_TEXT)
        set_file_section(main, "Scope", SCOPE_TEXT)
        self.repo.ok("approve", "intent", "--evidence", "intent approved (operator)")
        self.repo.ok("approve", "spec", "--ultra", "--evidence", ULTRA_EVIDENCE)
        folder = self.repo.change_dir(self.cid)
        set_file_section(folder / "design.md", "Test strategy", "- Test command: `python3 -m unittest`\n")
        self.repo.ok("advance", "designed")
        set_file_section(folder / "tasks.md", "Tasks", STD_DONE_TASKS)
        self.repo.ok("approve", "plan", "--ultra", "--evidence", ULTRA_EVIDENCE)
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        set_file_section(folder / "verification.md", "Verification", "Verdict: PASS\n")
        self.repo.ok("check", "--stage", "verify")  # the verify check is OK
        return main

    def test_REQ_APR_007_S3_a_standard_change_run_in_ultra_still_approves_results(self):
        main = self.ultra_standard_verifying()
        code, out = self.repo.run("approve", "results", "--evidence", "findings accepted (operator)")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(main), "verified")
        rows = self.results_rows(main)
        self.assertEqual(len(rows), 1, main.read_text())
        self.assertEqual(rows[0][2], "findings accepted (operator)")

    def plain_mini_verifying(self):
        """A mini change 0001-x not run in ultra (row "plan"), verify-ready; returns spec.md."""
        self.mini()
        main = self.repo.main_file(self.cid)
        self.repo.fill(self.cid, design_and_tasks=DONE_TASKS)
        self.repo.ok("approve", "plan", "--evidence", "ok (operator)")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        self.repo.ok("check", "--stage", "verify")
        self.assertFalse(sdd.run_in_ultra(main.read_text()))
        return main

    def refused(self, error, *args):
        """`args` exits 1 with `error` in the output and changes no file; returns the output."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run(*args)
        self.assertEqual(code, 1, out)
        self.assertIn(error, out)
        self.assertEqual(snapshot(self.repo.root), before, "a refused command changed a file")
        return out

    def test_REQ_APR_007_N7_a_mini_change_not_run_in_ultra_keeps_the_no_results_gate_refusal(self):
        main = self.plain_mini_verifying()
        self.refused("mini changes have no results gate: use sdd.py advance verified",
                     "approve", "results", "--evidence", "ok (operator)")
        self.assertEqual(self.status_of(main), "verifying")
        self.assertEqual(self.results_rows(main), [])

    def test_REQ_APR_007_N5_approve_results_at_implementing_is_refused(self):
        main = self.ultra_mini_verifying()
        self.repo.ok("advance", "implementing")
        self.refused("results approval applies to a verifying change",
                     "approve", "results", "--evidence", "ok (operator)")
        self.assertEqual(self.status_of(main), "implementing")
        self.assertEqual(self.results_rows(main), [])

    def test_REQ_APR_007_N4_approve_results_with_a_gaps_verdict_is_refused(self):
        main = self.ultra_mini_verifying()
        self.repo.set_section(self.cid, "Verification", "Verdict: GAPS — F1 open\n")
        self.repo.ok("check", "--stage", "verify")  # the verify check is still OK
        self.refused("GAPS — F1 open", "approve", "results", "--evidence", "ok (operator)")
        self.assertEqual(self.status_of(main), "verifying")
        self.assertEqual(self.results_rows(main), [])


    def test_REQ_APR_007_N1_advance_verified_is_refused_for_a_mini_change_run_in_ultra(self):
        main = self.ultra_mini_verifying()
        self.refused("this change ran in ultra: the operator approves the results (sdd.py approve results)",
                     "advance", "verified")
        self.assertEqual(self.status_of(main), "verifying")


    def test_REQ_APR_007_N2_archive_refuses_a_mini_change_run_in_ultra_still_at_verifying(self):
        main = self.ultra_mini_verifying()
        self.repo.run("advance", "verified")  # refused (REQ-APR-007.N1)
        self.refused("archive needs a verified change (status is 'verifying')", "archive")
        self.assertEqual(self.status_of(main), "verifying")
        self.assertFalse((self.repo.root / "specs/archive" / self.cid).exists())
        # no capability spec changed: refused() compares snapshots of the whole repository

    def test_REQ_APR_007_B1_advance_verified_still_works_for_a_mini_change_not_run_in_ultra(self):
        main = self.plain_mini_verifying()
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(main), "verified")

    def test_REQ_APR_007_N9_a_standard_change_run_in_ultra_keeps_its_own_advance_verified_refusal(self):
        main = self.ultra_standard_verifying()
        out = self.refused("standard changes need the operator's results approval: sdd.py approve results",
                           "advance", "verified")
        self.assertNotIn("this change ran in ultra", out)
        self.assertEqual(self.status_of(main), "verifying")

    def test_REQ_APR_007_B4_advance_implementing_from_verifying_is_not_refused_in_ultra(self):
        main = self.ultra_mini_verifying()
        code, out = self.repo.run("advance", "implementing")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(main), "implementing")


    def test_REQ_APR_007_N8_check_reports_the_missing_results_row_at_verified(self):
        main = self.ultra_mini_verifying()
        main.write_text(sdd.set_front_matter(main.read_text(), "status", "verified"))  # set by hand
        self.assertEqual(self.results_rows(main), [])
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        self.assertIn("status is 'verified' but no results approval is recorded in ## Approvals", out)
        self.assertEqual(snapshot(self.repo.root), before, "check changed a file")


    def test_REQ_APR_007_N3_archive_refuses_a_hand_set_verified_change_run_in_ultra_with_no_results_row(self):
        main = self.ultra_mini_verifying()
        main.write_text(sdd.set_front_matter(main.read_text(), "status", "verified"))  # set by hand
        out = self.refused("archive refused: the verify check fails", "archive")
        self.assertIn("status is 'verified' but no results approval is recorded in ## Approvals", out)
        self.assertTrue(main.exists())
        self.assertFalse((self.repo.root / "specs/archive" / self.cid).exists())
        # no capability spec changed: refused() compares snapshots of the whole repository

    def test_REQ_APR_007_B2_check_at_verifying_does_not_ask_for_the_results_row(self):
        main = self.ultra_mini_verifying()
        self.assertEqual(self.status_of(main), "verifying")
        code, out = self.repo.run("check", "--stage", "verify")
        self.assertEqual(code, 0, out)
        self.assertNotIn("no results approval", out)

    def test_REQ_APR_007_N10_advance_verified_from_blocked_with_no_results_row_fails_the_verify_check(self):
        main = self.ultra_mini_verifying()
        self.repo.ok("advance", "blocked")
        self.assertIn("blocked_from: verifying", main.read_text())
        main.write_text(sdd.set_front_matter(main.read_text(), "blocked_from", "verified"))
        self.assertEqual(self.results_rows(main), [])
        self.refused("cannot mark verified: the verify check fails", "advance", "verified")
        self.assertEqual(self.status_of(main), "blocked")

    def test_REQ_APR_007_B3_a_change_run_in_ultra_blocked_from_verified_returns_with_advance_verified(self):
        main = self.ultra_mini_verifying()
        self.repo.ok("advance", "blocked")
        main.write_text(sdd.set_front_matter(main.read_text(), "blocked_from", "verified"))
        sdd.append_approval(main, "results", "findings accepted (operator)")
        self.repo.ok("check", "--stage", "verify")
        code, out = self.repo.run("advance", "verified")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(main), "verified")
        self.assertNotIn("blocked_from", main.read_text())


# ---------------------------------------------------------------- execution log (REQ-ORC-013)

LOG_HEADER = ("| Timestamp | Agent model | Effort level | Action | Result |\n"
              "| --- | --- | --- | --- | --- |\n")


class ExecutionLogTests(DefectGateBase):
    """REQ-ORC-013: every new change starts with an empty execution log."""

    def created(self, *args):
        self.repo.ok("new", *args)
        return self.repo.root / "specs/changes" / sorted(
            p.name for p in (self.repo.root / "specs/changes").iterdir() if p.is_dir())[-1]

    def standard_approved(self):
        """A standard change 0007-x at spec-approved, its spec unedited since approval."""
        self.repo.ok("new", "x", "--title", "X", "--size", "standard", "--capability", "duration=DUR")
        self.dir = self.repo.root / "specs/changes/0007-x"
        self.front = self.dir / "proposal.md"
        set_file_section(self.dir / "spec.md", "Requirements", VALID_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        set_file_section(self.dir / "clarifications.md", "Clarifications", ROUND_DONE)
        self.repo.ok("approve", "spec", "--evidence", "ok")

    def test_REQ_ORC_013_S1_S2_S4_new_writes_an_empty_execution_log_for_every_size_and_type(self):
        for scenario, size, kind in (("REQ-ORC-013.S1", "standard", "feature"),
                                     ("REQ-ORC-013.S2", "mini", "feature"),
                                     ("REQ-ORC-013.S4", "standard", "defect")):
            with self.subTest(scenario):
                self.setUp()
                code, out = self.repo.run("new", "parser", "--title", "Parser", "--capability", "parser=PAR",
                                          "--size", size, "--type", kind)
                self.assertEqual(code, 0, out)
                folder = self.repo.root / "specs/changes/0007-parser"
                self.assertTrue((folder / "execution-log.md").exists(), (size, kind, out))
                self.assertEqual((folder / "execution-log.md").read_text(), LOG_HEADER, (size, kind))
                self.assertIn("execution-log.md", out.splitlines()[0])
                if size == "mini":  # the scenario's Then: spec.md and execution-log.md (REQ-CHG-001: all 7)
                    self.assertTrue((folder / "spec.md").exists())
                    self.assertIn("spec.md", out.splitlines()[0])
                if kind == "defect":
                    self.assertIn("## Defect", (folder / "proposal.md").read_text())

    def test_REQ_ORC_013_N4_a_refused_new_leaves_no_change_folder_and_no_log(self):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("new", "Bad Slug", "--title", "x", "--capability", "parser=PAR")
        self.assertEqual(code, 1, out)
        self.assertIn("invalid slug", out)
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertFalse(list((self.repo.root / "specs/changes").glob("*x*/execution-log.md")))
        self.assertFalse(list((self.repo.root / "specs/changes").rglob("execution-log.md")))

    def test_REQ_ORC_013_S3_archive_carries_the_log_with_the_folder_byte_for_byte(self):
        self.standard_verifying()
        log = LOG_HEADER + "".join(f"| 2026-12-0{i % 9 + 1}T10:00 | opus | high | step {i} | ok |\n" for i in range(12))
        (self.dir / "execution-log.md").write_text(log)
        self.repo.ok("approve", "results", "--evidence", "ok (operator)")
        code, out = self.repo.run("archive")
        self.assertEqual(code, 0, out)
        archived = self.repo.root / "specs/archive/0007-x/execution-log.md"
        self.assertEqual(archived.read_bytes(), log.encode())
        self.assertFalse((self.dir).exists())

    def test_REQ_ORC_013_N1_rows_added_to_the_log_after_approval_are_no_amendment(self):
        self.standard_approved()
        self.assertTrue((self.dir / "execution-log.md").exists())
        with open(self.dir / "execution-log.md", "a") as f:
            f.write("".join(f"| t{i} | m | e | a | r |\n" for i in range(3)))
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertNotIn("amend", out)
        code, out = self.repo.run("next")
        self.assertNotIn("amend", out)

    def test_REQ_ORC_013_N2_a_malformed_log_row_is_read_by_no_check(self):
        self.repo.ok("new", "x", "--title", "X", "--size", "standard", "--capability", "duration=DUR")
        self.dir = self.repo.root / "specs/changes/0007-x"
        set_file_section(self.dir / "spec.md", "Requirements", VALID_REQS)
        set_file_section(self.dir / "spec.md", "Known gaps", "- None\n")
        set_file_section(self.dir / "clarifications.md", "Clarifications", ROUND_DONE)
        with open(self.dir / "execution-log.md", "a") as f:
            f.write("| only | two cells Verdict: GAPS |\n")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", "spec")
        self.assertEqual(code, 0, out)
        self.assertNotIn("execution-log", out)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_ORC_013_N3_a_deleted_log_does_not_stop_approve_results_and_is_not_recreated(self):
        self.standard_verifying()
        self.assertTrue((self.dir / "execution-log.md").exists())  # written by new
        (self.dir / "execution-log.md").unlink()
        code, out = self.repo.run("approve", "results", "--evidence", "ok (operator)")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.status_of(), "verified")
        self.assertFalse((self.dir / "execution-log.md").exists())

    def test_REQ_ORC_013_B1_a_change_created_before_this_version_checks_clean_and_no_log_is_created(self):
        self.standard_approved()
        self.assertTrue((self.dir / "execution-log.md").exists())  # written by new
        (self.dir / "execution-log.md").unlink()
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 0, out)
        self.assertNotIn("execution-log", out)
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertFalse((self.dir / "execution-log.md").exists())


# ---------------------------------------------------------------- agent rules (REQ-ORC-014)

OLD_RULE = ("- When something breaks: stop, analyze, think, plan, execute. No blind\n"
            "  retries. After two failed fixes for the same problem, report to the operator.\n")
SECTION_140 = (
    "<!-- sdd:begin -->\n## Spec-driven development (SDD)\n\n"
    "This repository uses SDD. Specs in `specs/` are the contract for behavior.\n\n"
    "- Don't change behavior without an approved change in `specs/changes/`\n"
    "  (status `planned` or later). Tiny fixes are the exception, but a behavior\n"
    "  change still needs a failing test first.\n"
    "- Tests name the scenario they prove, e.g. `test_REQ_CHK_007_N1_invalid_email`.\n"
    "- Current behavior: `specs/capabilities/`. Project rules and assurance level:\n"
    "  `specs/constitution.md`.\n" + OLD_RULE +
    "- Work on changes with the `sdd` skill: `/sdd` in Claude Code, `$sdd` in Codex.\n"
    "<!-- sdd:end -->\n")
NEW_RULE = ("When something breaks: stop, analyze, replan, execute. No blind retries and no brute "
            "force through a defect. After 5 analyses of the same problem, ask the operator for help. "
            "Report every workaround in the findings.")


class AgentsRuleTests(Base):
    """REQ-ORC-014: init writes the replan rule in the SDD section of AGENTS.md."""

    def section(self):
        text = (self.repo.root / "AGENTS.md").read_text()
        return " ".join(text.split())

    def test_REQ_ORC_014_S1_S2_init_writes_the_new_break_rule_on_a_fresh_folder_and_refreshes_a_140_section(self):
        with self.subTest("REQ-ORC-014.S1"):
            self.repo.ok("init", "--assurance", "internal")
            fresh = self.section()
            self.assertIn(NEW_RULE, fresh)
            self.assertNotIn("two failed fixes", fresh)
        with self.subTest("REQ-ORC-014.S2"):
            self.setUp()
            self.repo.write("AGENTS.md", "# My project\n\n" + SECTION_140 + "\nAfter the section.\n")
            self.repo.write("CLAUDE.md", "@AGENTS.md\n")
            self.init()
            self.repo.ok("init", "--assurance", "internal", "--force")
            text = (self.repo.root / "AGENTS.md").read_text()
            self.assertIn(NEW_RULE, " ".join(text.split()))
            self.assertNotIn("two failed fixes", text)
            self.assertTrue(text.startswith("# My project\n\n<!-- sdd:begin -->"), text)
            self.assertTrue(text.endswith("<!-- sdd:end -->\n\nAfter the section.\n"), text)
            self.assertEqual((self.repo.root / "CLAUDE.md").read_text().count("@AGENTS.md"), 1)

    def test_REQ_ORC_014_N1_init_without_force_leaves_a_140_agents_file_unchanged(self):
        self.init()
        self.repo.write("AGENTS.md", SECTION_140)
        before = (self.repo.root / "AGENTS.md").read_bytes()
        code, out = self.repo.run("init", "--assurance", "internal")
        self.assertEqual(code, 1, out)
        self.assertIn("already initialized", out)
        self.assertEqual((self.repo.root / "AGENTS.md").read_bytes(), before)

    def test_REQ_ORC_014_B1_init_force_appends_one_section_when_the_markers_are_missing(self):
        self.init()
        old = "# Notes\nAfter two failed fixes, report\n"
        self.repo.write("AGENTS.md", old)
        self.repo.ok("init", "--assurance", "internal", "--force")
        text = (self.repo.root / "AGENTS.md").read_text()
        self.assertTrue(text.startswith(old), text)
        self.assertEqual(text.count("<!-- sdd:begin -->"), 1)
        self.assertIn(NEW_RULE, " ".join(text.split()))


# ---------------------------------------------------------------- stakeholder input (REQ-STK-001 to REQ-STK-006)

HOLD = ("hold", "a booking kept for 15 minutes", "product owner")


class StakeholderBase(TermsBase):
    """The S1 draft of 0033's scenarios (here 0001-x) and the doubles of a stakeholder round."""

    def s1(self, terms=(HOLD,)):
        """A standard feature draft with covered topics, an Intent and a Scope with text, no marker and
        no "intent" row; with a Terms table holding `terms` (none: no Terms section)."""
        self.standard()
        main = self.repo.main_file(self.cid)
        set_file_section(main, "Intent", INTENT_TEXT)
        set_file_section(main, "Scope", SCOPE_TEXT)
        if terms:
            self.set_terms(self.cid, terms_table(*terms))
        return main

    def folder(self):
        return self.repo.change_dir(self.cid)

    def interview(self):
        return self.folder() / "stakeholders" / "interview.md"

    def ret(self, label, points, change=None, extra=""):
        """Write a return file into a "download" folder outside the repository; return its path."""
        download = Path(tempfile.mkdtemp(prefix="download-"))
        self.addCleanup(shutil.rmtree, download, True)
        lines = ["# Stakeholder return", f"Change: {change or self.cid}", f"Stakeholder: {label}", "",
                 "## Points", *(f"- P{n} {text}" for n, text in enumerate(points, 1))]
        path = download / f"{label}.md"
        path.write_text("\n".join(lines) + "\n" + extra)
        return path

    def table(self, *rows):
        """Write `## Stakeholder input` holding the (point, input, disposition) rows, after Terms or Topics."""
        main = self.repo.main_file(self.cid)
        text = re.sub(r"^## Stakeholder input\n.*?(?=^## )", "", main.read_text(), flags=re.S | re.M)
        name = "Terms" if "\n## Terms\n" in text else "Topics"
        pattern = re.compile(rf"(^## {name}\n.*?)(?=^## )", re.S | re.M)
        body = "| Point | Input | Disposition |\n| --- | --- | --- |\n" + "".join(
            "| " + " | ".join(row) + " |\n" for row in rows)
        main.write_text(pattern.sub(lambda m: m.group(1) + "## Stakeholder input\n" + body + "\n", text, count=1))

    def close_round(self, evidence="All returns are in (product owner, chat)"):
        """`stakeholders close` with the product owner's words (REQ-STK-007): the round's cut-off."""
        return self.repo.ok("stakeholders", "close", "--evidence", evidence)

    def refused_nothing_written(self, error, before):
        """Exit 1 with the error, no stakeholders folder, every file as it was (`before`: a snapshot)."""
        code, out = self.repo.run("stakeholders", "interview")
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {error}", out)
        self.assertFalse((self.folder() / "stakeholders").exists())
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def constitution(self):
        return self.repo.root / "specs" / "constitution.md"

    def vision(self, body):
        """Set the constitution's Vision body (None removes the heading)."""
        constitution_sections(self.constitution(), Vision=body)

    def living(self, name, prefix, titles, extra=""):
        """Write specs/capabilities/<name>/spec.md: one requirement block per title, then `extra`."""
        path = self.repo.root / "specs" / "capabilities" / name / "spec.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        blocks = "".join(f"### REQ-{prefix}-{n:03d} {title}\nThe system shall {title.lower()}.\n\n"
                         for n, title in enumerate(titles, 1))
        path.write_text(f"---\ncapability: {name}\nprefix: {prefix}\n---\n\n# Capability: {name}\n\n"
                        f"## Requirements\n\n{blocks}{extra}")
        return path

    def names(self, value):
        """Set the change's `capabilities:` front-matter line to `value`."""
        main = self.repo.main_file(self.cid)
        main.write_text(re.sub(r"^capabilities:.*$", f"capabilities: {value}".rstrip(), main.read_text(),
                               count=1, flags=re.M))

    def s5(self, vision="A booking service for small venues and their customers."):
        """The S5 draft: the S1 draft naming checkout=CHK, the Vision `vision`, and the living spec
        checkout holding "Pay by card" then "Refund a guest order"."""
        main = self.s1()
        self.names("checkout=CHK")
        self.vision(vision)
        self.living("checkout", "CHK", ["Pay by card", "Refund a guest order"])
        return main

    def instructions(self):
        """The interview file's text from `## Interview instructions` to `## Intent`, lower-cased."""
        text = self.interview().read_text()
        return text[text.index("## Interview instructions"):text.index("\n## Intent\n")].lower()


class StakeholderContextTests(StakeholderBase):
    """REQ-STK-001: the interview file carries the Vision and the current behavior of the named capabilities."""

    def run_ok(self):
        code, out = self.repo.run("stakeholders", "interview")
        self.assertEqual(code, 0, out)
        return out, self.interview().read_text().splitlines()

    def at(self, lines, line):
        """The index of the whole line `line` in `lines`, asserted present."""
        self.assertIn(line, lines)
        return lines.index(line)

    def test_REQ_STK_001_S5_B7_vision_and_current_behavior_after_the_terms(self):
        with self.subTest("REQ-STK-001.S5"):
            self.s5()
            unchanged = {p: p.read_bytes() for p in
                         (self.constitution(), self.repo.root / "specs/capabilities/checkout/spec.md")}
            out, lines = self.run_ok()
            self.assertEqual(out.strip(), f"{self.cid}: wrote specs/changes/{self.cid}/stakeholders/interview.md: "
                                          "send it to each stakeholder")
            terms = self.at(lines, "## Terms")
            vision = self.at(lines, "## Vision")
            self.assertGreater(vision, terms)
            self.assertEqual(lines[vision + 1], "A booking service for small venues and their customers.")
            current = self.at(lines, "## Current behavior (checkout)")
            self.assertGreater(current, vision)
            self.assertEqual(lines[current + 1:current + 3], ["- Pay by card", "- Refund a guest order"])
            text = "\n".join(lines)
            self.assertNotIn("REQ-CHK-001", text)
            self.assertNotIn("REQ-CHK-002", text)
            self.assertEqual({p: p.read_bytes() for p in unchanged}, unchanged)

        with self.subTest("REQ-STK-001.B7"):
            self.fresh()
            self.s5(vision="A booking service.\n<!-- draft wording -->")
            _, lines = self.run_ok()
            vision = self.at(lines, "## Vision")
            self.assertEqual(lines[vision + 1], "A booking service.")
            self.assertNotIn("draft wording", "\n".join(lines))

    def no_heading(self, lines, prefix):
        """No whole line of interview.md starts with `prefix` (instruction prose naming a part never matches)."""
        self.assertEqual([line for line in lines if line.startswith(prefix)], [])

    def test_REQ_STK_001_B5_B6_B8_a_declined_empty_or_missing_vision_gives_no_part(self):
        with self.subTest("REQ-STK-001.B5"):
            self.s5(vision="Declined.")
            _, lines = self.run_ok()
            self.no_heading(lines, "## Vision")
            self.assertNotIn("Declined.", "\n".join(lines))
            self.at(lines, "## Current behavior (checkout)")

        with self.subTest("REQ-STK-001.B6"):
            self.fresh()
            self.s5(vision="<!-- fill in at init -->")
            _, lines = self.run_ok()
            self.no_heading(lines, "## Vision")
            self.assertNotIn("fill in at init", "\n".join(lines))

        with self.subTest("REQ-STK-001.B8"):
            self.fresh()
            self.s5(vision=None)
            _, lines = self.run_ok()
            self.no_heading(lines, "## Vision")
            self.at(lines, "## Current behavior (checkout)")

    def test_REQ_STK_001_S6_B9_B10_B11_current_behavior_per_capability(self):
        with self.subTest("REQ-STK-001.S6"):
            self.s5()
            self.living("accounts", "ACC", ["Sign in"])
            self.names("checkout=CHK, accounts=ACC")
            _, lines = self.run_ok()
            first = self.at(lines, "## Current behavior (checkout)")
            self.assertEqual(lines[first + 1:first + 3], ["- Pay by card", "- Refund a guest order"])
            second = self.at(lines, "## Current behavior (accounts)")
            self.assertGreater(second, first)
            self.assertEqual(lines[second + 1], "- Sign in")

        with self.subTest("REQ-STK-001.B9"):
            self.fresh()
            self.s1()
            self.names("gift-cards=GFT")
            _, lines = self.run_ok()
            self.no_heading(lines, "## Current behavior")
            self.assertFalse((self.repo.root / "specs" / "capabilities" / "gift-cards").exists())

        with self.subTest("REQ-STK-001.B10"):
            self.fresh()
            self.s5()
            self.living("checkout", "CHK", [], extra="<!--\n### REQ-CHK-009 Old rule\nThe system shall x.\n-->\n")
            _, lines = self.run_ok()
            self.no_heading(lines, "## Current behavior")
            self.assertNotIn("Old rule", "\n".join(lines))

        with self.subTest("REQ-STK-001.B11"):
            self.fresh()
            self.s5()
            self.names("")
            out, lines = self.run_ok()
            self.at(lines, "## Vision")
            self.no_heading(lines, "## Current behavior")
            self.assertNotIn("error", out)

    def test_REQ_STK_001_S7_S3_a_second_run_rewrites_the_context_from_the_current_text(self):
        with self.subTest("REQ-STK-001.S7"):
            self.s5()
            self.run_ok()
            self.living("checkout", "CHK", ["Pay by card", "Refund a guest order", "Pay by voucher"])
            _, lines = self.run_ok()
            current = self.at(lines, "## Current behavior (checkout)")
            self.assertEqual(lines[current + 1:current + 4],
                             ["- Pay by card", "- Refund a guest order", "- Pay by voucher"])

        with self.subTest("REQ-STK-001.S3"):
            self.fresh()
            main = self.s1()
            self.run_ok()
            set_file_section(main, "Scope", "- In: hours and minutes\n- Out: days\n")
            before = snapshot(self.repo.root)
            _, lines = self.run_ok()
            self.assertIn("- Out: days", lines)
            self.assertNotIn("- Out: seconds", lines)
            after = snapshot(self.repo.root)
            changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
            self.assertEqual(changed, [f"specs/changes/{self.cid}/stakeholders/interview.md"])

    def test_REQ_STK_001_N12_a_malformed_capabilities_line_is_refused(self):
        self.s5()
        self.names("Check Out=CHK")
        self.refused_nothing_written("capability name 'Check Out' must use lowercase letters, digits and hyphens",
                                     snapshot(self.repo.root))

    def unreadable(self, path):
        """Make `path` unreadable until the test ends; skip the test as root, who reads it anyway."""
        if os.geteuid() == 0:
            self.skipTest("root reads an unreadable file")
        mode = path.stat().st_mode
        self.addCleanup(os.chmod, path, mode)
        os.chmod(path, 0)

    def refused_unreadable(self, path, error):
        """`stakeholders interview` refuses with `error` while `path` is unreadable (never a traceback)."""
        self.unreadable(path)
        try:
            code, out = self.repo.run("stakeholders", "interview")
        except OSError as exc:
            self.fail(f"a traceback instead of the error: {exc!r}")
        finally:
            os.chmod(path, 0o644)
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {error}", out)
        return out

    def test_REQ_STK_001_N13_an_unreadable_living_spec_is_refused(self):
        self.s5()
        self.run_ok()
        living = self.repo.root / "specs" / "capabilities" / "checkout" / "spec.md"
        before = snapshot(self.repo.root)
        self.refused_unreadable(living, "interview file not written: cannot read specs/capabilities/checkout/spec.md")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_STK_001_N14_an_unreadable_constitution_is_refused(self):
        self.s1()
        before = snapshot(self.repo.root)
        self.refused_unreadable(self.constitution(), "interview file not written: cannot read specs/constitution.md")
        self.assertFalse((self.folder() / "stakeholders").exists())
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_STK_001_N15_a_read_error_comes_before_the_intent_check(self):
        main = self.s5()
        set_file_section(main, "Intent", "<!-- why the change, for whom -->\n")
        before = snapshot(self.repo.root)
        out = self.refused_unreadable(self.repo.root / "specs" / "capabilities" / "checkout" / "spec.md",
                                      "interview file not written: cannot read specs/capabilities/checkout/spec.md")
        self.assertNotIn("Intent", out)
        self.assertFalse((self.folder() / "stakeholders").exists())
        self.assertEqual(snapshot(self.repo.root), before)


class StakeholderInstructionTests(StakeholderBase):
    """REQ-STK-008 to REQ-STK-010: the shipped interview instructions hold the phrases their scenarios quote
    (case ignored; the wording around them is free and is checked by review and the next pilot)."""

    def text(self):
        """The instructions of the S1 draft's interview file, lower-cased, line breaks folded to one space
        (a phrase the template wraps across two lines is still found)."""
        self.s1()
        self.repo.ok("stakeholders", "interview")
        return " ".join(self.instructions().split())

    def holds(self, text, *phrases):
        for phrase in phrases:
            self.assertIn(phrase.lower(), text, phrase)

    def test_REQ_STK_008_S1_REQ_STK_001_S1_the_model_recommendation_comes_before_the_first_step(self):
        text = self.text()
        first = text.index("### ")
        self.holds(text[:first], "most capable model", "extended thinking", "reasoning effort", "small or fast")
        lines = self.interview().read_text().splitlines()
        self.assertEqual(lines[lines.index("## Interview instructions") + 1:].count(f"Change: {self.cid}"), 1)

    def test_REQ_STK_009_S1_S2_S3_behavior_questions_in_the_apps_context_and_the_checklist(self):
        text = self.text()
        with self.subTest("REQ-STK-009.S1"):
            self.holds(text, "from the project's specs", "what the app already does")

        with self.subTest("REQ-STK-009.S2"):
            self.holds(text, "what it must never do", "a recent situation")
            first = text.index("checklist")
            self.assertLess(text.index("what it must never do"), first)
            self.assertLess(text.index("a recent situation"), first)

        with self.subTest("REQ-STK-009.S3"):
            self.holds(text, "checklist", "near the end")
            start = text.index("checklist")
            end = text.find("### ", start)
            block = text[start:end if end != -1 else None]
            self.holds(block, "matters most", "missing", "change", "never happen", "success", "constraints",
                       "open question", "anything else")

    OLD_EXAMPLES = ("Faster checkout means fewer calls to us about lost carts",
                    "Refunds for guest orders are not mentioned",
                    "Guests should not be able to pay on delivery",
                    "A guest's card is charged twice",
                    "Support gets no more calls than today",
                    "The payment provider's contract ends in March")

    def test_REQ_STK_009_S4_to_S8_examples_from_the_context_reactions_coverage_and_depth(self):
        text = self.text()
        with self.subTest("REQ-STK-009.S4"):
            self.holds(text, "never a random use case", "finance", "support", "store-ops", "the finance lead")
            for sentence in self.OLD_EXAMPLES:
                self.assertNotIn(sentence.lower(), text, sentence)

        with self.subTest("REQ-STK-009.S5"):
            self.holds(text, "react to", "in their own words")

        with self.subTest("REQ-STK-009.S6"):
            self.holds(text, "already covered by", "changed to")

        with self.subTest("REQ-STK-009.S8"):
            self.holds(text, "partial", "recorded as given", "never say the app lacks")

        with self.subTest("REQ-STK-009.S7"):
            self.holds(text, "when X happens, the app should Y", "exact values")
            self.assertNotIn("don't ask for rules", text)

    def test_REQ_STK_009_B1_no_context_part_and_the_examples_come_from_the_intent_and_the_scope(self):
        self.s1()
        self.names("gift-cards=GFT")
        self.vision("declined")
        self.repo.ok("stakeholders", "interview")
        lines = self.interview().read_text().splitlines()
        self.assertEqual([line for line in lines if line.startswith(("## Vision", "## Current behavior"))], [])
        self.holds(" ".join(self.instructions().split()), "from the Intent and the Scope")

    def test_REQ_STK_010_S1_to_S5_follow_up_depth_left_open_two_readings_and_coverage(self):
        text = self.text()
        with self.subTest("REQ-STK-010.S1"):
            self.holds(text, "follow-up", "how deep")

        with self.subTest("REQ-STK-010.S2"):
            self.holds(text, "one or two follow-ups", "later in the interview")

        with self.subTest("REQ-STK-010.S3"):
            self.holds(text, "left open", "never drop")

        with self.subTest("REQ-STK-010.S4"):
            self.holds(text, "read two ways")

        with self.subTest("REQ-STK-010.S5"):
            self.holds(text, "covered, skipped or left open", "read the list back")
            self.assertLess(text.index("covered, skipped or left open"), text.index("read the list back"))
            self.assertEqual(text.count("read the list back"), 1)

    def test_REQ_STK_010_B1_a_return_with_a_left_open_point_is_stored_unchanged(self):
        self.s1()
        self.repo.ok("stakeholders", "interview")
        given = self.ret("finance", ["Refunds for guest orders work like member refunds",
                                     "Left open: refunds of gift card orders"])
        out = self.repo.ok("stakeholders", "return", str(given))
        self.assertEqual(out.strip(), f"{self.cid}: stored the return of finance (2 points)")
        self.assertEqual((self.folder() / "stakeholders" / "returns" / "finance.md").read_bytes(),
                         given.read_bytes())


class StakeholderInterviewTests(StakeholderBase):
    """REQ-STK-001, REQ-STK-002: stakeholders interview writes the interview file of the active change."""

    def test_REQ_STK_001_S1_S2_stakeholders_interview_writes_the_file_and_leaves_the_change(self):
        with self.subTest("REQ-STK-001.S1"):
            self.s1()  # S1: a standard feature draft with a term
            before = {name: (self.folder() / name).read_bytes() for name in os.listdir(self.folder())}
            code, out = self.repo.run("stakeholders", "interview")
            self.assertEqual(code, 0, out)
            self.assertEqual(out.strip(), f"{self.cid}: wrote specs/changes/{self.cid}/stakeholders/interview.md: "
                                          "send it to each stakeholder")
            self.assertTrue(self.interview().is_file())
            text = self.interview().read_text()
            lines = text.splitlines()
            self.assertEqual(lines[0], f"# Stakeholder interview — {self.cid}: X")
            start = lines.index("## Interview instructions")
            self.assertIn(f"Change: {self.cid}", lines[start + 1:])
            self.assertIn(INTENT_TEXT.strip(), text)
            for line in SCOPE_TEXT.splitlines():
                self.assertIn(line, lines)
            for name, answer, _ in COVERED_ROWS:
                if name != "stakeholders":
                    self.assertIn(f"| {name} | {answer} |", lines)
            self.assertIn("| hold | a booking kept for 15 minutes |", lines)
            self.assertEqual({name: (self.folder() / name).read_bytes() for name in before}, before)
            self.assertEqual(sorted(os.listdir(self.folder())), sorted([*before, "stakeholders"]))

        with self.subTest("REQ-STK-001.S2"):
            self.fresh()  # S2: a mini hardening draft
            self.mini(kind="hardening")
            spec = self.repo.main_file(self.cid)
            set_file_section(spec, "Intent", INTENT_TEXT)
            set_file_section(spec, "Scope", SCOPE_TEXT)
            spec_before = spec.read_bytes()
            code, out = self.repo.run("stakeholders", "interview")
            self.assertEqual(code, 0, out)
            self.assertTrue(self.interview().is_file())
            text = self.interview().read_text()
            self.assertIn(INTENT_TEXT.strip(), text)
            for line in SCOPE_TEXT.splitlines():
                self.assertIn(line, text.splitlines())
            self.assertEqual(spec.read_bytes(), spec_before)

    def spec_approved(self, defect=False):
        """A standard change 0001-x at spec-approved with no "intent" row (a defect change or a feature one)."""
        main = self.s1() if not defect else self.standard(kind="defect") and self.repo.main_file(self.cid)
        main.write_text(sdd.set_front_matter(main.read_text(), "status", "spec-approved"))
        return main

    def test_REQ_STK_001_N10_a_defect_change_at_spec_approved_gets_the_status_error(self):
        main = self.spec_approved(defect=True)
        before = snapshot(self.repo.root)
        self.refused_nothing_written("change is 'spec-approved': a stakeholder round applies to an open change "
                                     "(draft or clarifying)", before)
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "spec-approved")

    def test_REQ_STK_001_N4_a_feature_change_at_spec_approved_gets_the_status_error(self):
        main = self.spec_approved()
        before = snapshot(self.repo.root)
        out = self.refused_nothing_written("change is 'spec-approved': a stakeholder round applies to an open "
                                           "change (draft or clarifying)", before)
        self.assertEqual(out.strip().splitlines(), [out.strip().splitlines()[0]], out)
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "spec-approved")

    def test_REQ_STK_001_N3_a_round_after_approve_intent_is_refused(self):
        main = self.s1()
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        before = snapshot(self.repo.root)
        self.refused_nothing_written("the intent is already approved: a stakeholder round comes before the "
                                     "intent approval", before)
        self.assertEqual([c for c in sdd.approval_rows(main.read_text()) if c[0] == "intent"].__len__(), 1)

    def test_REQ_STK_001_N5_a_defect_draft_is_refused(self):
        main = self.standard(kind="defect") and self.repo.main_file(self.cid)
        set_file_section(main, "Intent", INTENT_TEXT)
        set_file_section(main, "Scope", SCOPE_TEXT)
        set_file_section(main, "Defect", DEFECT)
        before = snapshot(self.repo.root)
        self.refused_nothing_written("a stakeholder round is for feature and hardening changes", before)

    def test_REQ_STK_001_N1_an_intent_holding_only_the_template_comment_is_refused(self):
        main = self.s1()
        set_file_section(main, "Intent", "<!-- the template comment -->\n")
        out = self.refused_nothing_written("interview file not written: the Intent section is empty",
                                           snapshot(self.repo.root))
        self.assertNotIn("the Scope section is empty", out)

    def test_REQ_STK_001_N2_a_scope_holding_only_the_template_comment_is_refused(self):
        main = self.s1()
        set_file_section(main, "Scope", "<!-- the template comment -->\n")
        self.refused_nothing_written("interview file not written: the Scope section is empty",
                                     snapshot(self.repo.root))

    def test_REQ_STK_001_N7_an_uncovered_interview_is_refused_with_its_topic_line(self):
        main = self.s1()
        self.repo.set_topics(self.cid, covered_except("must-never"))
        out = self.refused_nothing_written("interview file not written: the interview is not covered",
                                           snapshot(self.repo.root))
        self.assertIn("topic must-never is not covered: answer it or write N/A: <reason>", out.splitlines())

    def test_REQ_STK_001_N8_a_change_with_no_topics_section_is_refused(self):
        self.s1()
        self.repo.set_topics(self.cid, None)
        out = self.refused_nothing_written("interview file not written: the interview is not covered",
                                           snapshot(self.repo.root))
        self.assertIn("missing '## Topics' section: record the proposal interview", out.splitlines())


PRIVATE_ERROR = "interview file not written: remove the private details first"


class StakeholderPrivateTests(StakeholderBase):
    """REQ-STK-002: the interview file never carries private details."""

    def finding_lines(self, out):
        return [line for line in out.splitlines() if line.startswith("private detail in ")]

    def refused_private(self, *lines):
        """Exit 1 with exactly these finding lines and the private-details error, nothing written."""
        out = self.refused_nothing_written(PRIVATE_ERROR, snapshot(self.repo.root))
        self.assertEqual(self.finding_lines(out), list(lines), out)
        return out

    def test_REQ_STK_002_N1_a_path_in_the_scope_is_refused(self):
        set_file_section(self.s1(), "Scope", "- logs under /Users/ana/app/logs\n")
        self.refused_private("private detail in Scope: /Users/ana/app/logs")

    def test_REQ_STK_002_N7_etc_hosts_in_the_scope_is_refused(self):
        set_file_section(self.s1(), "Scope", "- edit /etc/hosts\n")
        self.refused_private("private detail in Scope: /etc/hosts")

    def test_REQ_STK_002_N8_a_path_in_backticks_is_refused_without_the_backticks(self):
        set_file_section(self.s1(), "Scope", "- logs in `/Users/ana/app`\n")
        self.refused_private("private detail in Scope: /Users/ana/app")

    def test_REQ_STK_002_N2_a_home_folder_path_in_the_intent_is_refused(self):
        set_file_section(self.s1(), "Intent", "see ~/notes/checkout.txt\n")
        self.refused_private("private detail in Intent: ~/notes/checkout.txt")

    def test_REQ_STK_002_N3_a_drive_path_in_a_topic_answer_is_refused(self):
        self.s1()
        self.repo.set_topics(self.cid, covered_except(replace={
            "today": ("today", "C:\\work\\orders.xlsx", "product owner")}))
        self.refused_private("private detail in Topics: C:\\work\\orders.xlsx")

    def test_REQ_STK_002_N4_an_email_address_in_a_topic_answer_is_refused(self):
        self.s1()
        self.repo.set_topics(self.cid, covered_except(replace={
            "users": ("users", "ask ana@example.com", "product owner")}))
        self.refused_private("private detail in Topics: ana@example.com")

    def test_REQ_STK_002_N5_a_fenced_code_block_in_the_intent_is_refused(self):
        set_file_section(self.s1(), "Intent", "Reports must add up.\n\n```\nSELECT * FROM orders\nWHERE 1\n```\n")
        self.refused_private('private detail in Intent: fenced code block "SELECT * FROM orders"')

    def test_REQ_STK_002_N9_N11_a_private_detail_in_the_vision_is_refused(self):
        with self.subTest("REQ-STK-002.N9"):
            self.s1()
            self.vision("notes in /Users/ana/vision")
            self.refused_private("private detail in Vision: /Users/ana/vision")

        with self.subTest("REQ-STK-002.N11"):
            self.fresh()
            self.s1()
            self.vision("Deploys are simple.\n\n```\nmake deploy\n## not a heading\nmake test\n```\n\nDone.")
            self.refused_private('private detail in Vision: fenced code block "make deploy"')

            self.fresh()  # a "## " line inside the fence neither ends the Vision nor hides the block's first line
            self.s1()
            self.vision("Deploys are simple.\n\n```\n## deploy notes\nmake deploy\n```\n\nDone.")
            self.refused_private('private detail in Vision: fenced code block "## deploy notes"')

    def test_REQ_STK_002_N10_a_private_detail_in_a_requirement_title_is_refused(self):
        self.s5()
        living = self.living("checkout", "CHK", ["Export to ~/reports"])
        before = living.read_bytes()
        self.refused_private("private detail in Current behavior (checkout): ~/reports")
        self.assertEqual(living.read_bytes(), before)

    def test_REQ_STK_002_N12_a_detail_added_to_the_vision_after_a_first_run_refuses_the_second(self):
        self.s5()
        self.repo.ok("stakeholders", "interview")
        first = self.interview().read_bytes()
        self.vision("A booking service for small venues. Contact ops@example.com.")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("stakeholders", "interview")
        self.assertEqual(code, 1, out)
        self.assertEqual(self.finding_lines(out), ["private detail in Vision: ops@example.com"], out)
        self.assertIn(f"error: {PRIVATE_ERROR}", out)
        self.assertEqual(self.interview().read_bytes(), first)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_STK_002_B5_B6_harmless_slashes_pass_and_findings_of_two_parts_both_print(self):
        with self.subTest("REQ-STK-002.B5"):
            self.s5(vision="open 24/7 for venues")
            self.living("checkout", "CHK", ["Pay by card and/or voucher"])
            self.repo.ok("stakeholders", "interview")
            text = self.interview().read_text()
            self.assertIn("open 24/7 for venues", text)
            self.assertIn("- Pay by card and/or voucher", text.splitlines())

        with self.subTest("REQ-STK-002.B6"):
            self.fresh()
            main = self.s5()
            set_file_section(main, "Scope", "- logs in /Users/ana/app\n")
            self.living("checkout", "CHK", ["Export to ~/reports"])
            self.refused_private("private detail in Scope: /Users/ana/app",
                                 "private detail in Current behavior (checkout): ~/reports")

    def test_REQ_STK_002_B4_a_two_segment_product_route_is_refused_like_a_path(self):
        set_file_section(self.s1(), "Scope", "- the /api/orders endpoint\n")
        self.refused_private("private detail in Scope: /api/orders")

    def test_REQ_STK_002_B2_two_findings_in_one_scope_print_two_lines_and_one_error(self):
        set_file_section(self.s1(), "Scope", "- logs in /Users/ana/app and mail bo@example.com\n")
        out = self.refused_private("private detail in Scope: /Users/ana/app",
                                   "private detail in Scope: bo@example.com")
        self.assertEqual(out.count("error:"), 1, out)

    def test_REQ_STK_002_B1_B3_harmless_words_pass(self):
        main = self.s1()
        cases = {"REQ-STK-002.B1": "- and/or\n- `specs/changes` in backticks\n- see https://example.com/help\n",
                 "REQ-STK-002.B3": "- the /sdd propose command\n- the /checkout page\n- open 24/7\n"}
        for scenario, scope in cases.items():
            with self.subTest(scenario):
                set_file_section(main, "Scope", scope)
                code, out = self.repo.run("stakeholders", "interview")
                self.assertEqual(code, 0, out)
                self.assertEqual(self.finding_lines(out), [])
                self.assertTrue(self.interview().is_file())
                self.assertIn(scope.splitlines()[0], self.interview().read_text().splitlines())

    def test_REQ_STK_002_N6_a_refused_second_run_leaves_the_first_file_unchanged(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        first = self.interview().read_bytes()
        set_file_section(main, "Scope", SCOPE_TEXT + "- logs in /Users/ana/app\n")
        code, out = self.repo.run("stakeholders", "interview")
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {PRIVATE_ERROR}", out)
        self.assertEqual(self.interview().read_bytes(), first)

    def test_REQ_STK_001_N9_an_uncovered_interview_with_a_private_detail_prints_both_and_the_first_error(self):
        main = self.s1()
        self.repo.set_topics(self.cid, covered_except("must-never"))
        set_file_section(main, "Scope", "- logs under /Users/ana/app/logs\n")
        out = self.refused_nothing_written("interview file not written: the interview is not covered",
                                           snapshot(self.repo.root))
        self.assertIn("topic must-never is not covered: answer it or write N/A: <reason>", out.splitlines())
        self.assertIn("private detail in Scope: /Users/ana/app/logs", out.splitlines())
        self.assertNotIn(PRIVATE_ERROR, out)


class StakeholderInterviewWriteTests(StakeholderBase):
    """REQ-STK-001: the write of the interview file and what it carries."""

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root writes to a read-only folder")
    def test_REQ_STK_001_N6_a_read_only_change_folder_gives_the_write_error(self):
        main = self.s1()
        folder = self.folder()
        proposal = main.read_bytes()
        folder.chmod(0o555)
        self.addCleanup(folder.chmod, 0o755)
        code, out = self.repo.run("stakeholders", "interview")
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: cannot write specs/changes/{self.cid}/stakeholders/interview.md", out)
        self.assertFalse(self.interview().exists())
        self.assertFalse((folder / "stakeholders").exists())
        self.assertEqual(main.read_bytes(), proposal)

    def test_REQ_STK_001_S3_a_second_run_rewrites_the_file_from_the_current_scope(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        others = {k: v for k, v in snapshot(self.repo.root).items() if not k.endswith("stakeholders/interview.md")}
        set_file_section(main, "Scope", SCOPE_TEXT.replace("seconds", "days"))
        others[str(main.relative_to(self.repo.root))] = main.read_bytes()
        self.repo.ok("stakeholders", "interview")
        lines = self.interview().read_text().splitlines()
        self.assertIn("- Out: days", lines)
        self.assertNotIn("- Out: seconds", lines)
        now = {k: v for k, v in snapshot(self.repo.root).items() if not k.endswith("stakeholders/interview.md")}
        self.assertEqual(now, others)

    def test_REQ_STK_001_S4_an_interview_at_clarifying_keeps_the_status(self):
        main = self.s1()
        self.repo.ok("advance", "clarifying")
        self.repo.ok("stakeholders", "interview")
        self.assertTrue(self.interview().is_file())
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "clarifying")

    def test_REQ_STK_001_B1_sources_and_the_stakeholders_answer_never_reach_the_file(self):
        self.s1()
        self.repo.set_topics(self.cid, covered_except(replace={
            "stakeholders": ("stakeholders", "finance and support", "product owner"),
            "why": ("why", "the why answer", "ana@example.com"),
            "users": ("users", "the users answer", "Jo Rivera")}))
        self.repo.ok("stakeholders", "interview")
        text = self.interview().read_text()
        for word in ("finance and support", "ana@example.com", "Jo Rivera"):
            self.assertNotIn(word, text)
        self.assertIn("| why | the why answer |", text.splitlines())

    def test_REQ_STK_001_B2_no_terms_section_and_nothing_else_of_the_change_is_carried(self):
        main = self.s1(terms=())
        text = main.read_text()
        self.assertNotIn("## Terms", text)
        main.write_text(text.replace("## Open questions\n", "## Open questions\n- Q1 is the budget fixed?\n", 1))
        self.assertIn("Q1 is the budget fixed?", main.read_text())
        self.repo.ok("stakeholders", "interview")
        carried = self.interview().read_text()
        self.assertNotIn("## Terms", carried)
        for word in ("Q1 is the budget fixed?", "## Approvals", "## Open questions", "status:", "type: feature"):
            self.assertNotIn(word, carried)
        self.assertTrue(carried.startswith("# Stakeholder interview"))

    def test_REQ_STK_001_B3_an_html_comment_in_the_intent_is_not_carried(self):
        set_file_section(self.s1(), "Intent", INTENT_TEXT + "<!-- internal note -->\n")
        self.repo.ok("stakeholders", "interview")
        self.assertNotIn("internal note", self.interview().read_text())

    def test_REQ_STK_001_B4_an_open_marker_in_the_scope_is_carried_and_does_not_refuse(self):
        main = self.s1()
        set_file_section(main, "Scope", SCOPE_TEXT + "- [NEEDS CLARIFICATION: guests too?]\n")
        before = main.read_bytes()
        self.repo.ok("stakeholders", "interview")
        self.assertIn("- [NEEDS CLARIFICATION: guests too?]", self.interview().read_text().splitlines())
        self.assertEqual(main.read_bytes(), before)


def return_fingerprint(data: bytes) -> str:
    """The fingerprint the spec records for a return (FM35): sha256 of the text with CRLF and CR made LF and
    trailing whitespace stripped from each line, first 12 hex; computed here apart from sdd.py."""
    text = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256("\n".join(line.rstrip() for line in text.split("\n")).encode()).hexdigest()[:12]


class StakeholderReturnTests(StakeholderBase):
    """REQ-STK-003: stakeholders return stores a stakeholder's return file in the active change."""

    def stored(self, label):
        return self.folder() / "stakeholders" / "returns" / f"{label}.md"

    def test_REQ_STK_003_S1_B1_B3_a_return_is_stored_byte_for_byte_with_its_fingerprint(self):
        with self.subTest("REQ-STK-003.S1"):
            # S1: a return from finance with P1 and P2 in a download folder outside the repository
            main = self.s1()
            self.repo.ok("stakeholders", "interview")
            source = self.ret("finance", ["guests pay online", "refunds within a day"],
                              extra="A note with trailing spaces   \r\nThanks\r\n")
            given = source.read_bytes()
            code, out = self.repo.run("stakeholders", "return", str(source))
            self.assertEqual(code, 0, out)
            self.assertEqual(out.strip(), f"{self.cid}: stored the return of finance (2 points)")
            self.assertEqual(self.stored("finance").read_bytes(), given)
            fm = sdd.read_front_matter(main.read_text())
            self.assertEqual(fm.get("stakeholder_returns"), f"finance={return_fingerprint(given)}")
            self.assertNotEqual(return_fingerprint(given), hashlib.sha256(given).hexdigest()[:12])
            for name, data in snapshot(self.folder()).items():
                self.assertNotIn(str(source.parent).encode(), data, name)
                self.assertNotIn(source.parent.name.encode(), data, name)
            self.assertEqual(source.read_bytes(), given)
        with self.subTest("REQ-STK-003.B1 REQ-STK-003.B3"):
            # B1 and B3: a 40-character label with exactly one point, in a new repository
            self.fresh()
            main = self.s1()
            self.repo.ok("stakeholders", "interview")
            label = "a" * 40
            source = self.ret(label, ["guests pay online"])
            code, out = self.repo.run("stakeholders", "return", str(source))
            self.assertEqual(code, 0, out)
            self.assertEqual(out.strip(), f"{self.cid}: stored the return of {label} (1 points)")
            self.assertEqual(self.stored(label).read_bytes(), source.read_bytes())
            self.assertEqual(sdd.read_front_matter(main.read_text()).get("stakeholder_returns"),
                             f"{label}={return_fingerprint(source.read_bytes())}")


    def round(self):
        """The S1 draft after `stakeholders interview`; returns the main file."""
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        return main

    def raw(self, data, name="return.md"):
        """Write the given bytes into a "download" folder outside the repository; return its path."""
        download = Path(tempfile.mkdtemp(prefix="download-"))
        self.addCleanup(shutil.rmtree, download, True)
        path = download / name
        path.write_bytes(data)
        return path

    def refused(self, source, error, before=None):
        """Exit 1 with the error and no file of the repository changed; returns the output."""
        before = snapshot(self.repo.root) if before is None else before
        code, out = self.repo.run("stakeholders", "return", str(source))
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {error}", out)
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def recorded(self, main):
        """The labels recorded in the front matter, in storing order."""
        value = sdd.read_front_matter(main.read_text()).get("stakeholder_returns", "")
        return [item.split("=")[0].strip() for item in value.split(",") if item.strip()]

    def test_REQ_STK_003_S2_a_second_return_is_stored_beside_the_first(self):
        main = self.round()
        first = self.ret("finance", ["guests pay online", "refunds within a day"])
        self.repo.ok("stakeholders", "return", str(first))
        finance = self.stored("finance").read_bytes()
        second = self.ret("support", ["guests ask for a receipt"])
        code, out = self.repo.run("stakeholders", "return", str(second))
        self.assertEqual(code, 0, out)
        self.assertEqual(out.strip(), f"{self.cid}: stored the return of support (1 points)")
        self.assertEqual(self.stored("finance").read_bytes(), finance)
        self.assertEqual(self.stored("support").read_bytes(), second.read_bytes())
        self.assertEqual(self.recorded(main), ["finance", "support"])
        value = sdd.read_front_matter(main.read_text())["stakeholder_returns"]
        self.assertEqual([item.strip() for item in value.split(",")],
                         [f"finance={return_fingerprint(finance)}",
                          f"support={return_fingerprint(second.read_bytes())}"])

    def test_REQ_STK_003_N1_a_missing_return_file_cannot_be_read(self):
        self.round()
        self.refused("missing.md", "cannot read missing.md")
        self.assertFalse((self.folder() / "stakeholders" / "returns").exists())

    def test_REQ_STK_003_N12_a_folder_given_as_the_return_file_cannot_be_read(self):
        self.round()
        folder = Path(tempfile.mkdtemp(prefix="download-"))
        self.addCleanup(shutil.rmtree, folder, True)
        self.refused(folder, f"cannot read {folder}")

    def test_REQ_STK_003_N2_a_return_naming_another_change_is_refused(self):
        self.round()
        source = self.ret("finance", ["guests pay online"], change="0049-other")
        self.refused(source, f"the return file is for change 0049-other, not {self.cid}")

    def test_REQ_STK_003_N13_a_return_with_no_change_line_is_refused(self):
        self.round()
        source = self.raw(b"# Return\nStakeholder: finance\n- P1 guests pay online\n")
        self.refused(source, "the return file names no change")

    def test_REQ_STK_003_N3_a_return_with_no_stakeholder_line_is_refused(self):
        self.round()
        source = self.raw(f"# Return\nChange: {self.cid}\n- P1 guests pay online\n".encode())
        self.refused(source, "the return file names no stakeholder")

    def test_REQ_STK_003_N4_a_label_with_capitals_and_a_space_is_refused(self):
        self.round()
        source = self.ret("Finance Team", ["guests pay online"])
        self.refused(source, "stakeholder label 'Finance Team': use 1 to 40 lowercase letters, digits and hyphens")

    def test_REQ_STK_003_B2_a_41_character_label_is_refused(self):
        self.round()
        label = "a" * 41
        source = self.ret(label, ["guests pay online"])
        self.refused(source, f"stakeholder label '{label}': use 1 to 40 lowercase letters, digits and hyphens")

    def test_REQ_STK_003_N5_a_return_with_no_point_line_is_refused(self):
        self.round()
        source = self.raw(f"# Return\nChange: {self.cid}\nStakeholder: finance\nNothing to add.\n".encode())
        self.refused(source, "the return file holds no input point")

    def test_REQ_STK_003_N6_a_return_listing_p1_twice_is_refused(self):
        self.round()
        source = self.raw(f"Change: {self.cid}\nStakeholder: finance\n- P1 guests pay online\n"
                          "- P1 refunds within a day\n".encode())
        self.refused(source, "point P1 is listed twice in the return file")

    def test_REQ_STK_003_N7_a_binary_file_is_refused_as_not_text(self):
        self.round()
        source = self.raw(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR", "image.png")
        self.refused(source, "the return file is not text")
        # a NUL byte alone, in a file that is otherwise valid UTF-8
        source = self.raw(f"Change: {self.cid}\nStakeholder: finance\n- P1 guests pay\x00 online\n".encode())
        self.refused(source, "the return file is not text")

    def test_REQ_STK_003_N14_a_latin_1_byte_is_refused_as_not_text(self):
        self.round()
        source = self.raw(f"Change: {self.cid}\nStakeholder: finance\n- P1 caf".encode() + b"\xe9\n")
        self.refused(source, "the return file is not text")

    def test_REQ_STK_003_N15_a_near_point_with_a_colon_is_refused(self):
        self.round()
        source = self.raw(f"Change: {self.cid}\nStakeholder: finance\n- P1 guests pay online\n"
                          "- P2: guests pay by card\n".encode())
        self.refused(source, "line 4 looks like a point but is not written '- P<n> <text>'")

    def test_REQ_STK_003_N16_a_near_point_with_a_star_and_lowercase_is_refused(self):
        self.round()
        source = self.raw(f"Change: {self.cid}\nStakeholder: finance\n- P1 guests pay online\n"
                          "  * p2 guests pay by card\n".encode())
        self.refused(source, "line 4 looks like a point but is not written '- P<n> <text>'")

    def test_REQ_STK_003_N8_a_different_return_under_a_stored_label_is_refused(self):
        main = self.round()
        self.repo.ok("stakeholders", "return", str(self.ret("finance", ["guests pay online"])))
        other = self.ret("finance", ["guests pay by card"])
        self.refused(other, "a return from finance is already stored: a corrected return needs its own label")
        self.assertEqual(self.recorded(main), ["finance"])

    def test_REQ_STK_003_B4_the_same_file_again_is_reported_as_already_stored(self):
        self.round()
        source = self.ret("finance", ["guests pay online"])
        self.repo.ok("stakeholders", "return", str(source))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("stakeholders", "return", str(source))
        self.assertEqual(code, 0, out)
        self.assertEqual(out.strip(), f"{self.cid}: the return of finance is already stored, unchanged")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_STK_003_N9_no_interview_file_asks_for_it_first(self):
        self.s1()
        source = self.ret("finance", ["guests pay online"])
        self.refused(source, "no stakeholder round: write the interview file first (sdd stakeholders interview)")
        self.assertFalse((self.folder() / "stakeholders").exists())

    def test_REQ_STK_003_N11_a_return_at_spec_approved_is_refused_with_the_status_error(self):
        main = self.round()
        main.write_text(sdd.set_front_matter(main.read_text(), "status", "spec-approved"))
        source = self.ret("finance", ["guests pay online"])
        self.refused(source, "change is 'spec-approved': a stakeholder round applies to an open change "
                             "(draft or clarifying)")

    def test_REQ_STK_003_N17_a_hand_put_return_file_is_refused_and_never_overwritten(self):
        self.round()
        hand = self.stored("finance")
        hand.parent.mkdir()
        hand.write_bytes(b"put by hand\n")
        source = self.ret("finance", ["guests pay online"])
        self.refused(source, "stakeholders/returns/finance.md exists but is not a recorded return")
        self.assertEqual(hand.read_bytes(), b"put by hand\n")

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root writes to a read-only folder")
    def test_REQ_STK_003_N18_a_read_only_stakeholders_folder_gives_the_write_error(self):
        self.round()
        folder = self.folder() / "stakeholders"
        source = self.ret("finance", ["guests pay online"])
        folder.chmod(0o555)
        self.addCleanup(folder.chmod, 0o755)
        self.refused(source, f"cannot write specs/changes/{self.cid}/stakeholders/returns/finance.md")
        self.assertFalse((folder / "returns").exists())

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root writes to a read-only file")
    def test_REQ_STK_003_N19_a_read_only_main_file_leaves_no_copy_behind(self):
        main = self.round()
        source = self.ret("finance", ["guests pay online"])
        main.chmod(0o444)
        self.addCleanup(main.chmod, 0o644)
        self.refused(source, f"cannot write specs/changes/{self.cid}/proposal.md")
        self.assertFalse(self.stored("finance").exists())
        self.assertFalse((self.folder() / "stakeholders" / "returns").exists())
        # the main file passes the writable check, then its write fails (a full disk, FM38): the copy and
        # the folder this run created are removed
        main.chmod(0o644)
        before = snapshot(self.repo.root)
        real = sdd.write_atomic

        def failing(path, text):
            if Path(path).name == main.name:
                raise OSError("disk full")
            return real(path, text)

        with mock.patch.object(sdd, "write_atomic", failing):
            self.refused(source, f"cannot write specs/changes/{self.cid}/proposal.md", before)
        self.assertFalse((self.folder() / "stakeholders" / "returns").exists())


class StakeholderCheckTests(StakeholderBase):
    """REQ-STK-004: check reconciles every stored stakeholder point (0050-guest-checkout is 0001-x here,
    0051-gift-cards is 0002-gift-cards)."""

    DRIFT = "0002-gift-cards"
    ROWS = (("finance.P1", "guests pay online", "merged"),
            ("finance.P2", "guests pay by card", "decided: guests pay by card only"),
            ("support.P1", "gift cards at checkout", "drift: 0002-gift-cards"))

    def returns(self):
        """The S1 draft with returns from finance (P1, P2) and support (P1) and the drift change existing,
        no Stakeholder input section; returns the main file."""
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        self.repo.ok("stakeholders", "return", str(self.ret("finance", ["guests pay online", "guests pay by card"])))
        self.repo.ok("stakeholders", "return", str(self.ret("support", ["gift cards at checkout"])))
        self.repo.ok("new", "gift-cards", "--title", "Gift cards", "--capability", "duration=DUR")
        self.repo.ok("use", self.cid)
        return main

    def reconciled(self, *rows):
        """The REQ-STK-004.S1 change, its table holding `rows` (default: the S1 rows)."""
        main = self.returns()
        self.table(*(rows or self.ROWS))
        return main

    def rows(self, **changed):
        """The S1 rows with the disposition of each named point (finance_P2=...) replaced; None drops it."""
        result = []
        for point, text, disposition in self.ROWS:
            key = point.replace(".", "_")
            if key in changed and changed[key] is None:
                continue
            result.append((point, text, changed.get(key, disposition)))
        return result

    def stakeholder_lines(self, out):
        return [line for line in out.splitlines() if line.startswith("  - ") and (
            "stakeholder" in line.lower() or line.startswith("  - row ") or "return of" in line)]

    def accepted(self):
        code, out = self.check()
        self.assertEqual(self.stakeholder_lines(out), [], out)
        self.assertEqual(code, 0, out)

    def test_REQ_STK_004_S1_B3_B4_a_reconciled_table_passes(self):
        with self.subTest("REQ-STK-004.S1"):
            # S1: merged, decided and drift rows, the drift change existing
            self.reconciled()
            self.accepted()
        with self.subTest("REQ-STK-004.B3"):
            # B3: the rows in another order, the point written Finance.p1
            self.fresh()
            self.reconciled(self.ROWS[2], ("Finance.p1", "guests pay online", "merged"), self.ROWS[1])
            self.accepted()
        with self.subTest("REQ-STK-004.B4"):
            # B4: finance.P1 and support.P1 both drift to one change
            self.fresh()
            self.reconciled(*self.rows(finance_P1="drift: 0002-gift-cards"))
            self.accepted()

    def test_REQ_STK_004_N1_a_stored_point_with_no_row_is_reported(self):
        self.reconciled(*self.rows(support_P1=None))
        self.refused_with("stakeholder point support.P1 has no row in ## Stakeholder input: no point may be dropped")

    def test_REQ_STK_004_N2_a_conflict_row_is_an_open_conflict(self):
        self.reconciled(*self.rows(finance_P2="conflict"))
        self.refused_with("stakeholder point finance.P2 is an open conflict: the product owner decides it "
                          "(decided: <decision>)")

    def test_REQ_STK_004_N3_a_drift_change_that_does_not_exist_is_reported(self):
        self.reconciled(*self.rows(support_P1="drift: 0099-nothing"))
        self.refused_with("stakeholder point support.P1: drift change 0099-nothing does not exist")

    def test_REQ_STK_004_N13_a_drift_naming_the_change_itself_is_reported(self):
        self.reconciled(*self.rows(support_P1=f"drift: {self.cid}"))
        self.refused_with("stakeholder point support.P1: drift must name another change")

    def test_REQ_STK_004_N4_a_row_naming_no_stored_point_is_reported(self):
        self.reconciled(*self.ROWS, ("finance.P9", "guests pay in cash", "merged"))
        self.refused_with("row finance.P9 names no point of a stored return")

    def test_REQ_STK_004_N5_two_rows_for_one_point_are_reported(self):
        self.reconciled(*self.ROWS, ("finance.P1", "guests pay online", "merged"))
        out = self.refused_with("stakeholder point finance.P1 has two rows")
        self.assertEqual(out.count("has two rows"), 1, out)

    def test_REQ_STK_004_N14_a_row_with_no_input_text_is_reported(self):
        self.reconciled(("finance.P1", "", "merged"), *self.ROWS[1:])
        self.refused_with("stakeholder point finance.P1 has no input text")

    def test_REQ_STK_004_N6_an_unknown_disposition_is_reported(self):
        self.reconciled(*self.rows(finance_P1="maybe"))
        self.refused_with("stakeholder point finance.P1: unknown disposition 'maybe' "
                          "(merged, conflict, decided: …, drift: …)")
        # drift: with nothing after it names no change: the same unknown disposition
        self.fresh()
        self.reconciled(*self.rows(support_P1="drift:"))
        self.refused_with("stakeholder point support.P1: unknown disposition 'drift:' "
                          "(merged, conflict, decided: …, drift: …)")

    def test_REQ_STK_004_N7_decided_with_no_decision_is_reported(self):
        self.reconciled(*self.rows(finance_P2="decided:"))
        self.refused_with("stakeholder point finance.P2: 'decided:' needs the product owner's decision")

    def test_REQ_STK_004_N8_a_missing_section_is_reported(self):
        self.returns()
        self.refused_with("missing '## Stakeholder input' section: reconcile the stakeholder returns")

    def test_REQ_STK_004_N9_a_table_without_the_header_is_reported(self):
        main = self.reconciled()
        main.write_text(main.read_text().replace("| Point | Input | Disposition |\n| --- | --- | --- |",
                                                 "| Point | Disposition |\n| --- | --- |"))
        self.refused_with("the Stakeholder input table needs the header | Point | Input | Disposition |")

    def test_REQ_STK_004_N11_a_deleted_return_is_one_error(self):
        self.reconciled(*self.rows(support_P1=None))
        (self.folder() / "stakeholders" / "returns" / "support.md").unlink()
        out = self.refused_with("the return of support is missing: a stored return is preserved with the change")
        self.assertEqual(self.stakeholder_lines(out),
                         ["  - the return of support is missing: a stored return is preserved with the change"])

    def test_REQ_STK_004_N12_an_edited_return_fails_its_fingerprint(self):
        self.reconciled(*self.rows(finance_P2=None))
        stored = self.folder() / "stakeholders" / "returns" / "finance.md"
        stored.write_text("".join(line for line in stored.read_text().splitlines(keepends=True)
                                  if not line.startswith("- P2 ")))
        out = self.refused_with("the return of finance changed since it was stored: a stored return is kept as given")
        self.assertEqual(self.stakeholder_lines(out),
                         ["  - the return of finance changed since it was stored: a stored return is kept as given"])

    def test_REQ_STK_004_N12_a_stored_return_no_longer_utf8_fails_its_fingerprint(self):
        self.reconciled()
        (self.folder() / "stakeholders" / "returns" / "finance.md").write_bytes(b"\xe9\n")
        out = self.refused_with("the return of finance changed since it was stored: a stored return is kept as given")
        self.assertNotIn("Traceback", out)
        self.assertEqual(self.stakeholder_lines(out),
                         ["  - the return of finance changed since it was stored: a stored return is kept as given"])

    def test_REQ_STK_004_N10_a_missing_row_is_reported_after_the_spec_gate(self):
        main = self.reconciled()
        self.close_round()
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        self.repo.ok("approve", "spec", "--evidence", "ok (operator)")
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "spec-approved")
        main.write_text(main.read_text().replace("| support.P1 | gift cards at checkout | drift: 0002-gift-cards |\n", ""))
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertIn("  - stakeholder point support.P1 has no row in ## Stakeholder input: no point may be dropped",
                      out.splitlines())
        self.assertTrue([line for line in out.splitlines()
                         if line.startswith(f"  - {sdd.LOCK_ERROR} (Intent, Defect, Scope, Requirements")], out)

    def test_REQ_STK_004_S2_an_archived_drift_change_is_found(self):
        self.reconciled()
        archive = self.repo.root / "specs" / "archive"
        archive.mkdir(exist_ok=True)
        shutil.move(str(self.repo.root / "specs" / "changes" / self.DRIFT), str(archive / self.DRIFT))
        self.accepted()

    def test_REQ_STK_004_B1_no_stakeholders_folder_and_no_section_is_not_checked(self):
        self.s1()
        self.accepted()
        self.assertFalse((self.folder() / "stakeholders").exists())

    def test_REQ_STK_004_B2_an_interview_with_no_return_is_not_checked(self):
        self.s1()
        self.repo.ok("stakeholders", "interview")
        self.accepted()


INTENT_LOCK_LINE = ("  - the spec changed since it was approved (the approved intent: Intent, Defect, Scope, Topics, "
                    "Terms or Stakeholder input): log it under ## Amendments and get the operator's approval "
                    "(sdd amend)")


class StakeholderLockTests(StakeholderBase):
    """REQ-APR-009, REQ-PRP-002: the Stakeholder input table is locked with the intent and the spec."""

    DRIFT = StakeholderCheckTests.DRIFT
    ROWS = StakeholderCheckTests.ROWS
    returns = StakeholderCheckTests.returns
    reconciled = StakeholderCheckTests.reconciled
    rows = StakeholderCheckTests.rows

    def edit(self, main, old, new):
        text = main.read_text()
        self.assertEqual(text.count(old), 1, old)
        main.write_text(text.replace(old, new))

    def locked(self, main, line, status):
        """check exits 1 with exactly `line` as its lock error, the status unchanged and no file changed."""
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertEqual([l for l in out.splitlines() if sdd.LOCK_ERROR in l], [line], out)
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], status)
        return out

    def intent_approved(self):
        main = self.reconciled()
        self.close_round()
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        return main

    def test_REQ_APR_009_N10_a_changed_disposition_is_the_intent_lock_error(self):
        main = self.intent_approved()
        self.edit(main, "| decided: guests pay by card only |", "| decided: guests may pay cash |")
        self.locked(main, INTENT_LOCK_LINE, "draft")

    def test_REQ_APR_009_N11_a_drift_row_changed_to_merged_is_the_intent_lock_error(self):
        main = self.intent_approved()
        self.edit(main, "| drift: 0002-gift-cards |", "| merged |")
        self.locked(main, INTENT_LOCK_LINE, "draft")

    def test_REQ_PRP_002_S4_an_edited_decision_after_the_spec_gate_is_the_spec_lock_error(self):
        main = self.intent_approved()
        self.repo.ok("approve", "spec", "--evidence", "ok (operator)")
        self.edit(main, "| decided: guests pay by card only |", "| decided: guests may pay cash |")
        self.locked(main, LOCK_LINE, "spec-approved")

    def test_REQ_PRP_002_N2_a_row_deleted_from_a_planned_mini_is_the_spec_lock_error(self):
        self.mini()
        main = self.repo.main_file(self.cid)
        set_file_section(main, "Intent", INTENT_TEXT)
        set_file_section(main, "Scope", SCOPE_TEXT)
        self.repo.ok("stakeholders", "interview")
        self.repo.ok("stakeholders", "return", str(self.ret("finance", ["guests pay online", "guests pay by card"])))
        self.repo.ok("stakeholders", "return", str(self.ret("support", ["gift cards at checkout"])))
        self.repo.ok("new", "gift-cards", "--title", "Gift cards", "--capability", "duration=DUR")
        self.repo.ok("use", self.cid)
        self.table(*self.ROWS)
        self.close_round()
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        self.repo.ok("approve", "plan", "--evidence", "ok (operator)")
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "planned")
        self.edit(main, "| finance.P1 | guests pay online | merged |\n", "")
        self.locked(main, LOCK_LINE, "planned")


class StakeholderIntentTests(StakeholderBase):
    """REQ-STK-005, REQ-APR-008.N9: approve intent waits for the stakeholder input to be reconciled."""

    DRIFT = StakeholderCheckTests.DRIFT
    ROWS = StakeholderCheckTests.ROWS
    returns = StakeholderCheckTests.returns
    reconciled = StakeholderCheckTests.reconciled
    rows = StakeholderCheckTests.rows

    NOT_RECONCILED = "error: intent approval refused: the stakeholder input is not reconciled"

    def intent_rows(self, main):
        return [cells for cells in sdd.approval_rows(main.read_text()) if cells[0] == "intent"]

    def refused(self, main, *lines, error=NOT_RECONCILED):
        """approve intent exits 1, prints the lines then the error, writes no row, and no file changes."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "intent", "--evidence", "ok (operator)")
        self.assertEqual(code, 1, out)
        printed = out.splitlines()
        for line in lines:
            self.assertIn(line, printed)
        self.assertIn(error, printed)
        self.assertTrue(all(printed.index(line) < printed.index(error) for line in lines), out)
        self.assertEqual(self.intent_rows(main), [])
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def test_REQ_STK_005_N1_an_open_conflict_refuses_the_intent_approval(self):
        main = self.reconciled(*self.rows(finance_P2="conflict"))
        self.close_round()
        self.refused(main, "stakeholder point finance.P2 is an open conflict: the product owner decides it "
                           "(decided: <decision>)")

    def test_REQ_STK_005_N2_a_stored_point_with_no_row_refuses_the_intent_approval(self):
        main = self.reconciled(*self.rows(support_P1=None))
        self.close_round()
        self.refused(main, "stakeholder point support.P1 has no row in ## Stakeholder input: "
                           "no point may be dropped")

    def test_REQ_STK_005_N3_a_missing_section_refuses_the_intent_approval(self):
        main = self.returns()
        self.close_round()
        self.refused(main, "missing '## Stakeholder input' section: reconcile the stakeholder returns")

    def test_REQ_APR_008_N9_a_return_with_no_stakeholder_input_section_is_not_reconciled(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        self.repo.ok("stakeholders", "return", str(self.ret("finance", ["guests pay online"])))
        self.close_round()
        self.refused(main)

    def test_REQ_STK_005_N4_a_deleted_stored_return_refuses_the_intent_approval(self):
        main = self.reconciled(*self.rows(support_P1=None))
        self.close_round()
        (self.folder() / "stakeholders" / "returns" / "support.md").unlink()
        self.refused(main, "the return of support is missing: a stored return is preserved with the change")

    def test_REQ_STK_005_N5_an_uncovered_interview_gives_the_interview_refusal_first(self):
        main = self.reconciled(*self.rows(finance_P2="conflict"))
        self.close_round()
        self.repo.set_topics(self.cid, covered_except("must-never"))
        self.refused(main, "topic must-never is not covered: answer it or write N/A: <reason>",
                     "stakeholder point finance.P2 is an open conflict: the product owner decides it "
                     "(decided: <decision>)",
                     error="error: intent approval refused: the interview is not covered")

    def test_REQ_STK_005_B1_a_reconciled_change_is_approved_and_its_table_locked(self):
        main = self.reconciled()
        self.close_round()
        returns = snapshot(self.folder() / "stakeholders" / "returns")
        code, out = self.repo.run("approve", "intent", "--evidence", "Approve intent (operator, chat)")
        self.assertEqual(code, 0, out)
        self.assertEqual(len(self.intent_rows(main)), 1, main.read_text())
        text = main.read_text()
        self.assertEqual(sdd.read_front_matter(text)["intent_hash"], sdd.intent_hash(text))
        self.assertEqual(snapshot(self.folder() / "stakeholders" / "returns"), returns)
        main.write_text(text.replace("| decided: guests pay by card only |", "| decided: guests may pay cash |"))
        code, out = self.repo.run("check")
        self.assertIn(sdd.LOCK_ERROR, out)

    def test_REQ_STK_005_B2_an_interview_with_no_return_is_approved(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        self.close_round()
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        self.assertEqual(len(self.intent_rows(main)), 1, main.read_text())

    def test_REQ_STK_005_B3_no_stakeholders_folder_is_approved(self):
        main = self.s1()
        self.assertFalse((self.folder() / "stakeholders").exists())
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        self.assertEqual(len(self.intent_rows(main)), 1, main.read_text())

    OPEN_ROUND = ("error: intent approval refused: the stakeholder round is still open: when the product owner "
                  "says every return is in, close it (sdd stakeholders close)")

    def test_REQ_STK_005_N6_an_open_round_refuses_the_intent_approval(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        self.refused(main, error=self.OPEN_ROUND)

    def test_REQ_STK_005_N7_an_open_round_is_refused_before_the_reconciliation(self):
        main = self.reconciled(*self.rows(finance_P2="conflict"))
        out = self.refused(main, error=self.OPEN_ROUND)
        self.assertEqual([line for line in out.splitlines() if "stakeholder point" in line], [], out)
        self.assertNotIn(self.NOT_RECONCILED, out.splitlines())

    def test_REQ_STK_005_N8_an_uncovered_interview_comes_before_the_open_round(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        self.repo.set_topics(self.cid, covered_except("must-never"))
        out = self.refused(main, "topic must-never is not covered: answer it or write N/A: <reason>",
                           error="error: intent approval refused: the interview is not covered")
        self.assertNotIn(self.OPEN_ROUND, out.splitlines())


class StakeholderGateTests(StakeholderBase):
    """REQ-STK-006: a stakeholder round needs the intent approval before the spec gate."""

    DRIFT = StakeholderCheckTests.DRIFT
    ROWS = StakeholderCheckTests.ROWS
    returns = StakeholderCheckTests.returns
    reconciled = StakeholderCheckTests.reconciled
    rows = StakeholderCheckTests.rows

    def refused(self, gate, main, row, error=None, *extra):
        """approve <gate> exits 1 with the round error, writes no row, and no file changes."""
        error = error or (f"error: {gate} approval refused: the stakeholder round needs the product owner's "
                          "intent approval first (sdd approve intent)")
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", gate, "--evidence", "ok (operator)", *extra)
        self.assertEqual(code, 1, out)
        self.assertIn(error, out.splitlines())
        text = main.read_text()
        self.assertEqual(sdd.read_front_matter(text)["status"], "draft")
        self.assertNotIn(row, [cells[0] for cells in sdd.approval_rows(text)])
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_STK_006_N1_a_round_with_no_intent_row_refuses_the_spec_gate(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        self.refused("spec", main, "spec")

    def test_REQ_STK_006_N2_a_round_with_no_intent_row_refuses_the_mini_plan_gate(self):
        self.mini()
        main = self.repo.main_file(self.cid)
        set_file_section(main, "Intent", INTENT_TEXT)
        set_file_section(main, "Scope", SCOPE_TEXT)
        self.repo.ok("stakeholders", "interview")
        self.refused("plan", main, "plan")

    def test_REQ_STK_006_N3_a_recorded_return_refuses_the_gate_with_the_interview_deleted(self):
        main = self.reconciled()
        (self.folder() / "stakeholders" / "interview.md").unlink()
        self.refused("spec", main, "spec")

    def test_REQ_STK_006_N4_the_ultra_intent_error_comes_first(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        self.refused("spec", main, "spec",
                     "error: an ultra approval needs the operator's intent approval first "
                     "(sdd.py approve intent)", "--ultra")

    def test_REQ_STK_006_S1_the_spec_gate_passes_after_the_intent_approval(self):
        main = self.reconciled()
        self.close_round()
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        self.repo.ok("approve", "spec", "--evidence", "ok (operator)")
        text = main.read_text()
        self.assertEqual(sdd.read_front_matter(text)["status"], "spec-approved")
        self.assertEqual([cells[0] for cells in sdd.approval_rows(text)], ["returns closed", "intent", "spec"])

    def test_REQ_STK_006_B1_no_round_and_no_intent_row_passes_the_spec_gate(self):
        main = self.s1()
        self.assertFalse((self.folder() / "stakeholders").exists())
        self.repo.ok("approve", "spec", "--evidence", "ok (operator)")
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "spec-approved")


class StakeholderCloseTests(StakeholderBase):
    """REQ-STK-007, REQ-STK-003.N20, N21, REQ-STK-001.N11: the product owner closes the stakeholder round."""

    EVIDENCE = "All returns are in, start the reconciliation (product owner, chat, 2026-12-04)"
    OUT = "{}: stakeholder round closed ({} returns stored): no further return is taken"

    def closed_rows(self, main):
        return [cells for cells in sdd.approval_rows(main.read_text()) if cells[0] == "returns closed"]

    def close(self, evidence):
        return self.repo.run("stakeholders", "close", "--evidence", evidence)

    def refused_close(self, main, evidence, error):
        """close exits 1 with the error, writes no "returns closed" row, and no file changes."""
        before = snapshot(self.repo.root)
        code, out = self.close(evidence)
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {error}", out.splitlines())
        self.assertEqual(self.closed_rows(main), [])
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def test_REQ_STK_007_S1_B1_close_records_the_returns_closed_row(self):
        with self.subTest("REQ-STK-007.S1"):
            # S1: the S1 draft after stakeholders interview and a return from finance stored
            main = self.s1()
            self.repo.ok("stakeholders", "interview")
            self.repo.ok("stakeholders", "return", str(self.ret("finance", ["guests pay online", "guests pay by card"])))
            front = sdd.FRONT_MATTER.match(main.read_text()).group(0)
            returns = snapshot(self.folder() / "stakeholders")
            code, out = self.close(self.EVIDENCE)
            self.assertEqual(code, 0, out)
            self.assertEqual(out.strip(), self.OUT.format(self.cid, 1))
            rows = self.closed_rows(main)
            self.assertEqual(len(rows), 1, main.read_text())
            self.assertEqual(rows[0][2], self.EVIDENCE)
            text = main.read_text()
            self.assertEqual(sdd.read_front_matter(text)["status"], "draft")
            self.assertNotIn("intent", [cells[0] for cells in sdd.approval_rows(text)])
            self.assertEqual(sdd.FRONT_MATTER.match(text).group(0), front)
            self.assertEqual(snapshot(self.folder() / "stakeholders"), returns)
        with self.subTest("REQ-STK-007.B1"):
            # B1: the S1 draft after stakeholders interview, no return stored
            self.fresh()
            main = self.s1()
            self.repo.ok("stakeholders", "interview")
            code, out = self.close("Nobody replied, go ahead (product owner, chat)")
            self.assertEqual(code, 0, out)
            self.assertEqual(out.strip(), self.OUT.format(self.cid, 0))
            self.assertEqual(len(self.closed_rows(main)), 1, main.read_text())

    def test_REQ_STK_007_N1_an_empty_evidence_is_refused(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        for evidence in ("", "   "):
            out = self.refused_close(main, evidence, "closing the stakeholder round needs --evidence: the product "
                                                     "owner's words and where they were given")
            self.assertEqual(out.strip().splitlines(), [out.strip().splitlines()[0]], out)

    def test_REQ_STK_007_N2_no_interview_file_is_no_round(self):
        main = self.s1()
        self.refused_close(main, "ok (product owner)",
                           "no stakeholder round: write the interview file first (sdd stakeholders interview)")
        self.assertFalse((self.folder() / "stakeholders").exists())

    def test_REQ_STK_007_N3_a_change_at_spec_approved_gets_the_status_error(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        main.write_text(sdd.set_front_matter(main.read_text(), "status", "spec-approved"))
        self.refused_close(main, "ok (product owner)", "change is 'spec-approved': a stakeholder round applies to "
                                                        "an open change (draft or clarifying)")
        self.assertEqual(sdd.read_front_matter(main.read_text())["status"], "spec-approved")

    def test_REQ_STK_007_S2_a_second_close_is_already_closed_unchanged(self):
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        self.repo.ok("stakeholders", "close", "--evidence", self.EVIDENCE)
        before = snapshot(self.repo.root)
        code, out = self.close("again (product owner)")
        self.assertEqual(code, 0, out)
        self.assertEqual(out.strip(), f"{self.cid}: the stakeholder round is already closed, unchanged")
        rows = self.closed_rows(main)
        self.assertEqual(len(rows), 1, main.read_text())
        self.assertEqual(rows[0][2], self.EVIDENCE)
        self.assertEqual(snapshot(self.repo.root), before)

    CLOSED_RETURN = ("the stakeholder round is closed: no return is taken after the product owner's cut-off; "
                     "its input can start a new draft change (sdd new)")

    def closed_round(self):
        """The S1 change after stakeholders interview, a return from finance (P1, P2) stored, then
        stakeholders close; returns the main file and the finance file as given."""
        main = self.s1()
        self.repo.ok("stakeholders", "interview")
        finance = self.ret("finance", ["guests pay online", "guests pay by card"])
        self.repo.ok("stakeholders", "return", str(finance))
        self.repo.ok("stakeholders", "close", "--evidence", self.EVIDENCE)
        return main, finance

    def refused_return(self, source):
        before = snapshot(self.repo.root)
        code, out = self.repo.run("stakeholders", "return", str(source))
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {self.CLOSED_RETURN}", out.splitlines())
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def test_REQ_STK_003_N20_a_return_after_the_close_is_refused(self):
        main, finance = self.closed_round()
        fingerprint = return_fingerprint(finance.read_bytes())
        self.refused_return(self.ret("support", ["gift cards at checkout"]))
        self.assertFalse((self.folder() / "stakeholders" / "returns" / "support.md").exists())
        self.assertEqual(sdd.read_front_matter(main.read_text()).get("stakeholder_returns"), f"finance={fingerprint}")

    def test_REQ_STK_003_N21_the_identical_stored_file_after_the_close_is_refused(self):
        main, finance = self.closed_round()
        out = self.refused_return(finance)
        self.assertNotIn("already stored, unchanged", out)

    def test_REQ_STK_001_N11_the_interview_after_the_close_is_refused(self):
        main, _ = self.closed_round()
        interview = self.interview().read_bytes()
        before = snapshot(self.repo.root)
        code, out = self.repo.run("stakeholders", "interview")
        self.assertEqual(code, 1, out)
        self.assertEqual(out.strip().splitlines(),
                         ["error: the stakeholder round is closed: the interview file is not written again"], out)
        self.assertEqual(self.interview().read_bytes(), interview)
        self.assertEqual(snapshot(self.repo.root), before)



# ---------------------------------------------------------------- 0043: one set of change files at every size

UNIFORM_FILES = ["proposal.md", "spec.md", "clarifications.md", "design.md", "tasks.md", "verification.md",
                 "execution-log.md"]
MINI_DESIGN_LABEL = "> Mini change: short design notes, with no failure modes or contracts."
MINI_PROPOSAL_LABEL = "> Mini change: one gate, where the plan approval covers the spec and the plan."


EARLIER_MINI_TEMPLATE = '---\nid: {{id}}\ntitle: {{title}}\ntype: {{type}}\nsize: mini\nassurance: {{assurance}}\nstatus: draft\ncapabilities: {{capabilities}}\ncreated: {{date}}\n---\n\n# {{id}} — {{title}}\n\n## Intent\n<!-- Spec Author: why this change, for whom, and the outcome. Use the operator\'s\nwords. No technology choices. 2–5 lines. -->\n\n{{defect}}## Scope\n- In:\n- Out:\n\n## Topics\n<!-- Spec Author: the proposal interview (method/interview.md). One row per\ntopic: the 9 core topics below, plus a conditional topic when an answer\npoints to it. Answer in the operator\'s words, or `N/A: <reason>` (at least\n3 words). Source: who gave the answer, e.g. "product owner". -->\n| Topic | Answer | Source |\n| --- | --- | --- |\n| why | | |\n| outcome | | |\n| users | | |\n| today | | |\n| scope | | |\n| priority | | |\n| must-never | | |\n| unknowns | | |\n| stakeholders | | |\n\n<!-- Terms: when the change uses or defines domain terms, add a `## Terms`\nsection here holding this table, one row per term:\n    | Term | Meaning | Source |\n    | --- | --- | --- |\nEach meaning comes from the domain sources named in the constitution, never\nfrom general knowledge; Source names where it came from. Archive merges the\nrows into specs/lexicon.md. Format: method/format.md. -->\n\n## Requirements\n<!-- Spec Author: one block per requirement. Grammar: method/format.md.\n\n### REQ-CHK-001 Guest can pay without an account\nWhen a visitor without a session submits a valid cart and email address,\nthe checkout service shall create a paid order and queue a confirmation email.\n\n| ID | Category | Given | When | Then |\n| --- | --- | --- | --- | --- |\n| S1 | happy | a cart with 2 in-stock items, no session | the visitor pays with "a@b.c" | an order is "paid" · an email is queued to "a@b.c" |\n| N1 | validation | a valid cart, no session | the visitor submits email "abc" | error "invalid email" · no order · no charge |\n\n- N/A access: guest flow has no identity; abuse is covered by REQ-SEC-002\n\nGet the next free ID with `sdd.py next-req <PREFIX>`. -->\n\n## Known gaps\n<!-- Behavior this change deliberately does not handle, one line each.\nRequired at `prototype` (write "- None" if there are none). Optional otherwise. -->\n\n## Design notes\n<!-- Planner: just enough "how" for a small change: modules touched, approach,\ntest strategy. Keep the test command line; "Test one" runs a single test\nfor sdd replay and sdd mutate, e.g. `python3 -m unittest {name}`. "Test\ncomponent" runs the tests of one capability at a checkpoint; `{prefix}` stands\nfor its requirement prefix, e.g. `python3 -m unittest -k REQ_{prefix}_`. "Test\nreport" is the JUnit XML file the runner writes, git-ignored, e.g.\n`build/junit.xml`. -->\n- Test command:\n- Test one:\n- Test component:\n- Test report:\n\n## Tasks\n<!-- Planner: one task per scenario; schedule each negative next to its happy path.\n\n- [ ] T1 REQ-CHK-001.S1 Guest pays for a cart\n  - tier: mid\n  - test:\n  - red:\n  - green:\n\nImplementer: fill test/red/green while working, then tick the box.\nWhen the constitution asks for a mutation check, add a "## Mutations"\nsection after the tasks (format: method/format.md). -->\n\n## Verification\n<!-- Verifier: commands run, results, coverage, findings, verdict. -->\n\n## Open questions\n<!-- Mark unknowns where they occur as [NEEDS CLARIFICATION: question] and list them here. -->\n\n## Clarifications\n<!-- Spec Critic: one round per review, started with `sdd.py round`. Format:\nmethod/format.md. Required before the gate at production and above. -->\n\n## Amendments\n<!-- Spec changes after approval, one line each, then `sdd.py approve amend`:\n- A1 2026-10-07: <reason> → <what changed> -->\n\n## Approvals\n<!-- Written by sdd.py approve. Gates: intent (optional, after the interview;\nlocks Intent, Defect, Scope, Topics, Terms) → plan (locks the spec) → verified\nwith sdd.py advance verified. In ultra the plan row reads "plan (ultra)", and\nthe operator\'s results approval (sdd.py approve results) replaces advance verified. -->\n| Gate | Date | Evidence |\n| --- | --- | --- |\n'  # templates/mini-spec.md of 1.7.0


def earlier_mini(root, cid, title="X", status="draft", reqs=None, extra_fm="", sections=None):
    """Write change `cid` in the earlier mini layout (spec.md alone, as 1.7.0 wrote it); returns its folder.
    `reqs` fills Requirements; `sections` maps a section name to the body that replaces its comment."""
    text = EARLIER_MINI_TEMPLATE
    for key, value in dict(id=cid, title=title, type="feature", assurance="internal",
                           capabilities="parser=PAR", date="2026-12-01", defect="").items():
        text = text.replace("{{" + key + "}}", value)
    text = text.replace("status: draft\n", f"status: {status}\n{extra_fm}")
    bodies = dict(sections or {})
    if reqs is not None:
        bodies["Requirements"] = reqs
    parts = re.split(r"(?m)^(## .*\n)", text)  # [preamble, heading, body, heading, body, ...]
    for i in range(1, len(parts), 2):
        name = parts[i][3:].strip()
        if name in bodies:
            parts[i + 1] = bodies[name] + "\n"
    text = "".join(parts)
    folder = Path(root) / "specs" / "changes" / cid
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "spec.md").write_text(text)
    return folder


class UniformNewTests(Base):
    """REQ-CHG-001, REQ-CHG-002: new writes the same seven files at every size and type."""

    def setUp(self):
        super().setUp()
        self.init()

    def folder(self, cid):
        return self.repo.root / "specs/changes" / cid

    def names(self, cid):
        return sorted(p.name for p in self.folder(cid).iterdir())

    def test_REQ_CHG_001_S1_S2_S3_B1_B2_new_writes_the_seven_files(self):
        cases = (("REQ-CHG-001.S1", ["fix", "--title", "Fix", "--size", "mini"], "mini", "feature"),
                 ("REQ-CHG-001.S2", ["parser", "--title", "Parser", "--size", "standard"], "standard", "feature"),
                 ("REQ-CHG-001.S3", ["crash", "--title", "Crash", "--type", "defect", "--size", "mini"],
                  "mini", "defect"),
                 ("REQ-CHG-001.B1", ["fix", "--title", "Fix"], "mini", "feature"))
        for scenario, args, size, kind in cases:
            with self.subTest(scenario):
                self.setUp()
                code, out = self.repo.run("new", *args, "--capability", "parser=PAR")
                self.assertEqual(code, 0, out)
                cid = "0001-" + args[0]
                self.assertEqual(self.names(cid), sorted(UNIFORM_FILES), scenario)
                self.assertFalse((self.folder(cid) / "spec-delta.md").exists())
                proposal = (self.folder(cid) / "proposal.md").read_text()
                spec = (self.folder(cid) / "spec.md").read_text()
                self.assertEqual(sdd.read_front_matter(proposal).get("size"), size)
                self.assertFalse(spec.startswith("---"), scenario)
                self.assertIn("## Requirements", spec.splitlines())
                self.assertIn("## Known gaps", spec.splitlines())
                self.assertIn(f"created specs/changes/{cid}/ ({', '.join(UNIFORM_FILES)})", out.splitlines()[0])
                if kind == "defect":
                    self.assertIn("## Defect", proposal.splitlines())
                    self.assertNotIn("## Defect", spec)
        with self.subTest("REQ-CHG-001.B2"):
            self.setUp()
            self.repo.ok("new", "a", "--title", "A", "--capability", "parser=PAR", "--size", "mini")
            self.repo.ok("new", "b", "--title", "B", "--capability", "parser=PAR", "--size", "standard")
            self.assertEqual(self.names("0001-a"), sorted(UNIFORM_FILES))
            self.assertEqual(self.names("0002-b"), sorted(UNIFORM_FILES))
        with self.subTest("REQ-CHG-002.S1 REQ-CHG-002.S2"):
            self.setUp()
            self.repo.ok("new", "fix", "--title", "Fix", "--capability", "parser=PAR", "--size", "mini")
            self.assertEqual(self.names("0001-fix"), sorted(UNIFORM_FILES))
            design = (self.folder("0001-fix") / "design.md").read_text().splitlines()
            self.assertEqual(design[0], MINI_DESIGN_LABEL)
            self.assertIn("## Design notes", design)
            for key in ("- Test command:", "- Test one:", "- Test component:", "- Test report:"):
                self.assertIn(key, design)
            self.assertNotIn("## Failure modes", design)
            self.assertNotIn("## Contracts", design)
            proposal = (self.folder("0001-fix") / "proposal.md").read_text().splitlines()
            title = proposal.index("# 0001-fix — Fix")
            self.assertEqual(proposal[title + 1], MINI_PROPOSAL_LABEL)
            self.assertIn(MINI_PROPOSAL_LABEL, sdd.strip_comments("\n".join(proposal)).splitlines())
        with self.subTest("REQ-CHG-002.S3"):
            self.setUp()
            self.repo.ok("new", "parser", "--title", "Parser", "--capability", "parser=PAR", "--size", "standard")
            for name in self.names("0001-parser"):
                lines = (self.folder("0001-parser") / name).read_text().splitlines()
                self.assertFalse(any(line.startswith("> Mini change:") for line in lines), name)


    def test_REQ_CHG_001_N1_N2_N3_refused_new_writes_nothing(self):
        """REQ-CHG-001.N1 (size), REQ-CHG-001.N2 (slug), REQ-CHG-001.N3 (not initialized)."""
        before = snapshot(self.repo.root)
        code, out = self.repo.run("new", "fix", "--title", "Fix", "--capability", "parser=PAR", "--size", "full")
        self.assertEqual(code, 1, out)
        self.assertIn("error: size 'full' is not available yet (available: mini, standard)", out)
        self.assertEqual(snapshot(self.repo.root), before)  # no folder, specs/.sdd/active unchanged
        code, out = self.repo.run("new", "Bad Slug", "--title", "x", "--capability", "parser=PAR")
        self.assertEqual(code, 1, out)
        self.assertIn("error: invalid slug 'Bad Slug'", out)
        self.assertEqual(snapshot(self.repo.root), before)
        bare = Repo()
        self.addCleanup(bare.close)
        code, out = bare.run("new", "fix", "--title", "Fix", "--capability", "parser=PAR")
        self.assertEqual(code, 1, out)
        self.assertIn("error: this repository is not initialized: run `sdd init` first", out)
        self.assertFalse((bare.root / "specs" / "changes").exists())
        self.assertEqual(snapshot(bare.root), {})


    def test_REQ_CHG_002_N1_N2_labels_are_never_checked(self):
        self.repo.ok("new", "fix", "--title", "Fix", "--capability", "duration=DUR", "--size", "mini")
        self.repo.fill("0001-fix")
        folder = self.folder("0001-fix")
        code, labelled = self.repo.run("check", "--stage", "spec")
        design, proposal = folder / "design.md", folder / "proposal.md"
        design.write_text(design.read_text().replace(MINI_DESIGN_LABEL + "\n", "", 1))
        proposal.write_text(proposal.read_text().replace(MINI_PROPOSAL_LABEL, "> small change", 1))
        self.assertNotIn(MINI_DESIGN_LABEL, design.read_text())
        code2, unlabelled = self.repo.run("check", "--stage", "spec")
        self.assertEqual((code2, unlabelled), (code, labelled))  # REQ-CHG-002.N1
        self.assertNotIn("label", unlabelled.lower())
        self.assertNotIn("Mini change", unlabelled)
        self.repo.ok("approve", "plan", "--evidence", "ok (operator)")  # REQ-CHG-002.N2
        for path in (design, proposal):
            path.write_text("".join(line for line in path.read_text().splitlines(keepends=True)
                                    if not line.startswith("> ")))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertNotIn("the spec changed since it was approved", out)
        self.assertEqual(sdd.read_front_matter(proposal.read_text()).get("status"), "planned")
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_CHG_001_S4_new_beside_an_earlier_layout_draft(self):
        old = earlier_mini(self.repo.root, "0009-x")
        self.repo.root.joinpath("specs/.sdd/active").write_text("0009-x\n")
        before = {p.name: p.read_bytes() for p in old.iterdir()}
        code, out = self.repo.run("new", "fix", "--title", "Fix", "--capability", "parser=PAR")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.names("0010-fix"), sorted(UNIFORM_FILES))
        self.assertIn("note: 0009-x is still 'draft'", out)
        self.assertEqual({p.name: p.read_bytes() for p in old.iterdir()}, before)



PAR_REQS = VALID_REQS.replace("REQ-DUR-001", "REQ-PAR-001")
PAR_TASKS = """\
- [ ] T1 REQ-PAR-001.S1 Parse
  - test: tests/test_x.py::tests.test_x.T.test_REQ_PAR_001_S1
  - red:
  - green:
- [ ] T2 REQ-PAR-001.N1 Reject
  - test:
  - red:
  - green:
"""
PAR_DESIGN = "- Test command: `python3 -m unittest`\n- Test one: `python3 -m unittest {name}`\n"


class UniformReadTests(Base):
    """REQ-CHG-003, REQ-CHG-004, REQ-PRP-001.S5 N15, REQ-EVD-002.B5: changes are read the same way at every size."""

    def setUp(self):
        super().setUp()
        self.init()

    def folder(self, cid):
        return self.repo.root / "specs/changes" / cid

    def uniform(self, size="mini", slug="x", reqs=PAR_REQS, design=None, tasks=None):
        """A draft in the uniform files: proposal.md with the 9 core topics, spec.md with `reqs`."""
        self.repo.ok("new", slug, "--title", "X", "--capability", "parser=PAR", "--size", size)
        cid = sorted(p.name for p in (self.repo.root / "specs/changes").iterdir())[-1]
        folder = self.folder(cid)
        set_file_section(folder / "spec.md", "Requirements", reqs)
        set_file_section(folder / "spec.md", "Known gaps", "- None\n")
        if design is not None:
            set_file_section(folder / "design.md", "Design notes" if size == "mini" else "Test strategy", design)
        if tasks is not None:
            set_file_section(folder / "tasks.md", "Tasks", tasks)
        return folder

    def status_counts(self):
        before = snapshot(self.repo.root)
        out = self.repo.ok("status")
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def test_REQ_CHG_003_S1_S2_S5_status_and_design_read_the_uniform_files(self):
        for scenario, size in (("REQ-CHG-003.S1", "mini"), ("REQ-CHG-003.S2", "standard")):
            with self.subTest(scenario):
                self.setUp()
                self.uniform(size)
                out = self.status_counts()
                self.assertIn(f"feature · size {size} · assurance internal · status draft", out)
                self.assertIn("1 requirements · scenarios: 1 happy, 1 negative, 0 boundary", out)
        with self.subTest("REQ-CHG-003.S5"):
            self.setUp()
            self.uniform("mini", design=PAR_DESIGN, tasks=PAR_TASKS)
            self.repo.ok("approve", "plan", "--evidence", "ok (operator)")
            code, out = self.repo.run("test", "T1")
            self.assertEqual(out.splitlines()[0],
                             "test T1: python3 -m unittest tests.test_x.T.test_REQ_PAR_001_S1", out)


    def test_REQ_CHG_003_N1_missing_spec_md_reads_as_no_requirements(self):
        folder = self.uniform("mini")
        (folder / "spec.md").unlink()
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--stage", "spec")
        self.assertEqual(code, 1, out)
        self.assertIn("no requirements yet: add at least one '### REQ-<PREFIX>-<NNN> Title' block", out)
        self.assertNotIn("Traceback", out)
        self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_CHG_003_S3_S4_round_and_plan_approval(self):
        """REQ-CHG-003.S3 (round writes clarifications.md), REQ-CHG-003.S4 (approve plan at mini)."""
        folder = self.uniform("mini", design=PAR_DESIGN, tasks=PAR_TASKS)
        proposal, spec = (folder / "proposal.md").read_bytes(), (folder / "spec.md").read_bytes()
        code, out = self.repo.run("round")
        self.assertEqual(code, 0, out)
        self.assertIn("added Round 1", out)
        self.assertIn(f"specs/changes/{folder.name}/clarifications.md", out)
        clar = (folder / "clarifications.md").read_text()
        self.assertIn("### Round 1", clar)
        self.assertIn("| REQ-PAR-001 | ? |", clar)
        self.assertEqual(sdd.read_front_matter((folder / "proposal.md").read_text()).get("status"), "draft")
        self.assertEqual((folder / "proposal.md").read_bytes(), proposal)
        self.assertEqual((folder / "spec.md").read_bytes(), spec)
        (folder / "clarifications.md").write_text(clar.replace("| REQ-PAR-001 | ? |", "| REQ-PAR-001 | ok |"))
        # REQ-CHG-003.S4: the plan gate writes proposal.md only
        kept = {name: (folder / name).read_bytes() for name in ("spec.md", "design.md", "tasks.md")}
        code, out = self.repo.run("approve", "plan", "--evidence", "ok (operator)")
        self.assertEqual(code, 0, out)
        text = (folder / "proposal.md").read_text()
        self.assertEqual(sdd.approvals(text), ["plan"])
        self.assertEqual(sdd.read_front_matter(text).get("status"), "planned")
        self.assertRegex(text, r"(?m)^spec_hash: [0-9a-f]{12}$")
        self.assertEqual({name: (folder / name).read_bytes() for name in kept}, kept)


    def test_REQ_CHG_003_N4_mini_has_a_single_gate(self):
        folder = self.uniform("mini", design=PAR_DESIGN, tasks=PAR_TASKS)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("approve", "spec", "--evidence", "ok (operator)")
        self.assertEqual(code, 1, out)
        self.assertIn("error: mini changes have a single gate: sdd.py approve plan", out)
        text = (folder / "proposal.md").read_text()
        self.assertEqual(sdd.read_front_matter(text).get("status"), "draft")
        self.assertNotIn("| spec |", text)
        self.assertEqual(snapshot(self.repo.root), before)


    def planned_mini(self):
        folder = self.uniform("mini", design=PAR_DESIGN, tasks=PAR_TASKS)
        self.repo.ok("approve", "plan", "--evidence", "ok (operator)")
        return folder

    def test_REQ_CHG_003_N2_N3_spec_lock(self):
        with self.subTest("REQ-CHG-003.N3"):
            folder = self.planned_mini()
            design, tasks = folder / "design.md", folder / "tasks.md"
            design.write_text(design.read_text() + "- Approach: one regex\n")
            tasks.write_text(tasks.read_text() + "- [ ] T3 REQ-PAR-001.S1 Another check\n")
            before = snapshot(self.repo.root)
            code, out = self.repo.run("check")
            self.assertNotIn("the spec changed since it was approved", out)
            self.assertEqual(sdd.read_front_matter((folder / "proposal.md").read_text()).get("status"), "planned")
            self.assertEqual(snapshot(self.repo.root), before)
        with self.subTest("REQ-CHG-003.N2"):
            self.setUp()
            folder = self.planned_mini()
            spec = folder / "spec.md"
            spec.write_text(spec.read_text().replace("return the total number of minutes.",
                                                     "return the total number of seconds.", 1))
            before = snapshot(self.repo.root)
            code, out = self.repo.run("check")
            self.assertEqual(code, 1, out)
            self.assertIn("the spec changed since it was approved", out)
            self.assertEqual(sdd.read_front_matter((folder / "proposal.md").read_text()).get("status"), "planned")
            self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_CHG_003_B1_B2_size_cap(self):
        folder = self.uniform("mini", design=PAR_DESIGN, tasks=PAR_TASKS)
        lines = sdd.counted_lines(sdd.change_text(folder / "proposal.md"))
        known = folder / "spec.md"
        base = known.read_text()

        def pad(n):
            known.write_text(base.replace("## Known gaps\n", "## Known gaps\n" + "- gap\n" * n, 1))
        pad(200 - lines)
        self.assertEqual(sdd.counted_lines(sdd.change_text(folder / "proposal.md")), 200)
        code, out = self.repo.run("check")
        self.assertNotIn("size cap", out)  # REQ-CHG-003.B1
        pad(201 - lines)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertIn("size cap: 201 lines > 200 for mini; trim, or split into smaller changes", out)  # REQ-CHG-003.B2
        self.assertEqual(snapshot(self.repo.root), before)


    @staticmethod
    def par_reqs(n):
        return "\n".join(PAR_REQS.replace("REQ-PAR-001", f"REQ-PAR-{i:03d}") for i in range(1, n + 1))

    def earlier_standard(self, slug="y", reqs=None):
        """A standard change in the earlier layout: proposal.md and spec-delta.md, no spec.md."""
        folder = self.uniform("standard", slug=slug, reqs=reqs or PAR_REQS)
        (folder / "spec.md").rename(folder / "spec-delta.md")
        return folder

    def test_REQ_CHG_004_S1_S2_S3_S5_N2_earlier_layouts_are_read(self):
        with self.subTest("REQ-CHG-004.S1"):
            old = earlier_mini(self.repo.root, "0009-x", reqs=self.par_reqs(2))
            self.repo.root.joinpath("specs/.sdd/active").write_text("0009-x\n")
            before = snapshot(self.repo.root)
            out = self.repo.ok("status")
            self.assertIn("2 requirements · scenarios: 2 happy, 2 negative, 0 boundary", out)
            self.assertEqual(snapshot(self.repo.root), before)
        with self.subTest("REQ-CHG-004.S3"):
            code, out = self.repo.run("round", "--change", "0009-x")
            self.assertEqual(code, 0, out)
            self.assertIn("### Round 1", (old / "spec.md").read_text())
            self.assertIn("specs/changes/0009-x/spec.md", out)
            self.assertFalse((old / "clarifications.md").exists())
        with self.subTest("REQ-CHG-004.S2"):
            self.setUp()
            folder = self.earlier_standard(reqs=self.par_reqs(3))
            before = snapshot(self.repo.root)
            out = self.repo.ok("status")
            self.assertIn("3 requirements · scenarios: 3 happy, 3 negative, 0 boundary", out)
            self.assertFalse((folder / "spec.md").exists())
            self.assertEqual(snapshot(self.repo.root), before)
        with self.subTest("REQ-CHG-004.S5"):
            self.setUp()
            folder = self.earlier_standard()
            set_file_section(folder / "clarifications.md", "Clarifications", ROUND_DONE.replace("DUR", "PAR"))
            self.repo.ok("approve", "spec", "--evidence", "ok (operator)")
            before = snapshot(self.repo.root)
            code, out = self.repo.run("check", "--change", folder.name)
            self.assertNotIn("the spec changed since it was approved", out)
            self.assertEqual(snapshot(self.repo.root), before)
        with self.subTest("REQ-CHG-004.N2"):
            self.setUp()
            old = earlier_mini(self.repo.root, "0009-x", reqs=PAR_REQS, sections={
                "Known gaps": "- None\n", "Design notes": PAR_DESIGN, "Tasks": PAR_TASKS})
            self.repo.root.joinpath("specs/.sdd/active").write_text("0009-x\n")
            self.repo.set_topics("0009-x", COVERED_TOPICS)
            self.repo.ok("approve", "plan", "--evidence", "ok (operator)")
            spec = old / "spec.md"
            spec.write_text(spec.read_text().replace("return the total number of minutes.",
                                                     "return the total number of seconds.", 1))
            before = snapshot(self.repo.root)
            code, out = self.repo.run("check", "--change", "0009-x")
            self.assertEqual(code, 1, out)
            self.assertIn("the spec changed since it was approved", out)
            self.assertEqual(sdd.read_front_matter(spec.read_text()).get("status"), "planned")
            self.assertEqual(snapshot(self.repo.root), before)


    def test_REQ_CHG_004_N1_both_spec_files_is_an_error(self):
        folder = self.uniform("standard", slug="w")
        (folder / "spec-delta.md").write_text((folder / "spec.md").read_text())
        self.uniform("mini", slug="v", reqs=PAR_REQS.replace("REQ-PAR-001", "REQ-PAR-002"))  # another change
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check", "--change", folder.name)
        self.assertEqual(code, 1, out)
        self.assertIn("the change has both spec.md and spec-delta.md: keep one", out)
        self.assertEqual(snapshot(self.repo.root), before)
        code, out = self.repo.run("check")  # the other change, active: not reported, no traceback
        self.assertNotIn("both spec.md and spec-delta.md", out)
        self.assertNotIn("Traceback", out)


    def verified_uniform_mini(self, slug="z"):
        folder = self.uniform("mini", slug=slug, reqs=VALID_REQS.replace("DUR", "PAR"))
        set_file_section(folder / "design.md", "Design notes", "- Test command: `python3 -m unittest`\n")
        set_file_section(folder / "tasks.md", "Tasks", DONE_TASKS.split("## Tasks\n", 1)[1].replace("DUR", "PAR"))
        set_file_section(folder / "verification.md", "Verification", "Verdict: PASS\n")
        self.repo.write("tests/test_par.py", "REQ_PAR_001_S1 REQ_PAR_001_N1")
        self.repo.ok("approve", "plan", "--evidence", "ok (operator)")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.ok("advance", "verified")
        return folder

    def test_REQ_CHG_004_S4_B2_archive_keeps_the_files(self):
        with self.subTest("REQ-CHG-004.S4"):
            a = earlier_mini(self.repo.root, "0001-a").parent.parent / "archive" / "0001-a"
            a.parent.mkdir(parents=True, exist_ok=True)
            (self.repo.root / "specs/changes/0001-a").rename(a)
            b = a.parent / "0002-b"
            b.mkdir()
            (b / "proposal.md").write_text("---\nid: 0002-b\nsize: standard\nstatus: archived\n---\n")
            (b / "spec-delta.md").write_text("## Requirements\n")
            kept = {p: p.read_bytes() for p in sorted(a.parent.rglob("*")) if p.is_file()}
            folder = self.verified_uniform_mini()
            self.assertEqual(folder.name, "0003-z")
            code, out = self.repo.run("archive")
            self.assertEqual(code, 0, out)
            archived = self.repo.root / "specs/archive/0003-z"
            self.assertEqual(sorted(p.name for p in archived.iterdir()), sorted(UNIFORM_FILES))
            self.assertEqual({p: p.read_bytes() for p in kept}, kept)
            self.assertEqual(sorted(p for p in a.parent.rglob("*") if p.is_file() and "0003-z" not in str(p)),
                             sorted(kept))
        with self.subTest("REQ-CHG-004.B2"):
            self.setUp()
            folder = self.earlier_standard(reqs=VALID_REQS.replace("DUR", "PAR"))
            set_file_section(folder / "clarifications.md", "Clarifications", ROUND_DONE.replace("DUR", "PAR"))
            self.repo.ok("approve", "spec", "--evidence", "ok (operator)")
            set_file_section(folder / "design.md", "Test strategy", "- Test command: `python3 -m unittest`\n")
            self.repo.ok("advance", "designed")
            set_file_section(folder / "tasks.md", "Tasks", DONE_TASKS.split("## Tasks\n", 1)[1].replace("DUR", "PAR"))
            set_file_section(folder / "verification.md", "Verification", "Verdict: PASS\n")
            self.repo.write("tests/test_par.py", "REQ_PAR_001_S1 REQ_PAR_001_N1")
            self.repo.ok("approve", "plan", "--evidence", "ok (operator)")
            self.repo.ok("advance", "implementing")
            self.repo.ok("advance", "verifying")
            self.repo.ok("approve", "results", "--evidence", "ok (operator)")
            files = {p.name: p.read_bytes() for p in folder.iterdir()}
            code, out = self.repo.run("archive", "--change", folder.name)
            self.assertEqual(code, 0, out)
            archived = self.repo.root / "specs/archive" / folder.name
            self.assertEqual(sorted(p.name for p in archived.iterdir()), sorted(files))
            self.assertFalse((archived / "spec.md").exists())
            for name, data in files.items():
                now = (archived / name).read_bytes()
                if name == "proposal.md":
                    now = now.replace(b"status: archived", b"status: verified")
                self.assertEqual(now, data, name)


    def test_REQ_CHG_004_B1_numbering_over_earlier_layouts(self):
        changes, archive = self.repo.root / "specs/changes", self.repo.root / "specs/archive"
        for base, cid in ((changes, "0038-q"), (archive, "0041-r")):
            folder = base / cid
            folder.mkdir(parents=True)
            (folder / "proposal.md").write_text(f"---\nid: {cid}\nsize: standard\nstatus: draft\n---\n")
            (folder / "spec-delta.md").write_text("## Requirements\n")
        r = {p: p.read_bytes() for p in (archive / "0041-r").iterdir()}
        code, out = self.repo.run("new", "fix", "--title", "Fix", "--capability", "parser=PAR")
        self.assertEqual(code, 0, out)
        self.assertIn("active change: 0042-fix", out)
        self.assertEqual({p: p.read_bytes() for p in (archive / "0041-r").iterdir()}, r)


    def test_REQ_PRP_001_S5_N15_topics_in_the_uniform_files(self):
        folder = self.uniform("mini")
        code, out = self.repo.run("check")
        self.assertNotIn("topic", out.lower())  # REQ-PRP-001.S5
        spec = folder / "spec.md"
        spec.write_text(spec.read_text() + "\n## Topics\n" + COVERED_TOPICS)
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertEqual(code, 1, out)
        self.assertIn("the change has two '## Topics' sections", out)  # REQ-PRP-001.N15
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_EVD_002_B5_mutations_in_a_mini_tasks_file(self):
        folder = self.uniform("mini", design=PAR_DESIGN, tasks=PAR_TASKS)
        main = folder / "proposal.md"
        lines = sdd.counted_lines(sdd.change_text(main))
        tasks = folder / "tasks.md"
        entry = "- M1 REQ-PAR-001.N1 src/par.py\n  - find: `if not text:`\n  - replace: `if False:`\n"
        tasks.write_text(tasks.read_text() + "\n## Mutations\n" + entry + "".join(f"- note {i}\n" for i in range(26)))
        before = snapshot(self.repo.root)
        code, out = self.repo.run("check")
        self.assertNotIn("M1", out)
        self.assertEqual(sdd.counted_lines(sdd.change_text(main)), lines)
        secs = sdd.sections(sdd.strip_comments(sdd.change_text(main)))
        self.assertEqual(len(sdd.parse_mutations(secs["Mutations"])), 1)
        self.assertEqual(snapshot(self.repo.root), before)



FILLED_SECTIONS = {
    "Intent": "Parse durations for the timesheet.\n",
    "Scope": "- In: hours and minutes\n- Out: seconds\n",
    "Requirements": PAR_REQS,
    "Known gaps": "- Huge numbers overflow\n",
    "Design notes": PAR_DESIGN + "- Approach: one regex\n",
    "Tasks": PAR_TASKS + "\n## Mutations\n- M1 REQ-PAR-001.N1 src/par.py\n  - find: `if not t:`\n  - replace: `if 0:`\n",
    "Verification": "Verdict: PASS\n",
    "Open questions": "- none left\n",
    "Clarifications": "### Round 1 — 2026-12-01 · Critic: same session\n\n| REQ | Verdict | Notes |\n"
                      "| --- | --- | --- |\n| REQ-PAR-001 | ok | |\n",
    "Amendments": "- A1 2026-12-02: a reason → a change\n",
}


class MigrateTests(Base):
    """REQ-CHG-005, REQ-CHG-002.S4 S5: migrate moves the changes in specs/changes/ to the uniform files."""

    def setUp(self):
        super().setUp()
        self.init()
        self.changes = self.repo.root / "specs/changes"

    def migrate(self):
        return self.repo.run("migrate")

    def assert_lines_kept(self, old: bytes, folder: Path, added=(MINI_DESIGN_LABEL, MINI_PROPOSAL_LABEL), skip=()):
        """Every line of the old spec.md is in exactly one new file, byte for byte and in its order
        (`skip`: files written from the templates, which hold no old line)."""
        old_lines = old.decode().splitlines(keepends=True)
        new_lines = []
        for name in [n for n in UNIFORM_FILES[:-1] if n not in skip]:
            lines = [l for l in (folder / name).read_bytes().decode().splitlines(keepends=True)
                     if l.rstrip("\r\n") not in added]
            it = iter(old_lines)
            self.assertTrue(all(any(l == o for o in it) for l in lines), f"{name}: lines out of order or changed")
            new_lines += lines
        self.assertEqual(sorted(new_lines), sorted(old_lines))

    def test_REQ_CHG_005_S1_migrate_moves_an_earlier_mini_draft(self):
        folder = earlier_mini(self.repo.root, "0009-x", sections=FILLED_SECTIONS)
        old = (folder / "spec.md").read_bytes()
        code, out = self.migrate()
        self.assertEqual(code, 0, out)
        self.assertEqual(sorted(p.name for p in folder.iterdir()), sorted(UNIFORM_FILES))
        self.assertEqual(out.splitlines(), ["moved 0009-x to the uniform files",
                                            "moved 1 change(s); specs/archive/ unchanged"])
        self.assert_lines_kept(old, folder)
        proposal = (folder / "proposal.md").read_text()
        front = old.decode()[:old.decode().index("\n---\n") + 5]
        self.assertTrue(proposal.startswith(front))
        spec = (folder / "spec.md").read_text()
        self.assertEqual([l for l in spec.splitlines() if l.startswith("## ")], ["## Requirements", "## Known gaps"])
        self.assertEqual((folder / "execution-log.md").read_text(), LOG_HEADER)
        tasks = (folder / "tasks.md").read_text()
        self.assertEqual([l for l in tasks.splitlines() if l.startswith("## ")], ["## Tasks", "## Mutations"])
        # REQ-CHG-002.S4: the labels go to design.md and proposal.md only
        design = (folder / "design.md").read_text().splitlines()
        self.assertEqual(design[0], MINI_DESIGN_LABEL)
        lines = proposal.splitlines()
        self.assertEqual(lines[lines.index("# 0009-x — X") + 1], MINI_PROPOSAL_LABEL)
        for name in ("spec.md", "clarifications.md", "tasks.md", "verification.md"):
            self.assertFalse(any(l.startswith("> Mini change:") for l in (folder / name).read_text().splitlines()),
                             name)
        with self.subTest("REQ-CHG-002.S5"):
            self.setUp()
            folder = earlier_mini(self.repo.root, "0009-x")
            spec = folder / "spec.md"
            spec.write_text(spec.read_text().replace("# 0009-x — X\n\n", "", 1))
            self.assertNotIn("# 0009-x", spec.read_text())
            code, out = self.migrate()
            self.assertEqual(code, 0, out)
            lines = (folder / "proposal.md").read_text().splitlines()
            close = lines.index("---", 1)
            self.assertEqual(lines[close + 1], MINI_PROPOSAL_LABEL)


    def earlier_standard(self, cid="0010-y", log=True):
        """A standard draft in the earlier layout: proposal.md, spec-delta.md and the other files of 1.7.0."""
        folder = self.changes / cid
        folder.mkdir(parents=True)
        (folder / "proposal.md").write_text(f"---\nid: {cid}\ntitle: Y\ntype: feature\nsize: standard\n"
                                            "assurance: internal\nstatus: draft\ncapabilities: parser=PAR\n"
                                            f"created: 2026-12-01\n---\n\n# {cid} — Y\n\n## Intent\nY.\n")
        (folder / "spec-delta.md").write_text("<!-- old comment -->\n\n## Requirements\n" + PAR_REQS
                                              + "\n## Known gaps\n- None\n")
        for name in ("clarifications.md", "design.md", "tasks.md", "verification.md"):
            (folder / name).write_text(f"## {name}\nsome text\n")
        if log:
            (folder / "execution-log.md").write_text(LOG_HEADER + "| a | b | c | d | e |\n")
        return folder

    def files(self, folder):
        return {p.name: p.read_bytes() for p in folder.iterdir()}

    def test_REQ_CHG_005_S2_migrate_renames_spec_delta(self):
        folder = self.earlier_standard()
        before = self.files(folder)
        code, out = self.migrate()
        self.assertEqual(code, 0, out)
        self.assertEqual(out.splitlines(), ["moved 0010-y to the uniform files",
                                            "moved 1 change(s); specs/archive/ unchanged"])
        after = self.files(folder)
        self.assertEqual(after["spec.md"], before["spec-delta.md"])
        self.assertNotIn("spec-delta.md", after)
        for name in ("proposal.md", "clarifications.md", "design.md", "tasks.md", "verification.md",
                     "execution-log.md"):
            self.assertEqual(after[name], before[name], name)

    def test_REQ_CHG_005_S3_archive_untouched(self):
        earlier_mini(self.repo.root, "0009-x", sections=FILLED_SECTIONS)
        self.earlier_standard()
        self.repo.ok("new", "z", "--title", "Z", "--capability", "parser=PAR")
        self.assertTrue((self.changes / "0011-z").exists())
        archive = self.repo.root / "specs/archive"
        archive.mkdir(exist_ok=True)
        earlier_mini(self.repo.root, "0001-a").rename(archive / "0001-a")
        b = archive / "0002-b"
        b.mkdir()
        (b / "proposal.md").write_text("---\nid: 0002-b\nsize: standard\nstatus: archived\n---\n")
        (b / "spec-delta.md").write_text("## Requirements\n")
        (self.repo.root / "specs/.sdd/active").write_text("0010-y\n")
        z = self.files(self.changes / "0011-z")
        kept = snapshot(archive)
        active = (self.repo.root / "specs/.sdd/active").read_bytes()
        code, out = self.migrate()
        self.assertEqual(code, 0, out)
        self.assertEqual(out.splitlines()[-1], "moved 2 change(s); specs/archive/ unchanged")
        self.assertEqual(self.files(self.changes / "0011-z"), z)
        self.assertEqual(snapshot(archive), kept)
        self.assertEqual((self.repo.root / "specs/.sdd/active").read_bytes(), active)

    def test_REQ_CHG_005_S4_lock_holds(self):
        folder = earlier_mini(self.repo.root, "0009-x", sections=dict(FILLED_SECTIONS, Topics=COVERED_TOPICS,
                                                                      Verification="", Amendments=""))
        (self.repo.root / "specs/.sdd/active").write_text("0009-x\n")
        self.repo.ok("approve", "intent", "--evidence", "ok (operator)")
        self.repo.ok("approve", "plan", "--evidence", "ok (operator)")
        text = (folder / "spec.md").read_text()
        fm = sdd.read_front_matter(text)
        self.assertTrue(fm.get("spec_hash") and fm.get("intent_hash"))
        front = text[:text.index("\n---\n") + 5]
        code, out = self.migrate()
        self.assertEqual(code, 0, out)
        code, out = self.repo.run("check", "--change", "0009-x")
        self.assertNotIn("the spec changed since it was approved", out)
        self.assertNotIn("intent", out.lower())
        proposal = (folder / "proposal.md").read_text()
        self.assertTrue(proposal.startswith(front))
        self.assertEqual(sdd.read_front_matter(proposal).get("status"), "planned")

    def test_REQ_CHG_005_S5_extra_files_kept(self):
        data = b"# Stakeholder return\nChange: 0042-v\nStakeholder: finance\n\n## Points\n- P1 gift cards\n"
        fingerprint = return_fingerprint(data)
        folder = earlier_mini(self.repo.root, "0042-v", extra_fm=f"stakeholder_returns: finance={fingerprint}\n")
        (folder / "solution.md").write_text("a solution\n")
        (folder / "stakeholders/returns").mkdir(parents=True)
        (folder / "stakeholders/returns/finance.md").write_bytes(data)
        (self.repo.root / "specs/.sdd/active").write_text("0042-v\n")
        _, before_out = self.repo.run("check", "--change", "0042-v")
        extra = {p: p.read_bytes() for p in [folder / "solution.md"] + sorted((folder / "stakeholders").rglob("*"))
                 if p.is_file()}
        code, out = self.migrate()
        self.assertEqual(code, 0, out)
        self.assertEqual({p: p.read_bytes() for p in extra}, extra)
        code, out = self.repo.run("check", "--change", "0042-v")
        for line in out.splitlines():
            self.assertFalse("finance" in line and ("missing" in line or "changed" in line), line)

    def test_REQ_CHG_005_N1_N2_N6_refusals_write_nothing(self):
        cases = (("REQ-CHG-005.N1", "0011-w", "error: 0011-w has both spec.md and spec-delta.md: keep one, "
                                               "then run migrate again"),
                 ("REQ-CHG-005.N2", "0012-u", "error: 0012-u: spec.md has no front matter, so it can't be moved"),
                 ("REQ-CHG-005.N6", "0009-x", "error: 0009-x: design.md already exists, so it can't be moved"))
        for scenario, cid, error in cases:
            with self.subTest(scenario):
                self.setUp()
                x = earlier_mini(self.repo.root, "0009-x")
                if scenario.endswith("N1"):
                    w = self.changes / "0011-w"
                    w.mkdir()
                    for name in ("proposal.md", "spec.md", "spec-delta.md"):
                        (w / name).write_text(f"## {name}\n")
                elif scenario.endswith("N2"):
                    (self.changes / "0012-u").mkdir()
                    (self.changes / "0012-u/spec.md").write_text("# no front matter\n\n## Requirements\n")
                else:
                    (x / "design.md").write_text("## Design notes\nby hand\n")
                before = snapshot(self.changes)
                code, out = self.migrate()
                self.assertEqual(code, 1, out)
                self.assertEqual(out.strip(), error)
                self.assertEqual(snapshot(self.changes), before)

    def test_REQ_CHG_005_N7_unclosed_comment(self):
        earlier_mini(self.repo.root, "0009-x")
        s = self.changes / "0013-s"
        s.mkdir()
        (s / "spec.md").write_text("---\nid: 0013-s\nsize: mini\nstatus: draft\n---\n\n## Requirements\n<!--\n"
                                   "### REQ-PAR-001 Hidden\n\n## Design notes\n- Test command: x\n\n## Tasks\n- [ ] T1\n")
        before = snapshot(self.changes)
        code, out = self.migrate()
        self.assertEqual(code, 1, out)
        self.assertEqual(out.strip(), "error: 0013-s: spec.md has an unclosed comment or code fence, so it can't "
                                      "be moved: close it, then run migrate again")
        self.assertEqual(snapshot(self.changes), before)
        with self.subTest("an unclosed fence"):
            (s / "spec.md").write_text("---\nid: 0013-s\nsize: mini\nstatus: draft\n---\n\n## Requirements\n```\n"
                                       "## Tasks\n\n## Design notes\n- Test command: x\n")
            before = snapshot(self.changes)
            code, out = self.migrate()
            self.assertEqual(code, 1, out)
            self.assertIn("0013-s: spec.md has an unclosed comment or code fence", out)
            self.assertEqual(snapshot(self.changes), before)

    def test_REQ_CHG_005_N3_N4_B1_nothing_to_move(self):
        nothing = "nothing to move: every change in specs/changes/ has the uniform files"
        with self.subTest("REQ-CHG-005.B1"):
            before = snapshot(self.repo.root)
            code, out = self.migrate()
            self.assertEqual((code, out.strip()), (0, nothing))
            self.assertEqual(snapshot(self.repo.root), before)
        with self.subTest("REQ-CHG-005.N3"):
            earlier_mini(self.repo.root, "0009-x", sections=FILLED_SECTIONS)
            self.repo.ok("migrate")
            before = snapshot(self.repo.root)
            code, out = self.migrate()
            self.assertEqual((code, out.strip()), (0, nothing))
            self.assertEqual(snapshot(self.repo.root), before)
        with self.subTest("REQ-CHG-005.N4"):
            bare = Repo()
            self.addCleanup(bare.close)
            code, out = bare.run("migrate")
            self.assertEqual(code, 1, out)
            self.assertEqual(out.strip(), "error: this repository is not initialized: run `sdd init` first")
            self.assertEqual(snapshot(bare.root), {})

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "permissions don't apply to root")
    def test_REQ_CHG_005_N5_write_failure_rolls_back(self):
        x = earlier_mini(self.repo.root, "0009-x", sections=FILLED_SECTIONS)
        y = self.earlier_standard(log=False)
        before = self.files(y)
        y.chmod(0o555)
        self.addCleanup(y.chmod, 0o755)
        code, out = self.migrate()
        self.assertEqual(code, 1, out)
        lines = out.strip().splitlines()
        self.assertEqual(lines[0], "moved 0009-x to the uniform files")
        self.assertRegex(lines[-1], r"^error: cannot write specs/changes/0010-y/\S+: 0010-y is left as it was$")
        self.assertNotIn("change(s)", out)
        self.assertEqual(sorted(p.name for p in x.iterdir()), sorted(UNIFORM_FILES))
        self.assertEqual(self.files(y), before)

    def test_REQ_CHG_005_S6_missing_files_created(self):
        folder = self.earlier_standard(log=False)
        (folder / "verification.md").unlink()
        old_spec = (folder / "spec-delta.md").read_bytes()
        kept = {n: (folder / n).read_bytes() for n in ("proposal.md", "clarifications.md", "design.md", "tasks.md")}
        code, out = self.migrate()
        self.assertEqual(code, 0, out)
        self.assertEqual(sorted(p.name for p in folder.iterdir()), sorted(UNIFORM_FILES))
        self.assertEqual((folder / "spec.md").read_bytes(), old_spec)
        self.assertFalse((folder / "spec-delta.md").exists())
        self.assertEqual((folder / "verification.md").read_text(),
                         (sdd.TEMPLATES / "change" / "verification.md").read_text())
        self.assertEqual((folder / "execution-log.md").read_text(), LOG_HEADER)
        for name, data in kept.items():
            self.assertEqual((folder / name).read_bytes(), data, name)

    def test_REQ_CHG_005_N8_partial_write_put_back(self):
        x = earlier_mini(self.repo.root, "0009-x", sections=FILLED_SECTIONS)
        w = earlier_mini(self.repo.root, "0008-t")
        before = self.files(x)
        link = x / "verification.md"
        link.symlink_to(x / "no-such-target")
        code, out = self.migrate()
        self.assertEqual(code, 1, out)
        lines = out.strip().splitlines()
        self.assertEqual(lines[0], "moved 0008-t to the uniform files")
        self.assertEqual(lines[-1], "error: cannot write specs/changes/0009-x/verification.md: 0009-x is left as it was")
        self.assertNotIn("change(s)", out)
        self.assertEqual(sorted(p.name for p in w.iterdir()), sorted(UNIFORM_FILES))
        self.assertEqual(sorted(p.name for p in x.iterdir()), ["spec.md", "verification.md"])
        self.assertTrue(link.is_symlink())
        self.assertEqual((x / "spec.md").read_bytes(), before["spec.md"])

    def test_REQ_CHG_005_B2_B5_missing_sections_and_abandoned(self):
        with self.subTest("REQ-CHG-005.B2"):
            folder = earlier_mini(self.repo.root, "0009-x", sections=FILLED_SECTIONS)
            spec = folder / "spec.md"
            text = spec.read_text()
            for name in ("Clarifications", "Mutations", "Verification"):
                text = re.sub(rf"^## {name}\n.*?(?=^## |\Z)", "", text, count=1, flags=re.S | re.M)
            spec.write_text(text)
            old = spec.read_bytes()
            code, out = self.migrate()
            self.assertEqual(code, 0, out)
            templates = sdd.TEMPLATES / "change"
            for name in ("clarifications.md", "verification.md"):
                self.assertEqual((folder / name).read_text(), (templates / name).read_text(), name)
            tasks = (folder / "tasks.md").read_text()
            self.assertEqual([l for l in tasks.splitlines() if l.startswith("## ")], ["## Tasks"])
            self.assertTrue(tasks.startswith("## Tasks\n"))
            self.assert_lines_kept(old, folder, skip=("clarifications.md", "verification.md"))
        with self.subTest("REQ-CHG-005.B5"):
            self.setUp()
            folder = earlier_mini(self.repo.root, "0008-t", status="abandoned")
            code, out = self.migrate()
            self.assertEqual(code, 0, out)
            self.assertEqual(sorted(p.name for p in folder.iterdir()), sorted(UNIFORM_FILES))
            self.assertEqual(sdd.read_front_matter((folder / "proposal.md").read_text()).get("status"), "abandoned")

    def test_REQ_CHG_005_B3_B4_comments_fences_and_crlf(self):
        with self.subTest("REQ-CHG-005.B3"):
            reqs = PAR_REQS + "<!-- a note\n## Tasks\n-->\n```\n## Verification\n```\n"
            folder = earlier_mini(self.repo.root, "0009-x", sections=dict(FILLED_SECTIONS, Requirements=reqs))
            spec = folder / "spec.md"
            spec.write_text(spec.read_text() + "\n## Notes\na note of mine\n")
            old = spec.read_bytes()
            code, out = self.migrate()
            self.assertEqual(code, 0, out)
            new_spec = spec.read_text()
            self.assertIn("<!-- a note\n## Tasks\n-->\n```\n## Verification\n```\n", new_spec)
            self.assertLess(new_spec.index("## Requirements"), new_spec.index("<!-- a note"))
            self.assertLess(new_spec.index("```\n## Verification"), new_spec.index("## Known gaps"))
            self.assertIn("## Notes\na note of mine\n", (folder / "proposal.md").read_text())
            self.assert_lines_kept(old, folder)
        with self.subTest("REQ-CHG-005.B4"):
            self.setUp()
            folder = earlier_mini(self.repo.root, "0009-x", sections=FILLED_SECTIONS)
            spec = folder / "spec.md"
            spec.write_bytes(spec.read_bytes().replace(b"\n", b"\r\n"))
            old = spec.read_bytes()
            code, out = self.migrate()
            self.assertEqual(code, 0, out)
            self.assertEqual(sorted(p.name for p in folder.iterdir()), sorted(UNIFORM_FILES))
            moved = b"".join((folder / name).read_bytes() for name in UNIFORM_FILES[:-1])
            for line in old.splitlines(keepends=True):
                self.assertIn(line, moved)
            self.assertEqual((folder / "spec.md").read_bytes().count(b"## Requirements\r\n"), 1)
            self.assertIn(b"## Design notes\r\n", (folder / "design.md").read_bytes())
            self.assertIn(b"## Tasks\r\n", (folder / "tasks.md").read_bytes())
            self.assert_lines_kept(old, folder)


# ---------------------------------------------------------------- baseline (0025)

BASELINE_FILES = ["clarifications.md", "design.md", "execution-log.md", "findings.md", "proposal.md", "spec.md",
                  "tasks.md", "verification.md"]
CREATED_FILES = ("proposal.md, spec.md, clarifications.md, design.md, tasks.md, verification.md, "
                 "execution-log.md, findings.md")

SES_REQS = """\
### REQ-SES-001 A saved session resumes where it stopped
When a user resumes a saved session, the app shall open it at the step it was saved at.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a session saved at step 3 | the user resumes it | the app opens step 3 |
| N1 | validation | a session id that does not exist | the user resumes it | error "no such session" · nothing opens |

- N/A boundary: a session has no size limit to probe
- N/A access: every user sees every saved session (F1)
- N/A state: resuming keeps no state between runs
- N/A dependency: sessions are read from local files only

### REQ-SES-002 Saved sessions are listed
When a user opens the session list, the app shall list every saved session.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | two saved sessions | the user opens the list | both are listed |

- N/A validation: the list takes no input
- N/A boundary: the list has no size limit to probe
- N/A access: every user sees every saved session (F1)
- N/A state: listing keeps no state between runs
- N/A dependency: sessions are read from local files only
"""
SES_GAP = "- F1 every user sees every saved session (REQ-SES-002)\n"
SES_FINDINGS = "# Findings\n\n- F1 every user sees every saved session\n"
SES_ROUND = """\
### Round 1 — 2026-12-14 · Critic: fresh session

| REQ | Verdict | Notes |
| --- | --- | --- |
| REQ-SES-001 | ok | |
| REQ-SES-002 | ok | |
"""

FINDINGS_ERROR = "a baseline needs its findings report: write findings.md for the developers"
FINDINGS_READ_ERROR = "cannot read findings.md"
GAPS_ERROR = 'a baseline lists its gaps: add them under ## Known gaps, or "- None"'


SA_OWNER = "| SA Owner | the user who saved a session | sessions code |\n"
APPROVE_WORDS = "Approve the baseline (operator, chat)"
CID = "0000-app-baseline"


class BaselineBase(Base):
    """A production project and the `baseline` command (REQ-BSL-001 to REQ-BSL-004)."""

    def fresh(self):
        """A new empty repository, for the next case of a multi-scenario test."""
        self.repo = Repo()
        self.addCleanup(self.repo.close)

    def prod(self):
        self.init("production")

    def baseline(self, slug="app-baseline", *caps, title="App baseline"):
        """Run `baseline` with each `name=PREFIX` of caps; returns (exit code, output)."""
        args = ["baseline", slug, "--title", title]
        for cap in caps:
            args += ["--capability", cap]
        return self.repo.run(*args)

    def changes(self):
        base = self.repo.root / "specs" / "changes"
        return sorted(p.name for p in base.iterdir() if p.is_dir()) if base.exists() else []

    def active(self):
        return (self.repo.root / "specs/.sdd/active").read_text().strip()

    def fm(self, cid):
        return sdd.read_front_matter(self.repo.main_file(cid).read_text())

    def other_change(self, slug, prefix, status="draft", reqs=True):
        """A standard feature change made by `new`, adding REQ-<prefix>-001 when reqs, at `status`."""
        self.repo.ok("new", slug, "--title", slug.title(), "--size", "standard",
                     "--capability", f"{slug.split('-')[-1]}={prefix}")
        cid = self.changes()[-1]
        if reqs:
            self.repo.set_section(cid, "Requirements", VALID_REQS.replace("REQ-DUR-001", f"REQ-{prefix}-001"))
        main = self.repo.main_file(cid)
        main.write_text(sdd.set_front_matter(main.read_text(), "status", status))
        return cid

    def ready(self, cid="0000-app-baseline", reqs=SES_REQS, gaps=SES_GAP, findings=SES_FINDINGS,
              round_=SES_ROUND, terms=None, caps=("sessions=SES",), init=True):
        """The baseline draft 0000-app-baseline (sessions=SES) at production: covered topics, an Intent, a
        Scope and an "intent" row, the requirements, Known gaps, findings.md and a complete Critic round;
        `terms`, rows of a Terms table written after the Topics (before the intent is approved); with
        init False, the project is already initialized."""
        if init:
            self.prod()
        code, out = self.baseline(cid.split("-", 1)[1], *caps)
        self.assertEqual(code, 0, out)
        self.repo.set_topics(cid, COVERED_TOPICS)
        main = self.repo.main_file(cid)
        if terms:
            text = main.read_text()
            table = "| Term | Meaning | Source |\n| --- | --- | --- |\n" + terms
            main.write_text(re.sub(r"(^## Topics\n.*?)(?=^## )", lambda m: m.group(1) + "## Terms\n" + table + "\n",
                                   text, count=1, flags=re.S | re.M))
        set_file_section(main, "Intent", "Bring the existing session code under SDD.\n")
        set_file_section(main, "Scope", "- In: the session code\n- Out: nothing else\n")
        self.repo.ok("approve", "intent", "--evidence", "intent ok (operator, chat)")
        self.repo.set_section(cid, "Requirements", reqs)
        self.repo.set_section(cid, "Known gaps", gaps)
        self.repo.set_section(cid, "Clarifications", round_)
        folder = self.repo.change_dir(cid)
        if findings is not None:
            (folder / "findings.md").write_text(findings)
        return folder

    def check(self):
        return self.repo.run("check", "--stage", "spec")

    def refused(self, error):
        """check --stage spec exits 1 with `error` and changes no file."""
        before = snapshot(self.repo.root)
        try:
            code, out = self.check()
        except Exception as exc:  # a traceback is the wrong behavior, reported as a failure
            self.fail(f"check raised {exc!r}")
        self.assertEqual(code, 1, out)
        self.assertIn(f"  - {error}\n", out)
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def write_test(self, rel, *names):
        """A test file of the project at `rel` defining one test function per name; returns its path."""
        path = self.repo.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(f"def {name}():\n    pass\n\n" for name in names))
        return path

    def links(self, *rows, header="| Scenario | Test |", cid="0000-app-baseline"):
        """The baseline's test-links.md: the header, a separator and one row per (scenario, test)."""
        text = header + "\n| --- | --- |\n" + "".join(f"| {ref} | {test} |\n" for ref, test in rows)
        path = self.repo.change_dir(cid) / "test-links.md"
        path.write_text(text)
        return path

    def count_line(self):
        """The `  tests:` line of status (asserted present), with no file changed by status."""
        before = snapshot(self.repo.root)
        out = self.repo.ok("status")
        self.assertEqual(snapshot(self.repo.root), before)
        line = next((line for line in out.splitlines() if line.startswith("  tests: ")), None)
        self.assertIsNotNone(line, out)
        return line

    def approvable(self, names=("test_REQ_SES_001_S1", "test_REQ_SES_002_S1"), link=True, **ready):
        """The S1 baseline at clarifying: tests/test_ses.py defining `names`, a link for REQ-SES-001.N1 to
        test_unknown_session_is_refused when `link`, the gap F1, the Terms row SA Owner and findings.md."""
        ready.setdefault("terms", SA_OWNER)
        folder = self.ready(**ready)
        self.write_test("tests/test_ses.py", *names, "test_unknown_session_is_refused")
        if link:
            self.links(("REQ-SES-001.N1", "tests/test_ses.py::test_unknown_session_is_refused"))
        self.repo.ok("advance", "clarifying")
        return folder

    def approve(self, decision, evidence=APPROVE_WORDS, *extra):
        """approve spec on 2026-12-14 with the evidence and `--tests decision` (none when decision is None)."""
        args = ["approve", "spec", "--evidence", evidence, *extra]
        if decision is not None:
            args += ["--tests", decision]
        with mock.patch.object(sdd, "today", return_value="2026-12-14"):
            return self.repo.run(*args)

    def archive_change(self, cid):
        """Move the change to specs/archive/ as an approval that archives it does, status archived."""
        source = self.repo.root / "specs/changes" / cid
        target = self.repo.root / "specs/archive" / cid
        self.assertTrue(source.is_dir(), f"no change folder {cid}")
        target.parent.mkdir(parents=True, exist_ok=True)
        main = source / "proposal.md"
        main.write_text(sdd.set_front_matter(main.read_text(), "status", "archived"))
        source.rename(target)
        (self.repo.root / "specs/.sdd/active").write_text("\n")


class BaselineNewTests(BaselineBase):
    """REQ-BSL-001: a project with no archived change gets an initial baseline, numbered 0000."""

    def test_REQ_BSL_001_S1_S2_S3_initial_baseline_numbered_0000(self):
        cid = "0000-app-baseline"
        with self.subTest("REQ-BSL-001.S1"):
            self.prod()
            code, out = self.baseline("app-baseline", "sessions=SES")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.changes(), [cid])
            folder = self.repo.root / "specs/changes" / cid
            self.assertEqual(sorted(p.name for p in folder.iterdir()), BASELINE_FILES)
            findings = (folder / "findings.md").read_text()
            self.assertTrue(findings.startswith("# Findings\n"), findings)
            self.assertEqual(findings.count("<!--"), 1)
            self.assertEqual(findings.count("-->"), 1)
            self.assertTrue(findings.rstrip().endswith("-->"), findings)
            self.assertEqual(sdd.strip_comments(findings).split(), ["#", "Findings"])
            fm = self.fm(cid)
            for key, value in (("type", "feature"), ("size", "standard"), ("baseline_from", "none"),
                               ("assurance", "production"), ("status", "draft"),
                               ("capabilities", "sessions=SES")):
                self.assertEqual(fm.get(key), value, key)
            self.assertEqual(self.active(), cid)
            self.assertIn(f"created specs/changes/{cid}/ ({CREATED_FILES}) "
                          "(initial baseline, size: standard, assurance: production)", out)

        with self.subTest("REQ-BSL-001.S2"):
            self.archive_change(cid)
            code, out = self.repo.run("new", "fix", "--title", "Fix", "--capability", "sessions=SES")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.changes(), ["0001-fix"])

        with self.subTest("REQ-BSL-001.S3"):
            self.fresh()
            self.prod()
            code, out = self.repo.run("new", "fix", "--title", "Fix", "--capability", "parser=PAR")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.changes(), ["0001-fix"])
            for base in ("changes", "archive"):
                self.assertEqual([p.name for p in (self.repo.root / "specs" / base).iterdir()
                                  if p.name.startswith("0000-")], [])

    def test_REQ_BSL_001_B1_B2_next_number_after_a_0000_folder_and_no_capability(self):
        with self.subTest("REQ-BSL-001.B1"):
            self.prod()
            code, out = self.baseline("app-baseline")
            self.assertEqual(code, 0, out)
            self.repo.ok("advance", "abandoned")
            old = self.repo.root / "specs/changes/0000-app-baseline"
            before = snapshot(old)
            code, out = self.baseline("second", title="Second")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.changes(), ["0000-app-baseline", "0001-second"])
            self.assertEqual(self.fm("0001-second").get("baseline_from"), "none")
            self.assertIn("(initial baseline", out)
            self.assertEqual(snapshot(old), before)

        with self.subTest("REQ-BSL-001.B2"):
            self.fresh()
            self.prod()
            code, out = self.baseline("app", title="App")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.changes(), ["0000-app"])
            main = self.repo.main_file("0000-app").read_text()
            self.assertRegex(main, r"(?m)^capabilities:[ \t]*$")
            self.assertEqual(self.fm("0000-app").get("capabilities"), "")

    def test_REQ_BSL_001_S4_B3_notes_for_open_changes_that_add_requirements(self):
        note = ("note: {} is still '{}' and adds requirements; abandon it (sdd.py advance abandoned) "
                "if the baseline records them")
        with self.subTest("REQ-BSL-001.S4"):
            self.prod()
            spec = self.other_change("app-spec", "SES", status="spec-approved")
            export = self.other_change("export", "EXP")
            self.assertEqual([spec, export], ["0001-app-spec", "0002-export"])
            before = snapshot(self.repo.root / "specs/changes")
            code, out = self.baseline("app", title="App")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.changes(), ["0000-app", "0001-app-spec", "0002-export"])
            self.assertIn("(initial baseline", out)
            self.assertIn(note.format("0001-app-spec", "spec-approved"), out.splitlines())
            self.assertIn(note.format("0002-export", "draft"), out.splitlines())
            after = snapshot(self.repo.root / "specs/changes")
            self.assertEqual({k: v for k, v in after.items() if not k.startswith("0000-app")}, before)

        with self.subTest("REQ-BSL-001.B3"):
            self.fresh()
            self.prod()
            docs = self.other_change("docs", "DOC", reqs=False)
            self.assertEqual(docs, "0001-docs")
            code, out = self.baseline("app", title="App")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.changes()[0], "0000-app")
            self.assertEqual([line for line in out.splitlines() if line.startswith("note:") and docs in line], [])

    def test_REQ_BSL_001_N1_N3_bad_slug_and_uninitialized_project_refused(self):
        with self.subTest("REQ-BSL-001.N1"):
            self.prod()
            active = (self.repo.root / "specs/.sdd/active").read_bytes()
            before = snapshot(self.repo.root)
            code, out = self.baseline("Bad Slug", title="x")
            self.assertEqual(code, 1, out)
            self.assertEqual(out.strip(), "error: invalid slug 'Bad Slug': use lowercase letters, digits and hyphens")
            _, new_out = self.repo.run("new", "Bad Slug", "--title", "x")
            self.assertEqual(out, new_out)
            self.assertEqual(self.changes(), [])
            self.assertEqual((self.repo.root / "specs/.sdd/active").read_bytes(), active)
            self.assertEqual(snapshot(self.repo.root), before)

        with self.subTest("REQ-BSL-001.N3"):
            self.fresh()
            code, out = self.baseline("app", title="App")
            self.assertEqual(code, 1, out)
            self.assertIn("error: this repository is not initialized: run `sdd init` first", out)
            self.assertFalse((self.repo.root / "specs/changes").exists())
            self.assertEqual(snapshot(self.repo.root), {})

    def test_REQ_BSL_001_N4_a_second_baseline_refused_while_one_is_open(self):
        self.prod()
        code, out = self.baseline("app-baseline", "sessions=SES")
        self.assertEqual(code, 0, out)
        before = snapshot(self.repo.root)
        code, out = self.baseline("again", title="Again")
        self.assertEqual(code, 1, out)
        self.assertIn("error: baseline 0000-app-baseline is still open (draft): approve or abandon it first", out)
        self.assertEqual(self.changes(), ["0000-app-baseline"])
        self.assertEqual(self.active(), "0000-app-baseline")
        self.assertEqual(snapshot(self.repo.root), before)


class BaselineCatchUpTests(BaselineBase):
    """REQ-BSL-002: a project with an archived change gets a catch-up baseline that lists what changed since."""

    def setUp(self):
        super().setUp()
        env = mock.patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": str(self.repo.root.parent)})
        env.start()
        self.addCleanup(env.stop)

    def fresh(self):
        super().fresh()
        os.environ["GIT_CEILING_DIRECTORIES"] = str(self.repo.root.parent)

    def archived(self, cid):
        """An archived change folder: its proposal.md at status archived."""
        self.repo.write(f"specs/archive/{cid}/proposal.md",
                        f"---\nid: {cid}\ntitle: {cid}\ntype: feature\nsize: standard\nassurance: production\n"
                        "status: archived\ncapabilities:\n---\n\n# archived\n")

    def open_change(self, cid, status="draft"):
        """An open change folder holding only its proposal.md."""
        self.repo.write(f"specs/changes/{cid}/proposal.md",
                        f"---\nid: {cid}\ntitle: {cid}\ntype: feature\nsize: standard\nassurance: production\n"
                        f"status: {status}\ncapabilities:\n---\n\n# open\n")

    def s1_repo(self, git_repo=True, commit_archive=True, edits=True):
        """The S1 repository: 0001-a and src/ in the base commit, 0046-ui-theme-editor added by commit C,
        a draft 0047-x, and since C src/app.py edited and src/new.py added, untracked. Returns C's hash."""
        self.prod()
        self.archived("0001-a")
        self.repo.write("src/app.py", "print('v1')\n")
        self.repo.write("src/old.py", "print('old')\n")
        self.repo.write(".gitignore", "build/\n")
        commit = None
        if git_repo:
            git(self.repo.root, "init", "-q")
            git(self.repo.root, "add", "-A")
            git(self.repo.root, "commit", "-qm", "base")
        self.archived("0046-ui-theme-editor")
        if git_repo and commit_archive:
            git(self.repo.root, "add", "specs/archive/0046-ui-theme-editor")
            git(self.repo.root, "commit", "-qm", "archive 0046")
            commit = git(self.repo.root, "rev-parse", "HEAD").strip()
        self.open_change("0047-x")
        if edits:
            self.repo.write("src/app.py", "print('v2')\n")
            self.repo.write("src/new.py", "print('new')\n")
        return commit

    def lines_after(self, out, line, count):
        """The `count` output lines that follow the whole line `line`, which must be present."""
        lines = out.splitlines()
        self.assertIn(line, lines)
        at = lines.index(line)
        return lines[at + 1:at + 1 + count]

    def test_REQ_BSL_002_S1_B1_B2_catch_up_from_the_last_archived_change(self):
        since = "0046-ui-theme-editor"
        with self.subTest("REQ-BSL-002.S1"):
            commit = self.s1_repo()
            other = snapshot(self.repo.root / "specs/changes/0047-x")
            code, out = self.baseline("catch-up", title="Catch-up")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.changes(), ["0047-x", "0048-catch-up"])
            fm = self.fm("0048-catch-up")
            self.assertEqual(fm.get("type"), "feature")
            self.assertEqual(fm.get("baseline_from"), since)
            self.assertEqual(len(commit), 40)
            self.assertEqual(fm.get("baseline_commit"), commit)
            self.assertIn("(catch-up baseline, size: standard, assurance: production)", out)
            self.assertEqual(self.lines_after(out, f"catch-up baseline: covers what changed since {since} "
                                                   f"(commit {commit[:12]})", 3),
                             [f"changed since {since}: 2 file(s)", "  src/app.py", "  src/new.py"])
            self.assertEqual(snapshot(self.repo.root / "specs/changes/0047-x"), other)

        with self.subTest("REQ-BSL-002.B1"):
            self.fresh()
            self.prod()
            self.archived("0000-app-baseline")
            git(self.repo.root, "init", "-q")
            git(self.repo.root, "add", "-A")
            git(self.repo.root, "commit", "-qm", "baseline")
            code, out = self.baseline("catch-up", title="Catch-up")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.changes(), ["0001-catch-up"])
            self.assertEqual(self.fm("0001-catch-up").get("baseline_from"), "0000-app-baseline")
            self.assertIn("catch-up baseline: covers what changed since 0000-app-baseline", out)

        with self.subTest("REQ-BSL-002.B2"):
            self.fresh()
            self.s1_repo()
            self.open_change("0050-y")
            code, out = self.baseline("catch-up", title="Catch-up")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.changes(), ["0047-x", "0050-y", "0051-catch-up"])
            self.assertEqual(self.fm("0051-catch-up").get("baseline_from"), since)

    def test_REQ_BSL_002_B3_B4_specs_left_out_deleted_listed_ignored_left_out(self):
        since = "0046-ui-theme-editor"
        with self.subTest("REQ-BSL-002.B3"):
            self.s1_repo(edits=False)
            living = "specs/capabilities/x/spec.md"
            self.repo.write(living, "---\ncapability: x\nprefix: XX\n---\n\n## Requirements\n")
            git(self.repo.root, "add", living)
            git(self.repo.root, "commit", "-qm", "living spec")
            self.repo.write(living, "---\ncapability: x\nprefix: XX\n---\n\n## Requirements\n\nedited\n")
            code, out = self.baseline("catch-up", title="Catch-up")
            self.assertEqual(code, 0, out)
            self.assertIn(f"changed since {since}: 0 file(s)", out.splitlines())
            self.assertEqual([line for line in out.splitlines() if line.startswith("  ")], [])
            self.assertNotIn("specs/", "\n".join(line for line in out.splitlines() if not line.startswith("created")))

        with self.subTest("REQ-BSL-002.B4"):
            self.fresh()
            self.s1_repo(edits=False)
            (self.repo.root / "src/old.py").unlink()
            self.repo.write("build/out.js", "built\n")
            code, out = self.baseline("catch-up", title="Catch-up")
            self.assertEqual(code, 0, out)
            self.assertIn("  src/old.py", out.splitlines())
            self.assertNotIn("build/out.js", out)
            self.assertEqual(self.lines_after(out, f"changed since {since}: 1 file(s)", 1), ["  src/old.py"])

    def test_REQ_BSL_002_N1_a_catch_up_refused_while_a_baseline_is_open(self):
        self.s1_repo()
        code, out = self.baseline("catch-up", title="Catch-up")
        self.assertEqual(code, 0, out)
        self.repo.ok("advance", "clarifying")
        before = snapshot(self.repo.root)
        code, out = self.baseline("again", title="Again")
        self.assertEqual(code, 1, out)
        self.assertIn("error: baseline 0048-catch-up is still open (clarifying): approve or abandon it first", out)
        self.assertEqual(self.changes(), ["0047-x", "0048-catch-up"])
        self.assertEqual(snapshot(self.repo.root), before)

    def no_history(self, out, cid="0048-catch-up"):
        since = "0046-ui-theme-editor"
        self.assertEqual(self.changes(), ["0047-x", cid])
        fm = self.fm(cid)
        self.assertEqual(fm.get("baseline_from"), since)
        self.assertEqual(fm.get("baseline_commit"), "none")
        self.assertIn(f"no git history for {since}: the agent compares the whole code with the living spec",
                      out.splitlines())
        self.assertNotIn("changed since", out)
        self.assertEqual([line for line in out.splitlines() if line.startswith("  ")], [])

    def test_REQ_BSL_002_N2_N3_N4_no_history_gives_baseline_commit_none(self):
        with self.subTest("REQ-BSL-002.N2"):
            self.s1_repo(git_repo=False)
            code, out = self.baseline("catch-up", title="Catch-up")
            self.assertEqual(code, 0, out)
            self.no_history(out)

        with self.subTest("REQ-BSL-002.N3"):
            self.fresh()
            self.s1_repo(commit_archive=False)
            code, out = self.baseline("catch-up", title="Catch-up")
            self.assertEqual(code, 0, out)
            self.no_history(out)

        with self.subTest("REQ-BSL-002.N4"):
            self.fresh()
            self.s1_repo()
            empty = Path(tempfile.mkdtemp(prefix="no-git-"))
            self.addCleanup(shutil.rmtree, empty, True)
            before = snapshot(self.repo.root)
            with mock.patch.dict(os.environ, {"PATH": str(empty)}):
                code, out = self.baseline("catch-up", title="Catch-up")
            self.assertEqual(code, 0, out)
            self.no_history(out)
            after = snapshot(self.repo.root)
            written = {k for k in after if after[k] != before.get(k)} | {k for k in before if k not in after}
            self.assertEqual({k for k in written if not k.startswith("specs/changes/0048-catch-up/")},
                             {"specs/.sdd/active"})


class BaselineSizeTests(BaselineBase):
    """REQ-BSL-003: a baseline has no size cap."""

    def pad(self, cid, total):
        """Fill the Intent with lines until the change counts exactly `total` lines."""
        main = self.repo.main_file(cid)
        set_file_section(main, "Intent", "intent line 0\n")
        extra = total - sdd.counted_lines(sdd.change_text(main))
        set_file_section(main, "Intent", "".join(f"intent line {n}\n" for n in range(extra + 1)))
        self.assertEqual(sdd.counted_lines(sdd.change_text(main)), total)

    def test_REQ_BSL_003_S1_S2_B1_no_size_cap_for_a_baseline(self):
        with self.subTest("REQ-BSL-003.S1"):
            self.prod()
            code, out = self.baseline("app-baseline", "sessions=SES")
            self.assertEqual(code, 0, out)
            self.pad("0000-app-baseline", 2800)
            _, out = self.repo.run("check", "--stage", "spec")
            self.assertNotIn("size cap", out)

        with self.subTest("REQ-BSL-003.S2"):
            before = snapshot(self.repo.root)
            out = self.repo.ok("status")
            change_line = next(line for line in out.splitlines() if "requirements · scenarios" in line)
            self.assertTrue(change_line.endswith(" · 2800 lines (baseline: no size cap)"), change_line)
            self.assertNotIn("2800/400", out)
            self.assertEqual(snapshot(self.repo.root), before)

        with self.subTest("REQ-BSL-003.B1"):
            self.fresh()
            self.prod()
            self.repo.ok("new", "feat", "--title", "Feat", "--size", "standard", "--capability", "feat=FEA")
            self.pad("0001-feat", 401)
            _, out = self.repo.run("check")
            self.assertIn("size cap: 401 lines > 400 for standard; trim, or split into smaller changes", out)


class BaselineFindingsTests(BaselineBase):
    """REQ-BSL-004: a baseline documents its findings and its gaps."""

    def test_REQ_BSL_004_S1_S2_B2_B1_findings_with_text_and_gaps_accepted(self):
        with self.subTest("REQ-BSL-004.S1"):
            self.ready()
            code, out = self.check()
            self.assertEqual(code, 0, out)
            self.assertNotIn(FINDINGS_ERROR, out)
            self.assertNotIn(GAPS_ERROR, out)

        with self.subTest("REQ-BSL-004.S2"):
            self.fresh()
            self.ready(gaps="- None\n")
            code, out = self.check()
            self.assertEqual(code, 0, out)
            self.assertNotIn(GAPS_ERROR, out)

        with self.subTest("REQ-BSL-004.B2"):
            self.fresh()
            self.ready(findings="# Findings\nx\n")
            code, out = self.check()
            self.assertEqual(code, 0, out)
            self.assertNotIn(FINDINGS_ERROR, out)

        with self.subTest("REQ-BSL-004.B1"):
            self.fresh()
            self.prod()
            self.repo.ok("new", "feat", "--title", "Feat", "--size", "standard", "--capability", "feat=FEA")
            folder = self.repo.change_dir("0001-feat")
            self.assertFalse((folder / "findings.md").exists())
            self.assertNotIn("baseline_from", (folder / "proposal.md").read_text())
            self.repo.set_section("0001-feat", "Known gaps", "")
            _, out = self.check()
            self.assertNotIn(FINDINGS_ERROR, out)
            self.assertNotIn(FINDINGS_READ_ERROR, out)
            self.assertNotIn(GAPS_ERROR, out)

    def test_REQ_BSL_004_N1_N2_a_missing_or_template_only_findings_report_refused(self):
        with self.subTest("REQ-BSL-004.N1"):
            folder = self.ready()
            (folder / "findings.md").unlink()
            self.refused(FINDINGS_ERROR)
            self.assertFalse((folder / "findings.md").exists())

        with self.subTest("REQ-BSL-004.N2"):
            self.fresh()
            folder = self.ready(findings=None)
            template = (sdd.TEMPLATES / "change" / "findings.md").read_text()
            self.assertEqual((folder / "findings.md").read_text(), template)
            self.refused(FINDINGS_ERROR)

    def test_REQ_BSL_004_N3_known_gaps_holding_only_the_template_comment_refused(self):
        template = (sdd.TEMPLATES / "change" / "spec.md").read_text()
        comment = re.search(r"^## Known gaps\n(<!--.*?-->\n)", template, re.S | re.M).group(1)
        self.ready(gaps=comment)
        self.assertIn(comment, self.repo.spec("0000-app-baseline").read_text())
        self.refused(GAPS_ERROR)

    def test_REQ_BSL_004_N5_N6_an_unreadable_findings_report_gives_the_cannot_read_error(self):
        with self.subTest("REQ-BSL-004.N5"):
            folder = self.ready()
            (folder / "findings.md").unlink()
            (folder / "findings.md").mkdir()
            out = self.refused(FINDINGS_READ_ERROR)
            self.assertNotIn("Traceback", out)
            self.assertTrue((folder / "findings.md").is_dir())

        with self.subTest("REQ-BSL-004.N6"):
            self.fresh()
            folder = self.ready()
            (folder / "findings.md").write_bytes(b"# Findings\n\n- F1 caf\xe9 \xff\n")
            out = self.refused(FINDINGS_READ_ERROR)
            self.assertNotIn("Traceback", out)

    def test_REQ_BSL_004_N4_the_spec_approval_refused_while_a_baseline_check_fails(self):
        folder = self.ready()
        (folder / "findings.md").unlink()
        self.repo.ok("advance", "clarifying")
        specs = self.repo.root / "specs"
        before = {name: snapshot(specs / name) for name in ("capabilities", "archive")}
        main = (folder / "proposal.md").read_bytes()
        code, out = self.repo.run("approve", "spec", "--evidence", "ok (operator)", "--tests", "proceed")
        self.assertEqual(code, 1, out)
        self.assertIn(f"  - {FINDINGS_ERROR}\n", out)
        self.assertIn("error: spec approval refused: fix the check errors first", out)
        self.assertEqual(self.fm("0000-app-baseline").get("status"), "clarifying")
        self.assertNotIn("spec", [gate.strip() for gate in sdd.approvals((folder / "proposal.md").read_text())])
        self.assertEqual((folder / "proposal.md").read_bytes(), main)
        self.assertEqual({name: snapshot(specs / name) for name in before}, before)
        self.assertTrue(folder.is_dir())


LINK_S1 = ("REQ-SES-001.S1", "tests/test_ses.py::test_resume_lands_on_step3")


class BaselineLinkTests(BaselineBase):
    """REQ-BSL-010: a link record ties a recorded scenario to its existing test."""

    def linked(self, *rows, header="| Scenario | Test |"):
        """The S1 baseline: a ready draft, tests/test_ses.py with test_resume_lands_on_step3, and the rows."""
        folder = self.ready()
        test = self.write_test("tests/test_ses.py", "test_resume_lands_on_step3")
        self.links(*rows, header=header)
        return folder, test

    def test_REQ_BSL_010_S1_B1_B2_B3_a_valid_link_is_accepted_and_counted(self):
        with self.subTest("REQ-BSL-010.S1"):
            _, test = self.linked(LINK_S1)
            before = test.read_bytes()
            code, out = self.check()
            self.assertEqual(code, 0, out)
            self.assertNotIn("test-links", out)
            self.assertIn("(1 by link)", self.count_line())
            self.assertEqual(test.read_bytes(), before)

        with self.subTest("REQ-BSL-010.B1"):
            self.fresh()
            self.ready()
            step = self.repo.root / "src/ui/Step1.test.tsx"
            step.parent.mkdir(parents=True)
            step.write_text('it("hides saved sessions while loading", () => {\n  expect(list()).toEqual([]);\n});\n')
            self.links(("REQ-SES-001.S1", "src/ui/Step1.test.tsx::hides saved sessions while loading"))
            code, out = self.check()
            self.assertEqual(code, 0, out)
            self.assertNotIn("test-links", out)
            self.assertEqual(self.count_line(), "  tests: 1 of 3 scenarios have a test (1 by link)")

        with self.subTest("REQ-BSL-010.B2"):
            self.fresh()
            self.linked()
            code, out = self.check()
            self.assertEqual(code, 0, out)
            self.assertNotIn("test-links", out)
            self.assertIn("(0 by link)", self.count_line())

        with self.subTest("REQ-BSL-010.B3"):
            self.fresh()
            folder = self.ready()
            self.assertFalse((folder / "test-links.md").exists())
            code, out = self.check()
            self.assertEqual(code, 0, out)
            self.assertNotIn("test-links", out)
            self.assertIn("(0 by link)", self.count_line())

    def test_REQ_BSL_010_N7_N11_a_wrong_header_or_a_links_file_that_is_a_folder_refused(self):
        with self.subTest("REQ-BSL-010.N7"):
            self.linked(LINK_S1, header="| Scenario | Test name |")
            self.refused("test-links.md: the table needs the header | Scenario | Test |")

        with self.subTest("REQ-BSL-010.N11"):
            self.fresh()
            folder = self.ready()
            self.write_test("tests/test_ses.py", "test_resume_lands_on_step3")
            (folder / "test-links.md").mkdir()
            out = self.refused("cannot read test-links.md")
            self.assertNotIn("Traceback", out)
            self.assertTrue((folder / "test-links.md").is_dir())

    def test_REQ_BSL_010_N6_N4_a_test_cell_without_a_name_or_a_path_that_is_not_a_test_file_refused(self):
        with self.subTest("REQ-BSL-010.N6"):
            self.linked(("REQ-SES-001.S1", "tests/test_ses.py"))
            self.refused("test-links.md row 1: the Test cell needs <path>::<name>")

        with self.subTest("REQ-BSL-010.N4"):
            self.fresh()
            self.linked(("REQ-SES-001.S1", "docs/notes.md::resume"))
            notes = self.repo.root / "docs/notes.md"
            notes.parent.mkdir()
            notes.write_text("How to resume a saved session.\n")
            self.refused("test-links.md row 1: docs/notes.md is not a test file of the project")

    def test_REQ_BSL_010_N1_N2_an_unknown_or_a_repeated_scenario_refused(self):
        with self.subTest("REQ-BSL-010.N1"):
            self.linked(("REQ-SES-009.S1", LINK_S1[1]))
            self.refused("test-links.md row 1: REQ-SES-009.S1 is not a scenario of this baseline")

        with self.subTest("REQ-BSL-010.N2"):
            self.fresh()
            self.linked(LINK_S1, LINK_S1)
            out = self.refused("test-links.md row 2: REQ-SES-001.S1 is linked twice")
            self.assertNotIn("test-links.md row 1:", out)

    def test_REQ_BSL_010_N5_a_test_name_the_file_does_not_contain_refused(self):
        self.linked(("REQ-SES-001.S1", "tests/test_ses.py::test_resume_twice"))
        self.refused("test-links.md row 1: test_resume_twice is not in tests/test_ses.py")



class BaselineCountTests(BaselineBase):
    """REQ-BSL-011: a baseline reports how many of its scenarios have a test."""

    def counted(self, *names, link="test_lists_both_sessions"):
        """The S1 baseline: tests/test_ses.py naming test_REQ_SES_001_S1 (and `names`), a link for
        REQ-SES-002.S1 to `link`."""
        self.ready()
        self.write_test("tests/test_ses.py", "test_REQ_SES_001_S1", "test_lists_both_sessions", *names)
        self.links(("REQ-SES-002.S1", f"tests/test_ses.py::{link}"))

    def test_REQ_BSL_011_S1_S2_B1_B2_the_tests_line_of_an_open_baseline(self):
        with self.subTest("REQ-BSL-011.S1"):
            self.counted()
            self.assertEqual(self.count_line(), "  tests: 2 of 3 scenarios have a test (1 by link)")

        with self.subTest("REQ-BSL-011.S2"):
            self.fresh()
            self.prod()
            self.repo.ok("new", "feat", "--title", "Feat", "--size", "standard", "--capability", "feat=FEA")
            self.write_test("tests/test_feat.py", "test_REQ_FEA_001_S1")
            before = snapshot(self.repo.root)
            out = self.repo.ok("status")
            self.assertIn("active change: 0001-feat", out)
            self.assertNotIn("tests:", out)
            self.assertEqual(snapshot(self.repo.root), before)

        with self.subTest("REQ-BSL-011.B1"):
            self.fresh()
            self.prod()
            code, out = self.baseline("app-baseline", "sessions=SES")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.count_line(), "  tests: 0 of 0 scenarios have a test (0 by link)")

        with self.subTest("REQ-BSL-011.B2"):
            # decision (execution-log): the Given also names test_REQ_SES_001_N1, so the Then's "3 of 3" holds
            self.fresh()
            self.counted("test_REQ_SES_002_S1", "test_REQ_SES_001_N1")
            self.assertEqual(self.count_line(), "  tests: 3 of 3 scenarios have a test (0 by link)")

    def test_REQ_BSL_011_N1_N2_an_invalid_link_or_a_readme_mention_is_not_a_test(self):
        with self.subTest("REQ-BSL-011.N1"):
            self.counted(link="test_lists_three_sessions")
            self.assertEqual(self.count_line(), "  tests: 1 of 3 scenarios have a test (0 by link)")

        with self.subTest("REQ-BSL-011.N2"):
            (self.repo.root / "README.md").write_text("Resuming an unknown session: REQ-SES-001.N1\n")
            self.assertEqual(self.count_line(), "  tests: 1 of 3 scenarios have a test (0 by link)")





CATCH_UP_REQS = """\
### REQ-SES-002 [MODIFIED] Saved sessions are listed newest first
When a user opens the session list, the app shall list every saved session, newest first.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | sessions saved on Monday and Tuesday | the user opens the list | Tuesday's is first |
| N1 | validation | no saved session | the user opens the list | the list says "no saved session" |

- N/A boundary: the list has no size limit to probe
- N/A access: every user sees every saved session (F1)
- N/A state: listing keeps no state between runs
- N/A dependency: sessions are read from local files only

### REQ-SES-003 A saved session can be deleted
When a user deletes a saved session, the app shall remove it from the list.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | two saved sessions | the user deletes one | one is listed |

- N/A validation: deleting takes no input
- N/A boundary: one session is deleted at a time
- N/A access: every user may delete every saved session (F1)
- N/A state: deleting keeps no state between runs
- N/A dependency: sessions are read from local files only

### REQ-SES-001 [REMOVED] A saved session resumes where it stopped
Reason: the app no longer resumes sessions.
"""
CATCH_UP_ROUND = SES_ROUND.replace("| REQ-SES-002 | ok | |\n", "| REQ-SES-002 | ok | |\n| REQ-SES-003 | ok | |\n")
EXPORT_REQS = SES_REQS.split("### REQ-SES-002")[0].replace(
    '| N1 | validation | a session id that does not exist | the user resumes it | error "no such session" · nothing opens |\n',
    "").replace("- N/A boundary: a session has no size limit to probe\n",
                "- N/A validation: a resume takes a listed session only\n- N/A boundary: a session has no size limit to probe\n"
                ) + """\
### REQ-EXP-001 A saved session can be exported
When a user exports a saved session, the app shall write it to a file.

| ID | Category | Given | When | Then |
| --- | --- | --- | --- | --- |
| S1 | happy | a saved session | the user exports it | a file holds it |
| N1 | validation | a session id that does not exist | the user exports it | error "no such session" · no file |

- N/A boundary: a session has no size limit to probe
- N/A access: every user may export every saved session (F1)
- N/A state: exporting keeps no state between runs
- N/A dependency: sessions are written to local files only
"""
EXPORT_ROUND = SES_ROUND.replace("REQ-SES-002", "REQ-EXP-001")


class BaselineApprovalTests(BaselineBase):
    """REQ-BSL-005: the spec approval of a baseline records the test decision and writes the living spec."""

    def living(self, name="sessions"):
        path = self.repo.root / "specs/capabilities" / name / "spec.md"
        self.assertTrue(path.is_file(), f"no living spec {name}")
        return path.read_text()

    def archived(self, cid=CID):
        return self.repo.root / "specs/archive" / cid

    def spec_row(self, cid=CID):
        main = (self.archived(cid) / "proposal.md").read_text()
        rows = [sdd.table_cells(line) for line in sdd.sections(main)["Approvals"].splitlines()
                if line.startswith("| spec ")]
        self.assertEqual(len(rows), 1, main)
        return rows[0]

    def assert_archived(self, out, decision):
        """The S1 living spec, archive folder, lexicon and output of an approval with `decision`."""
        living = self.living()
        self.assertIn("### REQ-SES-001 ", living)
        self.assertIn("### REQ-SES-002 ", living)
        self.assertIn("- F1 every user sees every saved session (REQ-SES-002) (0000-app-baseline)\n", living)
        self.assertNotIn("scenarios have no test naming them", living)
        self.assertIn("- 0000-app-baseline — App baseline (2026-12-14, baseline: recorded as observed): "
                      "added REQ-SES-001, added REQ-SES-002\n", living)
        self.assertIn("| SA Owner |", (self.repo.root / "specs/lexicon.md").read_text())
        self.assertEqual(sorted(p.name for p in self.archived().iterdir()), sorted(BASELINE_FILES + ["test-links.md"]))
        main = self.archived() / "proposal.md"
        fm = sdd.read_front_matter(main.read_text())
        self.assertEqual(fm.get("status"), "archived")
        self.assertEqual(fm.get("spec_hash"), sdd.spec_hash(sdd.change_text(main), main.read_text()))
        self.assertEqual(self.spec_row()[1:], ["2026-12-14", f"{APPROVE_WORDS} · tests: {decision}"])
        self.assertFalse((self.repo.root / "specs/changes" / CID).exists())
        self.assertEqual(self.active(), "")
        lines = out.splitlines()
        self.assertIn("archived 0000-app-baseline → specs/archive/0000-app-baseline", lines)
        self.assertEqual(lines[-2:], ["tests: 3 of 3 scenarios have a test (1 by link)",
                                      f"0000-app-baseline: spec approved → archived (baseline; tests: {decision})"])

    def test_REQ_BSL_005_S1_S2_the_approval_archives_the_baseline_with_the_test_decision(self):
        with self.subTest("REQ-BSL-005.S1"):
            self.approvable()
            code, out = self.approve("proceed")
            self.assertEqual(code, 0, out)
            self.assert_archived(out, "proceed")
            self.assertFalse((self.repo.root / "specs/holds.md").exists())

        with self.subTest("REQ-BSL-005.S2"):
            self.fresh()
            self.approvable()
            code, out = self.approve("hold")
            self.assertEqual(code, 0, out)
            self.assert_archived(out, "hold")
            self.assertEqual((self.repo.root / "specs/holds.md").read_text(), (
                "# Holds\n\n| Baseline | Status | Since | Evidence | Lifted | Lift evidence |\n"
                "| --- | --- | --- | --- | --- | --- |\n"
                f"| 0000-app-baseline | open | 2026-12-14 | {APPROVE_WORDS} |  |  |\n"))

    def known_gaps(self, name="sessions"):
        return sdd.sections(self.living(name)).get("Known gaps", "")

    def test_REQ_BSL_005_S3_S4_B1_B2_B4_restated_and_removed_requirements_and_the_coverage_gap(self):
        with self.subTest("REQ-BSL-005.S3"):
            self.approvable()
            self.assertEqual(self.approve("proceed")[0], 0)
            self.ready(cid="0001-catch-up", reqs=CATCH_UP_REQS, gaps="- None\n", round_=CATCH_UP_ROUND, init=False)
            self.write_test("tests/test_ses.py", "test_REQ_SES_002_S1", "test_REQ_SES_002_N1", "test_REQ_SES_003_S1")
            self.repo.ok("advance", "clarifying")
            self.assertEqual(self.fm("0001-catch-up").get("baseline_from"), "0000-app-baseline")
            code, out = self.approve("proceed", "ok (operator)")
            self.assertEqual(code, 0, out)
            living = self.living()
            self.assertIn("### REQ-SES-002 Saved sessions are listed newest first\n", living)
            self.assertIn("### REQ-SES-003 ", living)
            self.assertNotIn("### REQ-SES-001 ", living)
            self.assertIn("- 0001-catch-up — App baseline (2026-12-14, baseline: recorded as observed): "
                          "modified REQ-SES-002, added REQ-SES-003, removed REQ-SES-001\n", living)

        with self.subTest("REQ-BSL-005.S4"):
            self.fresh()
            self.approvable(names=("test_REQ_SES_001_S1",), link=False)
            code, out = self.approve("proceed", "ok (operator)")
            self.assertEqual(code, 0, out)
            self.assertIn("tests: 1 of 3 scenarios have a test (0 by link)\n", out)
            self.assertIn("- 2 of 3 scenarios have no test naming them; the operator chose to proceed "
                          "(0000-app-baseline)\n", self.known_gaps())

        with self.subTest("REQ-BSL-005.B1"):
            self.fresh()
            self.approvable(gaps="- None\n")
            code, out = self.approve("proceed", "ok (operator)")
            self.assertEqual(code, 0, out)
            self.assertNotIn("(0000-app-baseline)", self.known_gaps())

        with self.subTest("REQ-BSL-005.B2"):
            self.fresh()
            self.approvable(names=("test_REQ_SES_001_S1", "test_REQ_EXP_001_S1"), link=False,
                            caps=("sessions=SES", "export=EXP"), reqs=EXPORT_REQS,
                            gaps="- F1 every user sees every saved session (REQ-SES-001)\n", round_=EXPORT_ROUND)
            code, out = self.approve("proceed", "ok (operator)")
            self.assertEqual(code, 0, out)
            for name, rid in (("sessions", "REQ-SES-001"), ("export", "REQ-EXP-001")):
                living = self.living(name)
                self.assertIn(f"### {rid} ", living)
                self.assertEqual(len(re.findall(r"^- 0000-app-baseline — ", living, re.M)), 1, living)
            gap = "- 1 of 2 scenarios have no test naming them; the operator chose to proceed (0000-app-baseline)"
            self.assertIn(gap + "\n", self.known_gaps("export"))
            self.assertNotIn("scenarios have no test naming them", self.living("sessions"))

        with self.subTest("REQ-BSL-005.B4"):
            self.fresh()
            self.approvable(names=("test_REQ_SES_001_S1",), link=False)
            code, out = self.approve("hold", "ok (operator)")
            self.assertEqual(code, 0, out)
            self.assertIn("- 2 of 3 scenarios have no test naming them; the operator chose to hold "
                          "(0000-app-baseline)\n", self.known_gaps())
            self.assertIn("| 0000-app-baseline | open | 2026-12-14 | ok (operator) |  |  |\n",
                          (self.repo.root / "specs/holds.md").read_text())

    def test_REQ_BSL_005_B3_proceed_leaves_the_hold_record_unread(self):
        self.approvable(names=("test_REQ_SES_001_S1",), link=False)
        holds = self.repo.root / "specs/holds.md"
        holds.write_text("# Holds\n\n| Baseline | Status | Since | Evidence | Lifted | Lift evidence |\n"
                         "| --- | --- | --- | --- | --- | --- |\n| 0000-old | maybe | 2026-12-01 | ok |  |  |\n")
        before = holds.read_bytes()
        code, out = self.approve("proceed", "ok (operator)")
        self.assertEqual(code, 0, out)
        self.assertNotIn("holds.md", out)
        self.assertEqual(holds.read_bytes(), before)
        self.assertTrue(self.archived().is_dir())

    def refused_approval(self, decision, error, extra=()):
        """approve spec with `decision` exits 1 with `error`, the baseline stays clarifying with no spec row,
        and no file changes."""
        folder = self.repo.root / "specs/changes" / CID
        before = snapshot(self.repo.root)
        code, out = self.approve(decision, "ok (operator)", *extra)
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {error}\n", out)
        self.assertEqual(self.fm(CID).get("status"), "clarifying")
        self.assertNotIn("spec", [gate.strip() for gate in sdd.approvals((folder / "proposal.md").read_text())])
        self.assertEqual(snapshot(self.repo.root), before)
        self.assertTrue(folder.is_dir())
        return out

    def test_REQ_BSL_005_N1_N2_N4_a_missing_or_wrong_test_decision_refused_before_the_open_question(self):
        question = "\n- Q1 Should a resumed session keep its scroll position? A) yes B) no — recommended: A\n"
        with self.subTest("REQ-BSL-005.N1"):
            self.approvable(round_=SES_ROUND + question)
            out = self.refused_approval(None, "a baseline's spec approval needs the operator's test decision: "
                                              "--tests hold or --tests proceed")
            self.assertNotIn("open question", out)

        with self.subTest("REQ-BSL-005.N2"):
            self.fresh()
            self.approvable()
            self.refused_approval("later", "--tests takes hold or proceed, not 'later'")

        with self.subTest("REQ-BSL-005.N4"):
            self.fresh()
            self.approvable(round_=SES_ROUND + question)
            self.refused_approval("proceed", "spec approval refused: 1 open question(s) must be answered first")

    def test_REQ_BSL_005_N3_tests_on_a_change_that_is_not_a_baseline_refused(self):
        self.prod()
        self.repo.ok("new", "x", "--title", "Analyze", "--size", "standard", "--capability", "analyze=ANL")
        folder = self.repo.root / "specs/changes/0001-x"
        set_file_section(folder / "spec.md", "Requirements", ANL_REQS)
        set_file_section(folder / "spec.md", "Known gaps", "- None\n")
        set_file_section(folder / "clarifications.md", "Clarifications", ANL_ROUND)
        before = snapshot(self.repo.root)
        code, out = self.approve("hold", "ok (operator)")
        self.assertEqual(code, 1, out)
        self.assertIn("error: --tests applies only to the spec approval of a baseline\n", out)
        self.assertEqual(self.fm("0001-x").get("status"), "draft")
        self.assertEqual(sdd.approvals((folder / "proposal.md").read_text()), [])
        self.assertFalse((self.repo.root / "specs/holds.md").exists())
        self.assertEqual(snapshot(self.repo.root), before)
        self.repo.ok("approve", "spec", "--evidence", "ok (operator)")  # it was ready: only --tests refused it

    def test_REQ_BSL_005_N5_N7_N8_an_archive_folder_an_invalid_record_or_lexicon_refuses_with_nothing_written(self):
        with self.subTest("REQ-BSL-005.N5"):
            self.approvable()
            self.archived().mkdir(parents=True)
            self.refused_approval("hold", "specs/archive/0000-app-baseline already exists; nothing was changed")
            self.assertEqual(list(self.archived().iterdir()), [])
            self.assertFalse((self.repo.root / "specs/capabilities/sessions").exists())

        with self.subTest("REQ-BSL-005.N7"):
            self.fresh()
            self.approvable()
            (self.repo.root / "specs/holds.md").write_text(
                "# Holds\n\n| Baseline | Status | Since | Evidence | Lifted | Lift evidence |\n"
                "| --- | --- | --- | --- | --- | --- |\n| 0000-old | maybe | 2026-12-01 | ok |  |  |\n")
            self.refused_approval("hold", "specs/holds.md: row 1 has an unknown status 'maybe' (open, lifted)")
            self.assertFalse(self.archived().exists())

        with self.subTest("REQ-BSL-005.N8"):
            self.fresh()
            self.approvable()
            (self.repo.root / "specs/lexicon.md").write_text("# Lexicon\n\nNo table yet.\n")
            out = self.refused_approval("proceed", "spec approval refused: fix the check errors first")
            self.assertIn("  - specs/lexicon.md is not a valid lexicon: no Terms table\n", out)
            self.assertFalse(self.archived().exists())

    @unittest.skipIf(hasattr(os, "geteuid") and os.geteuid() == 0, "root writes to a read-only file")
    def test_REQ_BSL_005_N10_an_unwritable_capability_spec_refuses_before_any_write(self):
        folder = self.approvable()
        living = self.repo.root / "specs/capabilities/sessions/spec.md"
        living.parent.mkdir(parents=True)
        living.write_text(sdd.render("capability-spec.md", name="sessions", prefix="SES"))
        os.chmod(living, 0o444)
        self.addCleanup(os.chmod, living, 0o644)
        before = snapshot(self.repo.root)
        main = (folder / "proposal.md").read_bytes()
        try:
            code, out = self.approve("proceed", "ok (operator)")
        except Exception as exc:  # a traceback is the wrong behavior, reported as a failure
            self.fail(f"approve raised {exc!r}")
        self.assertEqual(code, 1, out)
        self.assertIn("error: cannot write specs/capabilities/sessions/spec.md\n", out)
        self.assertEqual((folder / "proposal.md").read_bytes(), main)
        self.assertEqual(self.fm(CID).get("status"), "clarifying")
        self.assertTrue(folder.is_dir())
        self.assertFalse(self.archived().exists())
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_BSL_010_S2_N9_a_link_is_archived_and_a_failing_link_check_refuses_the_approval(self):
        with self.subTest("REQ-BSL-010.S2"):
            self.ready()
            test = self.write_test("tests/test_ses.py", "test_resume_lands_on_step3")
            self.links(LINK_S1)
            self.repo.ok("advance", "clarifying")
            before = test.read_bytes()
            code, out = self.approve("proceed", "ok (operator)")
            self.assertEqual(code, 0, out)
            self.assertIn("| REQ-SES-001.S1 | tests/test_ses.py::test_resume_lands_on_step3 |\n",
                          (self.archived() / "test-links.md").read_text())
            self.assertEqual(test.read_bytes(), before)

        with self.subTest("REQ-BSL-010.N9"):
            self.fresh()
            folder = self.ready()
            self.write_test("tests/test_ses.py", "test_resume_lands_on_step3")
            self.links(("REQ-SES-009.S1", LINK_S1[1]))
            self.repo.ok("advance", "clarifying")
            out = self.refused_approval("proceed", "spec approval refused: fix the check errors first")
            self.assertIn("  - test-links.md row 1: REQ-SES-009.S1 is not a scenario of this baseline\n", out)
            self.assertFalse((self.repo.root / "specs/capabilities/sessions").exists())
            self.assertFalse(self.archived().exists())
            self.assertTrue((folder / "test-links.md").is_file())

    def test_REQ_APR_005_N8_a_baselines_spec_approval_cannot_be_marked_ultra(self):
        folder = self.approvable()
        self.assertIn("intent", [gate.strip() for gate in sdd.approvals((folder / "proposal.md").read_text())])
        before = snapshot(self.repo.root)
        code, out = self.approve("proceed", "/sdd ultra", "--ultra")
        self.assertEqual(code, 1, out)
        self.assertIn("error: the spec approval of a baseline is the operator's own: it cannot be marked ultra\n", out)
        self.assertEqual(self.fm(CID).get("status"), "clarifying")
        gates = [gate.strip() for gate in sdd.approvals((folder / "proposal.md").read_text())]
        self.assertFalse([gate for gate in gates if gate.startswith("spec")], gates)
        self.assertEqual(snapshot(self.repo.root), before)
        for rel in ("specs/capabilities/sessions", "specs/archive/0000-app-baseline", "specs/holds.md"):
            self.assertFalse((self.repo.root / rel).exists(), rel)

# ---------------------------------------------------------------- holds (0025)

HOLD_HEAD = ("# Holds\n\n| Baseline | Status | Since | Evidence | Lifted | Lift evidence |\n"
             "| --- | --- | --- | --- | --- | --- |\n")
LIFT_WORDS = "Lift the hold (operator, chat 2026-12-20)"


def ses_reqs(scenarios, prefix="SES", tags=None):
    """Requirements REQ-<prefix>-<n> with the scenario IDs given per number, e.g. {1: ["S1", "N1"]};
    `tags` maps a number to its tag ("MODIFIED", "REMOVED")."""
    out = []
    for number, ids in scenarios.items():
        tag = (tags or {}).get(number)
        rows = "".join(f"| {i} | {'happy' if i.startswith('S') else 'validation'} | a given | a when | a then |\n"
                       for i in ids)
        out.append(f"### REQ-{prefix}-{number:03d}{' [' + tag + ']' if tag else ''} Session rule {number}\n"
                   "When asked, the app shall answer.\n\n"
                   f"| ID | Category | Given | When | Then |\n| --- | --- | --- | --- | --- |\n{rows}\n")
    return "".join(out)


class HoldBase(BaselineBase, DesignedBase):
    """The hold record (REQ-BSL-013, REQ-BSL-006 to REQ-BSL-009): the record, the archived baseline and the
    living spec written as the approval writes them, and the designed feature change 0003-x."""

    def init(self, level="internal", declined=True):
        """Once per project: a test that approved a baseline first goes on to designed() in the same project."""
        if not (self.repo.root / "specs/constitution.md").exists():
            super().init(level, declined)

    @property
    def holds(self):
        return self.repo.root / "specs/holds.md"

    def row(self, baseline=CID, status="open", since="2026-12-14", evidence="ok (operator)", lifted="", lift=""):
        return f"| {baseline} | {status} | {since} | {evidence} | {lifted} | {lift} |\n"

    def record(self, *rows):
        """specs/holds.md with the header and the rows given (each from row())."""
        self.holds.write_text(HOLD_HEAD + "".join(rows))
        return self.holds

    def archived_baseline(self, cid=CID, scenarios=None, links=(), tags=None):
        """specs/archive/<cid>/spec.md holding the baseline's requirements (default REQ-SES-001 S1, N1), and its
        test-links.md when links are given."""
        folder = self.repo.root / "specs/archive" / cid
        folder.mkdir(parents=True, exist_ok=True)
        reqs = ses_reqs(scenarios or {1: ["S1", "N1"]}, tags=tags)
        (folder / "spec.md").write_text("## Requirements\n" + reqs + "\n## Known gaps\n- None\n")
        if links:
            (folder / "test-links.md").write_text(
                "| Scenario | Test |\n| --- | --- |\n" + "".join(f"| {ref} | {test} |\n" for ref, test in links))
        return folder

    def living_ses(self, scenarios=None):
        """The living sessions spec (SES) holding the requirements given (default REQ-SES-001 S1, N1)."""
        path = self.repo.root / "specs/capabilities/sessions/spec.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(sdd.render("capability-spec.md", name="sessions", prefix="SES"))
        set_file_section(path, "Requirements", ses_reqs(scenarios or {1: ["S1", "N1"]}))
        return path

    def lift(self, cid=CID, evidence="ok (operator)", day="2026-12-20"):
        with mock.patch.object(sdd, "today", return_value=day):
            return self.repo.run("hold", "lift", cid, "--evidence", evidence)

    def plan(self, *extra):
        return self.repo.run("approve", "plan", "--evidence", "ok (operator)", *extra)

    def status_json(self):
        before = snapshot(self.repo.root)
        data = json.loads(self.repo.ok("status", "--json"))
        self.assertEqual(snapshot(self.repo.root), before)
        return data

    def open_hold(self):
        """An open hold for 0000-app-baseline whose scenarios REQ-SES-001.S1, N1 have no test."""
        self.archived_baseline()
        self.living_ses()
        self.record(self.row())

    def mini_draft(self, kind="feature"):
        """A mini draft 0001-x of type `kind`, made by `new` and `fill`, ready for its plan approval;
        returns its folder."""
        self.init()
        if kind == "defect":
            self.repo.write("specs/capabilities/duration/spec.md",
                            "---\ncapability: duration\nprefix: DUR\n---\n\n## Requirements\n\n" + VALID_REQS)
        self.repo.ok("new", "x", "--title", "X", "--type", kind, "--capability", "duration=DUR")
        cid = "0001-x"
        if kind == "defect":
            self.repo.set_section(cid, "Defect", DEFECT)
            self.repo.fill(cid, reqs=MODIFIED_WITH_REGRESSION, design_and_tasks=REGRESSION_TASKS, verdict=None)
        else:
            self.repo.fill(cid, verdict=None)
        self.repo.set_section(cid, "Clarifications", ROUND_DONE)
        return self.repo.change_dir(cid)

    def gates(self, folder=None):
        """(status, recorded gates) of 0003-x, or of the change in `folder`."""
        text = sdd.change_text((folder or self.dir) / "proposal.md")
        return sdd.read_front_matter(text).get("status"), [g.strip() for g in sdd.approvals(text)]

    def refused_plan(self, error, *extra, folder=None, status="designed", gates=("spec",)):
        """approve plan exits 1 with `error`, records no approval, leaves the status and every file unchanged."""
        before = snapshot(self.repo.root)
        try:
            code, out = self.plan(*extra)
        except Exception as exc:  # a traceback is the wrong behavior, reported as a failure
            self.fail(f"approve raised {exc!r}")
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {error}\n", out)
        self.assertEqual(self.gates(folder), (status, list(gates)))
        self.assertEqual(snapshot(self.repo.root), before)
        return out

    def passed_plan(self, folder=None):
        code, out = self.plan()
        self.assertEqual(code, 0, out)
        self.assertEqual(self.gates(folder)[0], "planned")

    def status_lines(self):
        before = snapshot(self.repo.root)
        out = self.repo.ok("status")
        self.assertEqual(snapshot(self.repo.root), before)
        return out.splitlines()


class HoldRecordTests(HoldBase):
    """REQ-BSL-013: the hold record is a table only sdd.py writes."""

    def test_REQ_BSL_013_S1_S2_B1_the_hold_table_written_only_by_sdd(self):
        with self.subTest("REQ-BSL-013.S1"):
            self.approvable()
            code, out = self.approve("hold")
            self.assertEqual(code, 0, out)
            self.assertEqual(self.holds.read_text(),
                             HOLD_HEAD + f"| 0000-app-baseline | open | 2026-12-14 | {APPROVE_WORDS} |  |  |\n")

        with self.subTest("REQ-BSL-013.S2"):
            code, out = self.lift(evidence=LIFT_WORDS)
            self.assertEqual(code, 0, out)
            self.assertEqual(self.holds.read_text(), HOLD_HEAD + (
                f"| 0000-app-baseline | lifted | 2026-12-14 | {APPROVE_WORDS} | 2026-12-20 | {LIFT_WORDS} |\n"))

        with self.subTest("REQ-BSL-013.B1"):
            self.fresh()
            self.approvable()
            code, out = self.approve("hold", "ok | as discussed (operator)")
            self.assertEqual(code, 0, out)
            before = snapshot(self.repo.root)
            data = self.status_json()
            self.assertIn("holds", data)
            self.assertEqual([entry["baseline"] for entry in data["holds"]], [CID])
            self.assertFalse([note for note in data["notes"] if note.startswith("holds:")], data["notes"])
            line = next(line for line in self.holds.read_text().splitlines() if line.startswith(f"| {CID} "))
            self.assertEqual(sdd.table_cells(line),
                             [CID, "open", "2026-12-14", "ok | as discussed (operator)", "", ""])
            record = sdd.read_holds(sdd.Project(self.repo.root))
            self.assertIsNone(record.problem)
            self.assertEqual([r["evidence"] for r in record.rows], ["ok | as discussed (operator)"])
            self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_BSL_013_N1_N2_N3_N5_an_invalid_or_unreadable_record_is_reported_by_status(self):
        header = "| Baseline | Status | Since | Evidence | Lifted | Lift evidence |"
        cases = (
            ("REQ-BSL-013.N1", "# Holds\n\n" + self.row(),
             f"holds: specs/holds.md: the table needs the header {header}"),
            ("REQ-BSL-013.N2", HOLD_HEAD + "| 0000-app-baseline | open | 2026-12-14 | ok |  |\n",
             "holds: specs/holds.md: row 1 has 5 cells, not 6"),
            ("REQ-BSL-013.N3", HOLD_HEAD + self.row(status="maybe"),
             "holds: specs/holds.md: row 1 has an unknown status 'maybe' (open, lifted)"),
            ("REQ-BSL-013.N5", None, "holds: cannot read specs/holds.md"),
        )
        for i, (sid, text, line) in enumerate(cases):
            with self.subTest(sid):
                if i:
                    self.fresh()
                self.prod()
                if text is None:
                    self.holds.mkdir()
                else:
                    self.holds.write_text(text)
                try:
                    lines = self.status_lines()
                except Exception as exc:  # a traceback is the wrong behavior, reported as a failure
                    self.fail(f"status raised {exc!r}")
                self.assertIn(line, lines)

    def test_REQ_BSL_013_B2_no_record_lists_no_hold_and_creates_no_file(self):
        self.prod()
        data = self.status_json()
        self.assertEqual(data["holds"], [])
        self.assertFalse(self.holds.exists())
        self.assertFalse([note for note in data["notes"] if note.startswith("holds:")])


HOLD_REFUSED = ("plan approval refused: new work is on hold until the tests catch up with baseline {} "
                "(sdd.py hold lift {} lifts it)")


class HoldGateTests(HoldBase):
    """REQ-BSL-006: while a hold is open, the plan gate refuses feature changes."""

    def test_REQ_BSL_006_S1_S2_N1_B3_the_plan_gate_refuses_a_feature_change_while_a_hold_is_open(self):
        with self.subTest("REQ-BSL-006.S1"):
            self.designed()
            self.passed_plan()
            self.assertFalse(self.holds.exists())

        with self.subTest("REQ-BSL-006.S2"):
            self.fresh()
            self.designed()
            self.record(self.row(status="lifted", lifted="2026-12-20", lift="ok (operator)"))
            self.passed_plan()

        with self.subTest("REQ-BSL-006.N1"):  # built through the real baseline approval
            self.fresh()
            self.approvable(names=("test_REQ_SES_001_S1",), link=False)
            self.assertEqual(self.approve("hold")[0], 0)
            self.designed()
            self.refused_plan(HOLD_REFUSED.format(CID, CID))

        with self.subTest("REQ-BSL-006.B3"):
            self.fresh()
            self.designed()
            self.archived_baseline()
            self.archived_baseline("0048-catch-up")
            self.living_ses()
            self.record(self.row(), self.row("0048-catch-up"))
            out = self.refused_plan(HOLD_REFUSED.format(f"{CID}, 0048-catch-up", CID))
            self.assertIn("baseline 0000-app-baseline, 0048-catch-up", out)

    def test_REQ_BSL_006_N2_N3_a_mini_feature_change_and_an_ultra_plan_approval_are_refused(self):
        with self.subTest("REQ-BSL-006.N2"):
            self.init()
            self.open_hold()
            folder = self.mini_draft()
            self.refused_plan(HOLD_REFUSED.format(CID, CID), folder=folder, status="draft", gates=())
            self.assertNotIn("spec_hash", sdd.read_front_matter((folder / "proposal.md").read_text()))

        with self.subTest("REQ-BSL-006.N3"):
            self.fresh()
            self.designed()
            sdd.append_approval(self.dir / "proposal.md", "intent", "intent ok (operator)")
            self.open_hold()
            self.refused_plan(HOLD_REFUSED.format(CID, CID), "--ultra", gates=("spec", "intent"))

    def test_REQ_BSL_006_B2_B4_defect_and_hardening_plan_gates_ignore_the_record(self):
        with self.subTest("REQ-BSL-006.B2"):
            self.init()
            self.open_hold()
            folder = self.mini_draft("defect")
            self.passed_plan(folder)

        with self.subTest("REQ-BSL-006.B4"):
            self.fresh()
            self.init()
            self.record(self.row(status="maybe"))
            before = self.holds.read_bytes()
            folder = self.mini_draft("hardening")
            self.passed_plan(folder)
            self.assertEqual(self.holds.read_bytes(), before)

    def test_REQ_BSL_006_N4_N5_an_invalid_or_unreadable_record_refuses_a_feature_plan(self):
        with self.subTest("REQ-BSL-006.N4"):
            self.designed()
            self.record(self.row(status="maybe"))
            before = self.holds.read_bytes()
            self.refused_plan("specs/holds.md: row 1 has an unknown status 'maybe' (open, lifted)")
            self.assertEqual(self.holds.read_bytes(), before)

        with self.subTest("REQ-BSL-006.N5"):
            self.fresh()
            self.designed()
            self.holds.mkdir()
            self.refused_plan("cannot read specs/holds.md")


FIVE = {1: ["S1", "N1"], 2: ["S1", "N1", "B1"]}
WAITS = "hold: new work waits for the tests to catch up with baseline {} (since 2026-12-14; {} of {} scenarios have a test)"


class HoldStatusTests(HoldBase):
    """REQ-BSL-007: status reports each open hold and its progress."""

    def five(self, active=True):
        """An open hold for 0000-app-baseline with 5 scenarios, 2 of them with a test; 0003-x active when
        `active`."""
        if active:
            self.designed()
        else:
            self.init("production")
        self.archived_baseline(scenarios=FIVE)
        self.living_ses(FIVE)
        self.write_test("tests/test_ses.py", "test_REQ_SES_001_S1", "test_REQ_SES_002_S1")
        self.record(self.row())

    def test_REQ_BSL_007_S1_S2_S3_B1_status_hold_lines_and_json_entries(self):
        with self.subTest("REQ-BSL-007.S1"):
            self.five()
            lines = self.status_lines()
            self.assertIn("active change: 0003-x — Analyze", lines)
            self.assertIn(WAITS.format(CID, 2, 5), lines)

        with self.subTest("REQ-BSL-007.S2"):
            self.assertEqual(self.status_json()["holds"], [
                {"baseline": CID, "since": "2026-12-14", "closed": False, "tested": 2, "scenarios": 5}])

        with self.subTest("REQ-BSL-007.S3"):
            self.fresh()
            self.five(active=False)
            lines = self.status_lines()
            self.assertIn(WAITS.format(CID, 2, 5), lines)
            self.assertIn("active change: none", lines)

        with self.subTest("REQ-BSL-007.B1"):
            self.fresh()
            self.init("production")
            self.archived_baseline()
            self.archived_baseline("0048-catch-up")
            self.living_ses()
            self.record(self.row(status="lifted", lifted="2026-12-20", lift="ok (operator)"),
                        self.row("0048-catch-up"))
            self.assertEqual([entry["baseline"] for entry in self.status_json()["holds"]], ["0048-catch-up"])
            lines = self.status_lines()
            self.assertEqual([line for line in lines if line.startswith("hold:")],
                             [WAITS.format("0048-catch-up", 0, 2)])


class HoldLiftTests(HoldBase):
    """REQ-BSL-008: the operator lifts a hold."""

    def test_REQ_BSL_008_S1_B1_hold_lift_changes_only_the_first_open_row_of_that_baseline(self):
        with self.subTest("REQ-BSL-008.S1"):
            self.designed()
            self.archived_baseline()
            self.living_ses()
            self.record(self.row(evidence=APPROVE_WORDS))
            code, out = self.lift(evidence=LIFT_WORDS)
            self.assertEqual(code, 0, out)
            self.assertEqual(out, "hold on 0000-app-baseline lifted: new work may pass the plan gate\n")
            self.assertEqual(self.holds.read_text(), HOLD_HEAD + self.row(
                status="lifted", evidence=APPROVE_WORDS, lifted="2026-12-20", lift=LIFT_WORDS))
            self.passed_plan()

        with self.subTest("REQ-BSL-008.B1"):
            self.fresh()
            self.designed()
            self.archived_baseline()
            self.archived_baseline("0048-catch-up")
            self.living_ses()
            self.record(self.row(), self.row("0048-catch-up"))
            code, out = self.lift()
            self.assertEqual(code, 0, out)
            self.assertEqual(self.holds.read_text(), HOLD_HEAD + self.row(
                status="lifted", lifted="2026-12-20", lift="ok (operator)") + self.row("0048-catch-up"))
            self.refused_plan(HOLD_REFUSED.format("0048-catch-up", "0048-catch-up"))

    def refused_lift(self, cid, evidence, error):
        """hold lift exits 1 with `error` and changes no file (specs/holds.md byte for byte)."""
        before = snapshot(self.repo.root)
        record = self.holds.read_bytes() if self.holds.is_file() else None
        try:
            code, out = self.lift(cid, evidence)
        except Exception as exc:  # a traceback is the wrong behavior, reported as a failure
            self.fail(f"hold lift raised {exc!r}")
        self.assertEqual(code, 1, out)
        self.assertIn(f"error: {error}\n", out)
        self.assertEqual(self.holds.read_bytes() if self.holds.is_file() else None, record)
        self.assertEqual(snapshot(self.repo.root), before)

    def test_REQ_BSL_008_N1_N2_N3_N4_a_lift_with_empty_evidence_or_no_open_hold_refuses(self):
        with self.subTest("REQ-BSL-008.N1"):
            self.init()
            self.record(self.row(evidence=APPROVE_WORDS))
            self.refused_lift(CID, "", "hold lift needs --evidence: the operator's words and where they were given")

        with self.subTest("REQ-BSL-008.N2"):
            self.refused_lift("0099-none", "ok (operator)", "no open hold for 0099-none")

        with self.subTest("REQ-BSL-008.N3"):
            self.fresh()
            self.init()
            self.record(self.row(evidence=APPROVE_WORDS))
            self.assertEqual(self.lift(evidence=LIFT_WORDS)[0], 0)
            self.refused_lift(CID, "again (operator)", "no open hold for 0000-app-baseline")

        with self.subTest("REQ-BSL-008.N4"):
            self.fresh()
            self.init()
            self.refused_lift(CID, "ok (operator)", "no open hold for 0000-app-baseline")
            self.assertFalse(self.holds.exists())

    def test_REQ_BSL_008_N6_N5_a_lift_on_an_invalid_or_unwritable_record_refuses(self):
        with self.subTest("REQ-BSL-008.N6"):
            self.init()
            self.record(self.row(), self.row("0048-catch-up", status="maybe"))
            self.refused_lift(CID, "ok (operator)",
                              "specs/holds.md: row 2 has an unknown status 'maybe' (open, lifted)")

        with self.subTest("REQ-BSL-008.N5"):
            if hasattr(os, "geteuid") and os.geteuid() == 0:
                self.skipTest("root writes to a read-only file")
            self.fresh()
            self.init()
            self.record(self.row())
            os.chmod(self.holds, 0o444)
            self.addCleanup(os.chmod, self.holds, 0o644)
            self.refused_lift(CID, "ok (operator)", "cannot write specs/holds.md")


CLOSED = "hold: closed for baseline {0}: every scenario has a test (sdd.py hold lift {0} records it)"


class HoldClosureTests(HoldBase):
    """REQ-BSL-009: a hold closes once the tests catch up with the baseline."""

    def closable(self, archived=None, living=None, names=("test_REQ_SES_001_S1", "test_REQ_SES_001_N1"), links=()):
        """The designed 0003-x and an open hold for 0000-app-baseline: the archived spec added `archived`, the
        living spec holds `living` (both default REQ-SES-001 S1, N1), tests/test_ses.py defines `names`."""
        self.designed()
        self.archived_baseline(scenarios=archived, links=links)
        self.living_ses(living)
        self.write_test("tests/test_ses.py", *names)
        self.record(self.row())

    def test_REQ_BSL_009_S1_S2_B1_B3_a_hold_closes_when_every_current_scenario_has_a_test(self):
        with self.subTest("REQ-BSL-009.S1"):  # built through the real baseline approval
            self.approvable(names=("test_REQ_SES_001_S1", "test_REQ_SES_001_N1"), link=False,
                            reqs=SES_REQS.split("### REQ-SES-002")[0],
                            gaps="- F1 every user sees every saved session (REQ-SES-001)\n",
                            round_=SES_ROUND.replace("| REQ-SES-002 | ok | |\n", ""))
            self.assertEqual(self.approve("hold")[0], 0)
            self.designed()
            before = self.holds.read_bytes()
            self.passed_plan()
            self.assertEqual(self.holds.read_bytes(), before)

        with self.subTest("REQ-BSL-009.S2"):
            lines = self.status_lines()
            self.assertIn(CLOSED.format(CID), lines)
            self.assertFalse([line for line in lines if line.startswith("hold: new work waits")], lines)

        with self.subTest("REQ-BSL-009.B1"):
            self.fresh()
            self.closable(archived={1: ["S1", "N1"], 2: ["S1"]})
            self.passed_plan()

        with self.subTest("REQ-BSL-009.B3"):
            self.fresh()
            self.closable(living={1: ["S1", "N1", "N2"]})
            self.refused_plan(HOLD_REFUSED.format(CID, CID))

    def test_REQ_BSL_009_S3_N1_N3_archived_links_count_and_a_deleted_test_reopens_the_hold(self):
        with self.subTest("REQ-BSL-009.S3"):
            self.closable(names=("test_REQ_SES_001_S1", "test_resume_twice"),
                          links=[("REQ-SES-001.N1", "tests/test_ses.py::test_resume_twice")])
            self.passed_plan()

        with self.subTest("REQ-BSL-009.N1"):
            self.fresh()
            self.closable(names=("test_REQ_SES_001_S1",))
            self.refused_plan(HOLD_REFUSED.format(CID, CID))

        with self.subTest("REQ-BSL-009.N3"):
            self.fresh()
            self.closable()
            self.assertIn(CLOSED.format(CID), self.status_lines())  # closed while both tests exist
            (self.repo.root / "tests/test_ses.py").unlink()
            before = self.holds.read_bytes()
            self.refused_plan(HOLD_REFUSED.format(CID, CID))
            self.assertEqual(self.holds.read_bytes(), before)

    def test_REQ_BSL_007_B3_REQ_BSL_009_N2_an_all_tested_hold_shows_closed_and_a_missing_archive_keeps_it_open(self):
        with self.subTest("REQ-BSL-007.B3"):
            self.closable(archived=FIVE, living=FIVE, names=[f"test_REQ_SES_00{n}_{i}" for n, ids in FIVE.items()
                                                             for i in ids])
            self.assertEqual(self.status_json()["holds"], [
                {"baseline": CID, "since": "2026-12-14", "closed": True, "tested": 5, "scenarios": 5}])
            lines = self.status_lines()
            self.assertFalse([line for line in lines if line.startswith("hold: new work waits")], lines)

        with self.subTest("REQ-BSL-009.N2"):
            self.fresh()
            self.closable()
            shutil.rmtree(self.repo.root / "specs/archive" / CID)
            self.refused_plan(HOLD_REFUSED.format(CID, CID))


if __name__ == "__main__":
    unittest.main()


class ResilienceTests(Base):
    RULE = "checkout"
    TERMS = "Restore checkout by 09:00 Europe/Brussels after an overnight outage."
    SCOPE = "checkout outside the 09:00–17:00 service window"
    APPROVAL = "Operator approved these exact terms in chat"

    def setUp(self):
        super().setUp()
        self.init()
        self.constitution = self.repo.root / "specs/constitution.md"
        self.policy()
        self.cid = self.new("checkout")
        self.records = self.repo.change_dir(self.cid) / "resilience-decisions"

    def policy(self, kind="operational", eligibility="waivable", approve=True):
        set_file_section(self.constitution, "Resilience", f"""Checkout normally recovers within one hour.

| Rule | Kind | Waiver | Rule text |
| --- | --- | --- | --- |
| {self.RULE} | {kind} | {eligibility} | Checkout recovers within one hour. |
""")
        if approve:
            self.repo.ok("approve", "constitution", "--evidence", "Operator: policy approved")

    def decide(self, role="product-owner", evidence=None, **changes):
        decision = dict(rule=self.RULE, terms=self.TERMS, scope=self.SCOPE,
                        rationale="No checkout operates overnight", risk="Overnight downtime")
        decision.update(changes)
        draft = self.repo.write("decision.json", json.dumps(decision))
        args = ["approve", "resilience-exception", "--decision", str(draft),
                "--evidence", self.APPROVAL if evidence is None else evidence]
        if role is not None:
            args.extend(["--role", role])
        return self.repo.run(*args)

    def test_REQ_RES_001_S1_records_exact_decision(self):
        code, output = self.decide()
        self.assertEqual(code, 0, output)
        record_path, = self.records.glob("*.json")
        record = json.loads(record_path.read_text())
        self.assertEqual(record["change"], self.cid)
        self.assertEqual(record["constitution"], sdd.constitution_fingerprint(self.constitution.read_text()))
        self.assertEqual(record["rule"], self.RULE)
        self.assertEqual(record["rule_text"], "Checkout recovers within one hour.")
        self.assertEqual(record["terms"], self.TERMS)
        self.assertEqual(record["scope"], self.SCOPE)
        self.assertEqual(record["role"], "product-owner")
        self.assertEqual(record["evidence"], self.APPROVAL)
        self.assertEqual(record["rationale"], "No checkout operates overnight")
        self.assertEqual(record["risk"], "Overnight downtime")
        self.assertIn(record_path.stem, output)
        self.assertNotIn("expiry", record)
        self.assertNotIn("closure", record)

    def assert_decision_refused(self, result, detail):
        code, output = result
        self.assertEqual(code, 1, output)
        self.assertIn(detail, output)

    def test_REQ_RES_001_N1_requires_rationale(self):
        self.assert_decision_refused(self.decide(rationale=""), "missing rationale")
        self.assertEqual(list(self.records.glob("*.json")), [])

    def test_REQ_RES_001_N2_requires_stated_owner_role(self):
        for role in (None, "author"):
            with self.subTest(role=role):
                self.assert_decision_refused(self.decide(role=role), "--role product-owner")
                self.assertEqual(list(self.records.glob("*.json")), [])

    def test_REQ_RES_001_N3_keeps_original_decision_on_repeat(self):
        output = self.decide()
        self.assertEqual(output[0], 0, output[1])
        approval = self.repo.main_file(self.cid).read_bytes()
        record, = self.records.glob("*.json")
        before = record.read_bytes()
        self.assert_decision_refused(self.decide(), record.stem)
        self.assertEqual(list(self.records.glob("*.json")), [record])
        self.assertEqual(record.read_bytes(), before)
        self.assertEqual(self.repo.main_file(self.cid).read_bytes(), approval)

    def test_REQ_RES_001_N5_requires_approved_policy(self):
        self.policy(eligibility="non-waivable", approve=False)
        self.assert_decision_refused(self.decide(), "no approved resilience policy")
        self.assertEqual(list(self.records.glob("*.json")), [])
        self.assertTrue((self.repo.root / "decision.json").is_file())

    def test_REQ_RES_001_N6_refuses_unidentified_rule(self):
        self.assert_decision_refused(self.decide(rule="not-a-rule"), "unidentified or ambiguous resilience rule")
        self.assertEqual(list(self.records.glob("*.json")), [])
        self.assertTrue((self.repo.root / "decision.json").is_file())

    def test_REQ_RES_001_N7_privacy_cannot_be_waived(self):
        self.policy(kind="mandatory-privacy")
        before = self.repo.main_file(self.cid).read_bytes()
        self.assert_decision_refused(self.decide(), "non-waivable resilience rule")
        self.assertEqual(list(self.records.glob("*.json")), [])
        self.assertEqual(self.repo.main_file(self.cid).read_bytes(), before)

    def declare(self, reference, terms=None, scope=None, rule=None):
        path = self.repo.main_file(self.cid)
        text = path.read_text().split("\n## Resilience departures\n", 1)[0]
        path.write_text(text + f"""
## Resilience departures
| Rule | Terms | Scope | Decision |
| --- | --- | --- | --- |
| {rule or self.RULE} | {terms or self.TERMS} | {scope or self.SCOPE} | {reference} |
""")

    def test_REQ_RES_001_N4_ignores_interrupted_staging(self):
        before = self.repo.main_file(self.cid).read_text()
        self.records.mkdir()
        (self.records / "staging").mkdir()
        (self.records / "staging" / "decision").write_text('{"scope":')
        self.declare(self.cid + ":" + "a" * 64 + "." + "b" * 64)
        code, output = self.repo.run("check", "--stage", "spec")
        self.assertEqual(code, 1, output)
        self.assertIn("missing or incomplete resilience approval", output)
        self.assertEqual(list(self.records.glob("*.json")), [])
        self.assertEqual(sdd.approvals(self.repo.main_file(self.cid).read_text()), sdd.approvals(before))
        self.assertIn("status: draft", self.repo.main_file(self.cid).read_text())

    def ready(self, slug="ready-checkout", size="standard", number="001"):
        self.cid = self.new(slug, "--size", size)
        folder = self.repo.change_dir(self.cid)
        self.records = folder / "resilience-decisions"
        requirements = VALID_REQS.replace("DUR-001", f"DUR-{number}")
        if size == "mini":
            self.repo.fill(self.cid, reqs=requirements,
                           design_and_tasks=VALID_TASKS.replace("DUR-001", f"DUR-{number}"))
        else:
            set_file_section(folder / "spec.md", "Requirements", requirements)
            set_file_section(folder / "clarifications.md", "Clarifications", ROUND_DONE.replace("DUR-001", f"DUR-{number}"))
        return folder

    def approved_decision(self, **changes):
        code, output = self.decide(**changes)
        self.assertEqual(code, 0, output)
        return output.strip().split()[-1]

    def test_REQ_RES_002_S1_REQ_RES_002_S2_REQ_RES_002_S3_REQ_RES_002_S4_REQ_RES_002_S5_REQ_RES_002_B1_gate_and_archive(self):
        folder = self.ready()
        reference = self.approved_decision()
        self.declare(reference)
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec approved")
        self.assertIn(reference, self.approval_evidence("spec"))
        record, = self.records.glob("*.json")
        before = record.read_bytes()
        self.assertEqual(json.loads(before)["terms"], self.TERMS)
        set_file_section(folder / "design.md", "Test strategy", "- Test command: python3 -m unittest")
        set_file_section(folder / "tasks.md", "Tasks", STD_DONE_TASKS)
        self.repo.ok("advance", "designed")
        self.repo.ok("approve", "plan", "--evidence", "Operator: plan approved")
        self.repo.ok("advance", "implementing")
        self.repo.ok("advance", "verifying")
        self.repo.write("tests/test_dur.py", "REQ_DUR_001_S1 REQ_DUR_001_N1")
        set_file_section(folder / "verification.md", "Verification", "Verdict: PASS")
        self.repo.ok("approve", "results", "--evidence", "Operator: results approved")
        self.repo.ok("archive")
        archived = self.repo.change_dir(self.cid)
        self.assertEqual((archived / self.records.name / record.name).read_bytes(), before)
        self.assertIn(reference, self.approval_evidence("spec"))

        self.ready("mini-checkout", "mini", "002")
        reference = self.approved_decision()
        self.declare(reference)
        self.repo.ok("approve", "plan", "--evidence", "Operator: plan approved")
        self.assertIn(reference, self.approval_evidence("plan"))

        self.constitution.write_text(re.sub(r"(?ms)^## Resilience\n.*?(?=^## |\Z)", "",
                                           self.constitution.read_text(), count=1))
        self.repo.ok("approve", "constitution", "--evidence", "Operator: standard constitution")
        self.ready("without-departure", number="003")
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec approved")
        historic = self.repo.main_file(self.cid).read_bytes()
        self.repo.ok("check", "--stage", "spec")
        self.assertEqual(self.repo.main_file(self.cid).read_bytes(), historic)

    def approval_evidence(self, gate):
        parts = sdd.constitution_parts(self.repo.main_file(self.cid).read_text())
        rows = sdd.read_table(parts["Approvals"], ("Gate", "Date", "Evidence"))
        return next(evidence for name, _, evidence in rows if name == gate)

    def assert_gate_refused(self, detail, gate="spec"):
        proposal = self.repo.main_file(self.cid)
        before = proposal.read_bytes()
        files = {path: path.read_bytes() for path in self.records.glob("*.json") if path.is_file()}
        self.assert_decision_refused(self.repo.run("approve", gate, "--evidence", "Operator: approve"), detail)
        self.assertEqual(proposal.read_bytes(), before)
        self.assertEqual(files, {path: path.read_bytes() for path in self.records.glob("*.json") if path.is_file()})

    def test_REQ_RES_002_N1_refuses_missing_approval(self):
        self.ready()
        self.declare(self.cid + ":" + "a" * 64 + "." + "b" * 64)
        self.assert_gate_refused("missing or incomplete resilience approval")

    def test_REQ_RES_002_N2_refuses_changed_terms(self):
        self.ready()
        self.declare(self.approved_decision(), terms=self.TERMS.replace("09:00", "10:00"))
        self.assert_gate_refused("resilience approval terms do not match")

    def seed_successor(self, predecessor, slot="7" * 64, terms=None):
        folder = self.repo.change_dir(self.cid)
        seed = sdd.read_resilience_record(folder, predecessor)
        seed.update(predecessor=predecessor, terms=terms or self.TERMS.replace("09:00", "08:00"))
        digest = sdd.resilience_digest(seed)
        (self.records / f"{slot}.json").write_text(json.dumps({**seed, "digest": digest}))
        return f"{self.cid}:{slot}.{digest}"

    def test_REQ_RES_002_N3_refuses_superseded_decision(self):
        self.ready()
        reference = self.approved_decision()
        self.seed_successor(reference)
        self.declare(reference)
        self.assert_gate_refused("resilience approval was superseded")

    def test_REQ_RES_002_N4_requires_current_constitution(self):
        self.ready()
        proposal = self.repo.main_file(self.cid)
        set_file_section(proposal, "Intent", "Keep checkout available.")
        set_file_section(proposal, "Scope", "- In: checkout.")
        self.repo.ok("approve", "intent", "--evidence", "Operator: intent approved")
        reference = self.approved_decision()
        self.constitution.write_text(self.constitution.read_text().replace("within one hour", "within two hours"))
        self.repo.ok("approve", "constitution", "--evidence", "Operator: policy reapproved")
        self.declare(reference)
        self.assert_gate_refused("resilience approval constitution does not match")
        self.assertEqual(self.approval_evidence("intent"), "Operator: intent approved")

    def test_REQ_RES_002_N5_refuses_nonwaivable_at_gate(self):
        self.ready()
        reference = self.approved_decision()
        self.policy(eligibility="non-waivable")
        self.declare(reference)
        self.assert_gate_refused("non-waivable resilience rule")

    def test_REQ_RES_002_N6_refuses_unreadable_record(self):
        self.ready()
        reference = self.approved_decision()
        record, = self.records.glob("*.json")
        record.unlink()
        record.mkdir()
        self.declare(reference)
        self.assert_gate_refused("unreadable resilience approval")

    def test_REQ_RES_002_N8_refuses_missing_reference(self):
        self.ready()
        self.declare("")
        self.assert_gate_refused("missing resilience approval reference")

    def test_REQ_RES_002_N9_refuses_reference_from_another_change(self):
        reference = self.approved_decision()
        self.ready("different", "mini")
        self.declare(reference)
        self.assert_gate_refused("resilience approval references the wrong change", gate="plan")

    def test_REQ_RES_002_N10_refuses_reference_for_a_different_rule(self):
        self.ready()
        policy = sdd.constitution_parts(self.constitution.read_text())["Resilience"].rstrip()
        set_file_section(self.constitution, "Resilience",
                         policy + "\n| inventory | operational | waivable | Preserve inventory. |\n")
        self.repo.ok("approve", "constitution", "--evidence", "Operator: extended policy")
        self.declare(self.approved_decision(), rule="inventory")
        self.assert_gate_refused("resilience approval rule does not match")

    def test_REQ_RES_002_N11_refuses_scope_expansion(self):
        self.ready(size="mini")
        self.declare(self.approved_decision(scope="dispatch"), scope="checkout and dispatch")
        self.assert_gate_refused("resilience approval scope does not match", gate="plan")

    def test_REQ_RES_002_N12_requires_identified_rule(self):
        self.ready()
        self.declare(self.approved_decision(), rule="unidentified")
        self.assert_gate_refused("unidentified or ambiguous resilience rule")

    def test_REQ_RES_002_N13_refuses_copied_approval_binding(self):
        self.ready()
        reference = self.approved_decision()
        record, = self.records.glob("*.json")
        altered = json.loads(record.read_text())
        altered["terms"] = self.TERMS.replace("09:00", "10:00")
        record.write_text(json.dumps(altered))
        self.declare(reference, terms=altered["terms"])
        self.assert_gate_refused("resilience approval binding mismatch")

    def test_REQ_RES_002_N14_refuses_ambiguous_decision_history(self):
        self.ready()
        reference = self.approved_decision()
        successor = self.seed_successor(reference)
        self.seed_successor(reference, slot="8" * 64, terms="Open by 07:00.")
        self.declare(successor, terms=self.TERMS.replace("09:00", "08:00"))
        self.assert_gate_refused("ambiguous resilience approval history")

    def test_REQ_RES_003_S1_appends_approved_revision(self):
        self.ready()
        original = self.approved_decision()
        old_path, = self.records.glob("*.json")
        before = old_path.read_bytes()
        new_terms = self.TERMS.replace("09:00", "08:00")
        successor = self.approved_decision(predecessor=original, terms=new_terms)
        self.assertNotEqual(successor, original)
        self.assertEqual(len(list(self.records.glob("*.json"))), 2)
        self.assertEqual(old_path.read_bytes(), before)
        new_record = sdd.read_resilience_record(self.repo.change_dir(self.cid), successor)
        self.assertEqual(new_record["predecessor"], original)
        self.assertEqual(new_record["terms"], new_terms)
        self.assertEqual(new_record["role"], "product-owner")
        self.assertEqual(new_record["evidence"], self.APPROVAL)
        self.declare(successor, terms=new_terms)
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec approved")
        self.assertIn(successor, self.approval_evidence("spec"))

    def test_REQ_RES_003_N1_requires_existing_predecessor(self):
        self.approved_decision()
        before = {path: path.read_bytes() for path in self.records.glob("*.json")}
        missing = self.cid + ":" + "f" * 64 + "." + "a" * 64
        self.assert_decision_refused(self.decide(predecessor=missing), "missing or incomplete resilience approval")
        self.assertEqual(before, {path: path.read_bytes() for path in self.records.glob("*.json")})

    def test_REQ_RES_003_N2_requires_new_owner_approval(self):
        original = self.approved_decision()
        self.assert_decision_refused(self.decide(role="author", predecessor=original), "--role product-owner")
        self.assert_decision_refused(self.decide(evidence="", predecessor=original), "needs --evidence")
        self.assertEqual(len(list(self.records.glob("*.json"))), 1)
        sdd.require_current_resilience_decision(self.repo.change_dir(self.cid), original)

    def test_REQ_RES_003_N3_refuses_superseded_predecessor(self):
        original = self.approved_decision()
        successor = self.approved_decision(predecessor=original, terms="Ready by 08:00.")
        before = {path: path.read_bytes() for path in self.records.glob("*.json")}
        self.assert_decision_refused(self.decide(predecessor=original, terms="Ready by 07:00."), "was superseded")
        sdd.require_current_resilience_decision(self.repo.change_dir(self.cid), successor)
        self.assertEqual(before, {path: path.read_bytes() for path in self.records.glob("*.json")})

    def test_REQ_RES_003_N4_ignores_interrupted_revision(self):
        self.ready()
        original = self.approved_decision()
        old_path, = self.records.glob("*.json")
        before = old_path.read_bytes()
        staged = self.records / "staging"
        staged.mkdir()
        (staged / "decision").write_text('{"predecessor":')
        missing = self.cid + ":" + sdd.resilience_digest({"predecessor": original}) + "." + "a" * 64
        self.declare(missing)
        self.assert_gate_refused("missing or incomplete resilience approval")
        self.assertEqual(old_path.read_bytes(), before)
        self.assertEqual(list(self.records.glob("*.json")), [old_path])
        sdd.require_current_resilience_decision(self.repo.change_dir(self.cid), original)

    def test_REQ_RES_003_B1_concurrent_revisions_have_one_winner(self):
        original = self.approved_decision()
        old_path, = self.records.glob("*.json")
        before = old_path.read_bytes()
        self.competing_revisions(original)
        self.assertEqual(len(list(self.records.glob("*.json"))), 2)
        self.assertEqual(old_path.read_bytes(), before)

    def competing_revisions(self, original):
        requests = []
        for i in (7, 8):
            draft = dict(rule=self.RULE, terms=f"Ready by 0{i}:00.", scope=self.SCOPE,
                         rationale="Overnight", risk="Downtime", predecessor=original)
            path = self.repo.write(f"revision-{i}.json", json.dumps(draft))
            requests.append((types.SimpleNamespace(role="product-owner", decision=str(path)),
                             f"Operator approved 0{i}:00"))
        publish = sdd.write_resilience_record
        ready = threading.Barrier(2)

        def publish_together(folder, slot, record):
            ready.wait(timeout=10)
            return publish(folder, slot, record)

        def approve_revision(request):
            args, evidence = request
            try:
                sdd.approve_resilience_exception(sdd.Project(self.repo.root), self.repo.main_file(self.cid),
                                                 args, evidence)
            except sdd.SddError as error:
                return str(error)
            return "approved"

        with mock.patch.object(sdd, "write_resilience_record", side_effect=publish_together):
            with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
                outcomes = list(pool.map(approve_revision, requests))
        self.assertEqual(outcomes.count("approved"), 1, outcomes)
        refused = next(result for result in outcomes if result != "approved")
        self.assertIn("competing", refused)

    def test_REQ_RES_001_N4_REQ_RES_001_N7_preserves_existing_approvals(self):
        self.ready()
        policy = sdd.constitution_parts(self.constitution.read_text())["Resilience"].rstrip()
        set_file_section(self.constitution, "Resilience", policy +
                         "\n| personal-data | mandatory-privacy | waivable | Preserve recovery safeguards. |\n")
        self.repo.ok("approve", "constitution", "--evidence", "Operator: policy approved")
        reference = self.approved_decision()
        before_records = {path: path.read_bytes() for path in self.records.glob("*.json")}
        proposal = self.repo.main_file(self.cid)
        set_file_section(proposal, "Intent", "Keep checkout available.")
        set_file_section(proposal, "Scope", "- In: checkout.")
        self.repo.ok("approve", "intent", "--evidence", "Operator: intent approved")
        prior_gates = sdd.constitution_parts(proposal.read_text())["Approvals"].splitlines()
        attempted = []

        def fail_publish(staged, destination):
            decision = json.loads(staged.read_text())
            self.assertEqual(decision["scope"], "stock during overnight failures")
            attempted.append(f"{self.cid}:{destination.stem}.{decision['digest']}")
            staged.write_text('{"scope":')
            raise OSError("injected interruption after staging")

        with mock.patch.object(sdd.os, "link", side_effect=fail_publish):
            self.assert_decision_refused(self.decide(scope="stock during overnight failures"),
                                         "cannot store resilience decision")
        missing, = attempted
        self.declare(missing, scope="stock during overnight failures")
        before = proposal.read_bytes()
        checked = subprocess.run([sys.executable, "-B", str(SCRIPT), "--root", str(self.repo.root),
                                  "check", "--stage", "spec"], capture_output=True, text=True, timeout=15)
        self.assertEqual(checked.returncode, 1, checked.stdout + checked.stderr)
        self.assertIn("missing or incomplete resilience approval", checked.stdout + checked.stderr)
        self.assertEqual(proposal.read_bytes(), before)
        self.assert_decision_refused(self.decide(rule="personal-data"), "non-waivable resilience rule")
        self.assertEqual(proposal.read_bytes(), before)
        self.assertEqual(sdd.constitution_parts(proposal.read_text())["Approvals"].splitlines(), prior_gates)
        self.assertEqual({path: path.read_bytes() for path in self.records.glob("*.json")}, before_records)
        sdd.require_current_resilience_decision(self.repo.change_dir(self.cid), reference)

    def test_REQ_RES_002_B1_applies_at_and_after_brussels_cutoff(self):
        # Brussels uses CET in December. A fixed UTC offset keeps this test
        # independent of the host time zone and tzdata installation.
        brussels = dt.timezone(dt.timedelta(hours=1))
        date_type, datetime_type = dt.date, dt.datetime
        for seconds, number in ((0, "001"), (1, "002")):
            with self.subTest(seconds=seconds):
                self.ready(f"checkout-{number}", number=number)
                reference = self.approved_decision()
                self.declare(reference)
                cutoff = datetime_type(2026, 12, 19, 9, 0, seconds, tzinfo=brussels)

                class FixedDate(date_type):
                    @classmethod
                    def today(cls):
                        return cutoff.date()

                class FixedDateTime(datetime_type):
                    @classmethod
                    def now(cls, tz=None):
                        return cutoff.astimezone(tz) if tz else cutoff.replace(tzinfo=None)

                    @classmethod
                    def utcnow(cls):
                        return cutoff.astimezone(dt.timezone.utc).replace(tzinfo=None)

                with mock.patch.object(sdd.dt, "date", FixedDate), \
                        mock.patch.object(sdd.dt, "datetime", FixedDateTime), \
                        mock.patch.object(time, "time", return_value=cutoff.timestamp()):
                    self.repo.ok("approve", "spec", "--evidence", "Operator: spec approved")
                self.assertIn(reference, self.approval_evidence("spec"))
                decision = sdd.read_resilience_record(self.repo.change_dir(self.cid), reference)
                self.assertEqual(decision["terms"], self.TERMS)

    def test_REQ_RES_002_N13_refuses_valid_record_with_another_reference(self):
        self.ready()
        first = self.approved_decision()
        other_terms, other_scope = "Restore by 10:00.", "stock overnight"
        other = self.approved_decision(terms=other_terms, scope=other_scope)
        self.assertEqual(sdd.read_resilience_record(self.repo.change_dir(self.cid), other)["terms"], other_terms)
        first_slot = first.split(":", 1)[1].split(".", 1)[0]
        other_slot = other.split(":", 1)[1].split(".", 1)[0]
        shutil.copyfile(self.records / f"{other_slot}.json", self.records / f"{first_slot}.json")
        self.declare(first, terms=other_terms, scope=other_scope)
        self.assert_gate_refused("resilience approval binding mismatch")

    def test_REQ_RES_003_B1_committed_winner_is_effective(self):
        self.ready()
        original = self.approved_decision()
        prior, = self.records.glob("*.json")
        before = prior.read_bytes()
        self.competing_revisions(original)
        winner, = (path for path in self.records.glob("*.json") if path != prior)
        payload = json.loads(winner.read_text())
        self.assertEqual(payload["predecessor"], original)
        self.assertEqual(prior.read_bytes(), before)
        reference = f"{self.cid}:{winner.stem}.{payload['digest']}"
        self.declare(reference, terms=payload["terms"])
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec approved")
        self.assertIn(reference, self.approval_evidence("spec"))
        self.assertEqual(prior.read_bytes(), before)

    def log_amendment(self, reason, number=1):
        proposal = self.repo.main_file(self.cid)
        addition = f"- A{number} 2026-12-19: clarification → {reason}"
        body = sdd.constitution_parts(proposal.read_text()).get("Amendments", "")
        set_file_section(proposal, "Amendments", "\n".join(filter(None, (body, addition))))

    def test_REQ_RES_002_S6_REQ_RES_002_S7_amendment_preserves_decision_history(self):
        folder = self.ready()
        original = self.approved_decision()
        self.declare(original)
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec approved")
        prior_approval = self.approval_evidence("spec")
        original_record, = self.records.glob("*.json")
        before = original_record.read_bytes()

        amended_terms = self.TERMS.replace("09:00", "10:00")
        revised = self.approved_decision(predecessor=original, terms=amended_terms)
        self.declare(revised, terms=amended_terms)
        self.log_amendment("set the new readiness target")
        self.repo.ok("approve", "amend", "--evidence", "Operator: 10:00 amendment approved")
        self.assertIn(revised, self.approval_evidence("amend"))
        self.assertEqual(self.approval_evidence("spec"), prior_approval)
        self.assertIn(original, prior_approval)
        self.assertEqual(original_record.read_bytes(), before)
        self.repo.ok("check", "--stage", "spec")

        self.constitution.write_text(self.constitution.read_text().replace("within one hour", "within two hours"))
        self.repo.ok("approve", "constitution", "--evidence", "Operator: policy reapproved")
        history = sdd.constitution_parts(self.repo.main_file(self.cid).read_text())["Approvals"].splitlines()
        spec = folder / "spec.md"
        spec.write_text(spec.read_text().replace("return the total number of minutes",
                                                 "return the total number of elapsed minutes"))
        self.log_amendment("clarify the unrelated parser requirement", number=2)
        self.repo.ok("approve", "amend", "--evidence", "Operator: unrelated amendment approved")
        approvals = sdd.constitution_parts(self.repo.main_file(self.cid).read_text())["Approvals"].splitlines()
        self.assertEqual(approvals[:-1], history)
        self.assertIn("Operator: unrelated amendment approved", approvals[-1])
        self.repo.ok("check", "--stage", "spec")

    def test_REQ_RES_002_N15_refuses_changed_amended_terms(self):
        self.ready()
        original = self.approved_decision()
        self.declare(original)
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec approved")
        self.declare(original, terms=self.TERMS.replace("09:00", "10:00"))
        self.log_amendment("change the agreed recovery time")
        self.assert_gate_refused("resilience approval terms do not match", gate="amend")

    def test_REQ_RES_002_N16_refuses_unapproved_new_departure(self):
        self.ready()
        self.repo.ok("approve", "spec", "--evidence", "Operator: spec approved without a departure")
        self.declare("")
        self.log_amendment("add an exception for checkout")
        self.assert_gate_refused("missing resilience approval reference", gate="amend")
