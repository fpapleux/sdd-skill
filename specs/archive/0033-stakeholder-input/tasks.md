<!-- Planner: one task per scenario (grouped where one minimal code serves several happy or boundary examples), each negative right after its happy path. Order: the interview file and its refusals (REQ-STK-001), then the private-details scan (REQ-STK-002, with REQ-STK-001.N9 after it), the return (REQ-STK-003), the reconciliation check (REQ-STK-004), the locks (REQ-APR-009 N10, N11, B5, B3 and REQ-PRP-002: the later intent tasks need the table in the fingerprint), the intent refusal (REQ-STK-005, REQ-APR-008.N9), the round gate (REQ-STK-006), then one guard task per [MODIFIED] requirement for its existing living scenarios (REQ-APR-008, REQ-APR-009, REQ-PRP-002; their tests stay as they are). Strong tier only for the main mechanisms (the interview file, the return store and fingerprint, the reconciliation check with its dropped-point, missing-return and changed-return errors, the intent lock). Tasks that already pass with earlier code say so on their `also:` line. Method text and release work (design.md, "Method changes") are project rule 1: verified by review, no test; noted on the last scenario task. Amendment A1 (the cut-off): T91 and T92 (REQ-STK-003.S3, REQ-APR-009.S4) removed with their scenarios; T65, T69, T70, T73, T74, T76-T83 and T89 unticked (their Givens now close the round before the intent approval); T102-T112 added after T101: the close command and its refusals (REQ-STK-007), the closed refusals of return and interview, the open-round refusal of approve intent. -->

## Tasks

- [x] T1 REQ-STK-001.S1 REQ-STK-001.S2 stakeholders interview writes interview.md on a standard feature and a mini hardening draft, the change files unchanged
  - tier: strong
  - also: new mechanism: the `stakeholders` parser with the `interview` subcommand, cmd_stakeholders_interview, round_refusal (status only for now), topic_lines extracted from intent_problems (REQ-APR-008.N2 unchanged), interview_parts (title, Intent, Scope, Topics as topic and answer, Terms as term and meaning), the shipped templates/stakeholder-interview.md (heading, `## Interview instructions` ending with the return layout and `Change: {{id}}`), write_atomic of the file; scaffolding folded in: StakeholderBase(TopicsBase) with s1(), ret(), table() and the nothing-stored assertion over snapshot(); S1 and S2 are grouped, one minimal code serves both sizes
  - test: tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_S1_S2_stakeholders_interview_writes_the_file_and_leaves_the_change
  - red: AssertionError: '' != '0001-x: wrote specs/changes/0001-x/stakeh[44 chars]lder' (1 tests, failures=1: no interview command behavior yet, stub prints nothing)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T2 REQ-STK-001.N10 Refuse a defect change at spec-approved: the status error comes before the type error, no stakeholders folder
  - tier: mid
  - also: changes existing code: round_refusal raises the status error (not draft or clarifying) first
  - test: tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N10_a_defect_change_at_spec_approved_gets_the_status_error
  - red: pre-existing (after T1) — round_refusal from T1 already raises the status error before any other check
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T3 REQ-STK-001.N4 Refuse a feature change at spec-approved with the status error
  - tier: light
  - also: expect pre-existing after the STK-001 N10 task: same status check
  - test: tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N4_a_feature_change_at_spec_approved_gets_the_status_error
  - red: pre-existing (after T1) — the same status check as T2 refuses a feature change
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T4 REQ-STK-001.N3 Refuse after approve intent: the stakeholder round comes before the intent approval, still one intent row
  - tier: mid
  - also: changes existing code: round_refusal tests the exact "intent" cell (after the status, before the type) for interview
  - test: tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N3_a_round_after_approve_intent_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: an intent row does not stop the round yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.4s

- [x] T5 REQ-STK-001.N5 Refuse a defect draft: a stakeholder round is for feature and hardening changes
  - tier: mid
  - also: changes existing code: round_refusal adds the type error last
  - test: tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N5_a_defect_draft_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: a defect draft is not refused yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T6 REQ-STK-001.N1 Refuse an Intent holding only the template comment, no stakeholders folder created
  - tier: mid
  - also: changes existing code: cmd_stakeholders_interview collects the four content checks (Intent empty, Scope empty, topic_lines, private findings later), prints their lines, raises `interview file not written: <first>`, and creates nothing before they pass
  - test: tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N1_an_intent_holding_only_the_template_comment_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: an empty Intent does not refuse yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T7 REQ-STK-001.N2 Refuse a Scope holding only the template comment
  - tier: light
  - also: expect pre-existing after the STK-001 N1 task: the Scope check is collected with the Intent check
  - test: tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N2_a_scope_holding_only_the_template_comment_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: an empty Scope does not refuse yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T8 REQ-STK-001.N7 Refuse an uncovered interview (must-never row removed): the topic line and the not-covered error
  - tier: mid
  - also: changes existing code: the collected topic_lines are printed and the not-covered error raised
  - test: tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N7_an_uncovered_interview_is_refused_with_its_topic_line
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: an uncovered interview does not refuse yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T9 REQ-STK-001.N8 Refuse a change with no Topics section: the missing-section line and the not-covered error
  - tier: light
  - also: expect pre-existing after the STK-001 N7 task: topic_lines returns the missing-section line
  - test: tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_N8_a_change_with_no_topics_section_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: a missing Topics section does not refuse yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T10 REQ-STK-002.N1 Refuse a Scope holding an absolute path: a line naming Scope and the path, the private-details error, nothing written
  - tier: mid
  - also: new mechanism: private_findings (path word rule: strip leading quotes, brackets and backticks, starts with `/` with two or more segments) over the title, Intent, Scope and carried Topics and Terms cells (the exact text interview_parts carries), the `private detail in <Section>: <text>` lines, the error `interview file not written: remove the private details first` collected after the three earlier refusals
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N1_a_path_in_the_scope_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: the private-details scan does not exist yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T11 REQ-STK-002.N7 Refuse a Scope holding /etc/hosts
  - tier: light
  - also: expect pre-existing after the STK-002 N1 task: a two-segment path
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N7_etc_hosts_in_the_scope_is_refused
  - red: pre-existing (after T10) — the two-segment path rule of T10 already refuses /etc/hosts
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T12 REQ-STK-002.N8 Refuse a Scope holding a path inside backticks: the reported text drops the backticks
  - tier: mid
  - also: changes existing code: private_findings strips leading and trailing quotes, brackets, backticks and `.,;:!?` from the word before the report
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N8_a_path_in_backticks_is_refused_without_the_backticks
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: a path inside backticks is not recognized yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T13 REQ-STK-002.N2 Refuse an Intent holding ~/notes/checkout.txt
  - tier: mid
  - also: changes existing code: private_findings adds the `~/` word rule
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N2_a_home_folder_path_in_the_intent_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: a ~/ path is not refused yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T14 REQ-STK-002.N3 Refuse a topic answer holding a drive path (C:\work\orders.xlsx), the line naming Topics
  - tier: mid
  - also: changes existing code: private_findings adds the drive-letter word rule
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N3_a_drive_path_in_a_topic_answer_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: a drive path is not refused yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T15 REQ-STK-002.N4 Refuse a topic answer holding an email address, the line naming Topics
  - tier: mid
  - also: changes existing code: private_findings adds the local@domain-with-a-dot word rule
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N4_an_email_address_in_a_topic_answer_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: an email address is not refused yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T16 REQ-STK-002.N5 Refuse an Intent holding a fenced code block: one line naming Intent, "fenced code block" and its first content line
  - tier: mid
  - also: changes existing code: private_findings reports a fenced block, closed or not, as one finding (the `FENCE` rule of blank_fences) and does not scan the lines inside it again
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N5_a_fenced_code_block_in_the_intent_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to... (1 tests, failures=1: a fenced code block is not refused yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T17 REQ-STK-002.B4 Refuse a Scope holding the two-segment product route /api/orders like a path
  - tier: light
  - also: expect pre-existing after the STK-002 N1 task: two segments
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B4_a_two_segment_product_route_is_refused_like_a_path
  - red: pre-existing (after T10) — a /api/orders word has two segments, as T10's rule counts
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T18 REQ-STK-002.B2 Two findings in one Scope: two finding lines, one error
  - tier: mid
  - also: changes existing code: expect pre-existing if private_findings returns every finding; otherwise collect all of them before the error
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B2_two_findings_in_one_scope_print_two_lines_and_one_error
  - red: pre-existing (after T15) — private_findings returns every finding, and the email rule was the second of the two
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T19 REQ-STK-002.B1 REQ-STK-002.B3 Harmless words pass: and/or, `specs/changes` in backticks, a URL, /sdd propose, /checkout, 24/7 (grouped boundaries of the path rule)
  - tier: mid
  - also: expect pre-existing after the STK-002 N1 and N8 tasks: one segment, no leading slash and a URL are not findings; grouped because one minimal rule satisfies both
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B1_B3_harmless_words_pass
  - red: pre-existing (after T12) — one segment, no leading slash and a URL are not findings of the path rule
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T20 REQ-STK-002.N6 A refused second run leaves the first interview.md byte-for-byte unchanged
  - tier: mid
  - also: expect pre-existing after the STK-002 N1 task: nothing is written when a refusal comes first
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_N6_a_refused_second_run_leaves_the_first_file_unchanged
  - red: pre-existing (after T10) — a private-detail refusal comes before any write, so the first file stays
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T21 REQ-STK-001.N9 Both an uncovered interview and a private detail: both line sets printed, the first error is not-covered, no private-details error
  - tier: mid
  - also: expect pre-existing after the STK-002 N1 task if the checks are collected in the order status, intent row, type, Intent, Scope, topics, private details; otherwise fix the order of the collected errors
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_001_N9_an_uncovered_interview_with_a_private_detail_prints_both_and_the_first_error
  - red: pre-existing (after T10) — the checks are collected in the order Intent, Scope, topics, private details and the first error is printed
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T22 REQ-STK-001.N6 A read-only change folder: cannot write the interview path, no file, proposal.md unchanged
  - tier: mid
  - also: changes existing code: OSError from mkdir or write_atomic removes a folder this run created and raises `cannot write specs/changes/<id>/stakeholders/interview.md` (chmod double, skipped as root)
  - test: tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_N6_a_read_only_change_folder_gives_the_write_error
  - red: PermissionError: [Errno 13] Permission denied: '.../specs/changes/0001-x/stakeholders' (1 tests, errors=1: mkdir of a read-only folder is not caught)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T23 REQ-STK-001.S3 A second run after a Scope edit rewrites interview.md from the current text, nothing else changed
  - tier: light
  - also: expect pre-existing after the first STK-001 task: the file is written each run
  - test: tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_S3_a_second_run_rewrites_the_file_from_the_current_scope
  - red: pre-existing (after T1) — the file is written on each run from the current Scope
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T24 REQ-STK-001.S4 An interview on a change at clarifying writes the file and leaves the status
  - tier: light
  - also: expect pre-existing after the first STK-001 task
  - test: tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_S4_an_interview_at_clarifying_keeps_the_status
  - red: pre-existing (after T1) — clarifying is an open status and the status is never changed
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T25 REQ-STK-001.B1 Sources and the stakeholders topic answer never reach interview.md
  - tier: mid
  - also: changes existing code: interview_parts drops the Source column and the `stakeholders` row (case ignored)
  - test: tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B1_sources_and_the_stakeholders_answer_never_reach_the_file
  - red: AssertionError: 'finance and support' unexpectedly found in '# Stakeholder interview — 0001-x: X...' (1 tests, failures=1: the stakeholders row is carried)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T26 REQ-STK-001.B2 No Terms section: no Terms part; Open questions, Approvals and front matter never carried
  - tier: light
  - also: expect pre-existing after the first STK-001 task: only the four sections are read
  - test: tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B2_no_terms_section_and_nothing_else_of_the_change_is_carried
  - red: pre-existing (after T1) — only Intent, Scope, Topics and Terms are read, and without a Terms section no Terms part is written
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T27 REQ-STK-001.B3 An HTML comment in the Intent is not carried
  - tier: light
  - also: expect pre-existing after the first STK-001 task: comments are removed
  - test: tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B3_an_html_comment_in_the_intent_is_not_carried
  - red: pre-existing (after T1) — interview_parts removes comments before reading the sections
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T28 REQ-STK-001.B4 An open clarification marker in the Scope is carried as written and does not refuse
  - tier: light
  - also: expect pre-existing after the first STK-001 task: only comments are removed
  - test: tests/test_sdd.py::StakeholderInterviewWriteTests.test_REQ_STK_001_B4_an_open_marker_in_the_scope_is_carried_and_does_not_refuse
  - red: pre-existing (after T1) — only comments are removed, so the marker is carried and the interview does not check it
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests) in 0.3s

- [x] T29 REQ-STK-003.S1 REQ-STK-003.B1 REQ-STK-003.B3 stakeholders return stores a return byte-for-byte, records label and fingerprint, prints the count (2 points; 40-character label; exactly one point)
  - tier: strong
  - also: new mechanism: the `return` subcommand, cmd_stakeholders_return, read_return (Change line, Stakeholder line, LABEL, POINT_LINE), fingerprint/text_form (sha256 of the LF-normalized, trailing-space-stripped text, 12 hex), read_returns, write_atomic accepting bytes, the `stakeholder_returns` front matter key, the unchanged source file and no source path in any file; scaffolding: the ret() double writing the return into a separate download folder; S1, B1 and B3 grouped, one minimal code serves all three
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_S1_B1_B3_a_return_is_stored_byte_for_byte_with_its_fingerprint
  - red: AssertionError: '' != '0001-x: stored the return of finance (2 points)' (1 tests, failures=1: the return subcommand is a parser stub, nothing stored)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T30 REQ-STK-003.S2 A second return from another stakeholder is stored beside the first, finance.md unchanged
  - tier: mid
  - also: changes existing code: the record keeps earlier labels in storing order
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_S2_a_second_return_is_stored_beside_the_first
  - red: AssertionError: Lists differ: ['support'] != ['finance', 'support'] (1 tests, failures=1: the second return replaces the record of the first)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T31 REQ-STK-003.N1 A missing return file: cannot read it, nothing stored, no returns folder
  - tier: light
  - also: changes existing code: OSError on read_bytes raises `cannot read <file as given>`
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N1_a_missing_return_file_cannot_be_read
  - red: FileNotFoundError: [Errno 2] No such file or directory: 'missing.md' (1 tests, errors=1: the read error is not caught)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T32 REQ-STK-003.N12 A folder given as the return file: cannot read it, nothing stored
  - tier: light
  - also: expect pre-existing after the STK-003 N1 task: OSError on a folder
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N12_a_folder_given_as_the_return_file_cannot_be_read
  - red: pre-existing (after T31) — OSError on read_bytes of a folder is the same cannot-read refusal
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T33 REQ-STK-003.N2 A return naming another change is refused
  - tier: mid
  - also: changes existing code: read_return compares the Change line with the active change
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N2_a_return_naming_another_change_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of finance (1 points) (1 tests, failures=1: another change is not refused)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T34 REQ-STK-003.N13 A return with no Change line is refused
  - tier: light
  - also: changes existing code: read_return refuses a missing Change line first
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N13_a_return_with_no_change_line_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of finance (1 points) (1 tests, failures=1: a return with no Change line is stored)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T35 REQ-STK-003.N3 A return with no Stakeholder line is refused
  - tier: light
  - also: changes existing code: read_return refuses a missing Stakeholder line
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N3_a_return_with_no_stakeholder_line_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of None (1 points) (1 tests, failures=1: a return with no Stakeholder line is stored under None)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T36 REQ-STK-003.N4 A label with capitals and a space is refused with the label error
  - tier: mid
  - also: changes existing code: read_return checks the label against LABEL
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N4_a_label_with_capitals_and_a_space_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of Finance Team (1 points) (1 tests, failures=1: a label with capitals and a space is stored)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T37 REQ-STK-003.B2 A 41-character label is refused with the label error
  - tier: light
  - also: expect pre-existing after the STK-003 N4 task: the length bound sits in LABEL
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_B2_a_41_character_label_is_refused
  - red: pre-existing (after T36) — the 40-character bound sits in LABEL, so 41 characters fail the same check
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T38 REQ-STK-003.N5 A return with no point line is refused
  - tier: mid
  - also: changes existing code: read_return refuses a return with no point
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N5_a_return_with_no_point_line_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of finance (0 points) (1 tests, failures=1: a return with no point is stored)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T39 REQ-STK-003.N6 A return listing P1 twice is refused
  - tier: mid
  - also: changes existing code: read_return refuses the first point listed twice
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N6_a_return_listing_p1_twice_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of finance (2 points) (1 tests, failures=1: a repeated P1 is stored)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T40 REQ-STK-003.N7 A binary file (PNG bytes, a NUL byte) is refused as not text
  - tier: mid
  - also: changes existing code: read_return refuses a NUL byte first
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N7_a_binary_file_is_refused_as_not_text
  - red: UnicodeDecodeError: 'utf-8' codec can't decode byte 0x89 in position 0 (1 tests, errors=1: a binary file is not refused, the decode crashes)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T41 REQ-STK-003.N14 A Latin-1 byte (0xE9) is refused as not text
  - tier: light
  - also: expect pre-existing after the STK-003 N7 task: the UTF-8 decode error is the same refusal
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N14_a_latin_1_byte_is_refused_as_not_text
  - red: UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 44 (1 tests, errors=1: the decode error is not caught; a real red, T40 refused only the NUL byte)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T42 REQ-STK-003.N15 A line `- P2: guests pay by card` is refused as a near point, counted from line 1
  - tier: mid
  - also: new mechanism: NEAR_POINT against POINT_LINE in read_return, the first such line numbered from 1; a silently uncounted point is a must-never of the intent
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N15_a_near_point_with_a_colon_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of finance (1 points) (1 tests, failures=1: the near point '- P2: ...' is left uncounted)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T43 REQ-STK-003.N16 A line `  * p2 guests pay by card` (leading spaces, star, lowercase p) is refused as a near point
  - tier: light
  - also: expect pre-existing after the STK-003 N15 task: NEAR_POINT is tested on the line with leading spaces removed
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N16_a_near_point_with_a_star_and_lowercase_is_refused
  - red: pre-existing (after T42) — NEAR_POINT is tested on the line with its leading spaces removed, so '  * p2 ...' is refused too
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T44 REQ-STK-003.N8 A second, different return under a label already stored is refused, file and front matter unchanged
  - tier: mid
  - also: new mechanism: the stored-label compare in cmd_stakeholders_return: another fingerprint raises the corrected-return-needs-its-own-label error before anything is written
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N8_a_different_return_under_a_stored_label_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of finance (1 points) (1 tests, failures=1: a different return under a stored label overwrites it)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T45 REQ-STK-003.B4 The same file given again is reported as already stored, unchanged, with no file changed
  - tier: mid
  - also: changes existing code: the same fingerprint prints the already-stored line, exit 0, and writes nothing
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_B4_the_same_file_again_is_reported_as_already_stored
  - red: AssertionError: '0001-x: stored the return of finance (1 points)' != '0001-x: the return of finance is already stored, unchanged' (1 tests, failures=1)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T46 REQ-STK-003.N9 No interview file yet: write the interview file first, nothing stored
  - tier: light
  - also: changes existing code: cmd_stakeholders_return refuses when stakeholders/interview.md is not a file, after round_refusal
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N9_no_interview_file_asks_for_it_first
  - red: FileNotFoundError: [Errno 2] No such file or directory: '.../0001-x/stakeholders/returns' (1 tests, errors=1: with no interview file the mkdir crashes)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T47 REQ-STK-003.N11 A return on a change at spec-approved is refused with the status error
  - tier: light
  - also: expect pre-existing after the STK-003 N9 task: round_refusal runs first, without the intent-row test
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N11_a_return_at_spec_approved_is_refused_with_the_status_error
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of finance (1 points) (1 tests, failures=1: a spec-approved change takes a return; a real red, T46 coded only the interview-file check)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T48 REQ-STK-003.N17 A hand-put returns/<label>.md not recorded is refused and never overwritten
  - tier: mid
  - also: changes existing code: a label not recorded whose file exists raises the exists-but-not-recorded error
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N17_a_hand_put_return_file_is_refused_and_never_overwritten
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of finance (1 points) (1 tests, failures=1: a hand-put returns/finance.md is overwritten)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T49 REQ-STK-003.N18 A read-only stakeholders folder: cannot write the return path, nothing stored, front matter unchanged
  - tier: mid
  - also: changes existing code: OSError on the copy raises `cannot write …/returns/<label>.md` and removes a folder this run created (chmod double)
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N18_a_read_only_stakeholders_folder_gives_the_write_error
  - red: PermissionError: [Errno 13] Permission denied: '.../0001-x/stakeholders/returns' (1 tests, errors=1: the mkdir of a read-only folder is not caught)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T50 REQ-STK-003.N19 A read-only main file: cannot write proposal.md, no copy left behind, proposal.md unchanged
  - tier: mid
  - also: new mechanism: os.access(main file, W_OK) checked before anything is written, then write_atomic of the main file with the label appended, an OSError removing the copy and a created folder (FM38)
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_N19_a_read_only_main_file_leaves_no_copy_behind
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of finance (1 points) (1 tests, failures=1: a read-only proposal.md is not checked, the copy is stored)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T51 REQ-STK-004.S1 REQ-STK-004.B3 REQ-STK-004.B4 check accepts a reconciled table (merged, decided, drift), rows in any order with the point written Finance.p1, and two points sharing one drift change
  - tier: strong
  - also: new mechanism: check_stakeholders(project, path, fm, main_secs, err) called in analyze() after check_terms at every status, only when read_returns is not empty; reads the recorded files, the `## Stakeholder input` table (INPUT_HEADER), compares points case-insensitively, accepts merged, `decided: <text>` and `drift: <id>` of an existing change in specs/changes/; scaffolding: StakeholderCheckTests.table() rows; S1, B3 and B4 grouped, one minimal parser satisfies all three
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_S1_B3_B4_a_reconciled_table_passes
  - red: pre-existing (after T29) — once returns can be stored, nothing refuses a reconciled table before T52; M55 shows the case-ignored compare is held by this test
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T52 REQ-STK-004.N1 A stored point with no row: no point may be dropped, no file changed
  - tier: strong
  - also: new mechanism: each stored point with no row is reported last, `stakeholder point <label>.P<n> has no row in ## Stakeholder input: no point may be dropped`
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N1_a_stored_point_with_no_row_is_reported
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: a stored point with no row passes check)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T53 REQ-STK-004.N2 A conflict row is an open conflict error
  - tier: mid
  - also: changes existing code: the `conflict` disposition reports the open-conflict error
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N2_a_conflict_row_is_an_open_conflict
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: a conflict row passes check)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T54 REQ-STK-004.N3 drift: naming a change that does not exist is an error
  - tier: mid
  - also: changes existing code: a drift ID of the NNNN-slug form is looked up among the folders of specs/changes and specs/archive
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N3_a_drift_change_that_does_not_exist_is_reported
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: a drift to 0099-nothing passes check)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T55 REQ-STK-004.N13 drift: naming the change itself is an error
  - tier: light
  - also: changes existing code: the drift ID is compared with the change itself before the lookup
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N13_a_drift_naming_the_change_itself_is_reported
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: a drift naming the change itself passes check)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T56 REQ-STK-004.N4 A row finance.P9 naming no stored point is an error
  - tier: mid
  - also: changes existing code: a row whose point is not among the stored ones reports `row <point> names no point of a stored return`
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N4_a_row_naming_no_stored_point_is_reported
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: a row finance.P9 is ignored)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T57 REQ-STK-004.N5 Two rows for finance.P1 is an error
  - tier: mid
  - also: changes existing code: a point seen twice reports `has two rows`
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N5_two_rows_for_one_point_are_reported
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: a second finance.P1 row is ignored)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T58 REQ-STK-004.N14 A row with an empty Input cell is an error
  - tier: light
  - also: changes existing code: an empty Input cell reports `has no input text`
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N14_a_row_with_no_input_text_is_reported
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: an empty Input cell passes check)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T59 REQ-STK-004.N6 An unknown disposition (maybe) is an error naming the accepted forms
  - tier: mid
  - also: changes existing code: any other disposition, `drift:` with nothing after it included, reports the unknown-disposition error
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N6_an_unknown_disposition_is_reported
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: the disposition maybe passes check)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T60 REQ-STK-004.N7 `decided:` with no decision text is an error
  - tier: light
  - also: changes existing code: `decided:` with nothing after it reports the needs-the-decision error
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N7_decided_with_no_decision_is_reported
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: 'decided:' with no text passes check)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T61 REQ-STK-004.N8 No `## Stakeholder input` section is an error
  - tier: mid
  - also: changes existing code: a recorded return with no section reports the missing-section error
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N8_a_missing_section_is_reported
  - red: AssertionError: "  - missing '## Stakeholder input' section: reconcile the stakeholder returns" not found (1 tests, failures=1: only the three has-no-row errors)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T62 REQ-STK-004.N9 A table header `| Point | Disposition |` is an error
  - tier: light
  - also: changes existing code: the header must be Point, Input, Disposition
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N9_a_table_without_the_header_is_reported
  - red: AssertionError: '  - the Stakeholder input table needs the header | Point | Input | Disposition |' not found (1 tests, failures=1: a headerless table reads as no rows, three has-no-row errors)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T63 REQ-STK-004.N11 A deleted stored return is an error, one error and not one per point
  - tier: strong
  - also: new mechanism: each recorded file is checked present in stakeholders/returns/; the points come only from the files present and unchanged
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N11_a_deleted_return_is_one_error
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: a deleted return is skipped silently)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T64 REQ-STK-004.N12 An edited stored return (a P2 line deleted) fails its fingerprint
  - tier: strong
  - also: new mechanism: the fingerprint of each present file is compared with the record; the LF and trailing-whitespace normalization of text_form keeps a git-rewritten copy valid
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N12_an_edited_return_fails_its_fingerprint
  - red: AssertionError: 0 != 1 : check 0001-x (stage: spec, assurance: internal) (1 tests, failures=1: an edited return is read as it is now)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T65 REQ-STK-004.N10 At spec-approved a missing row is still reported beside the spec lock error
  - tier: mid
  - also: expect pre-existing after the STK-004 N1 task: check_stakeholders runs at every status, after the spec lock in analyze() · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N10_a_missing_row_is_reported_after_the_spec_gate
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T66 REQ-STK-004.S2 A drift change archived to specs/archive/ is still found
  - tier: light
  - also: expect pre-existing after the STK-004 N3 task if the lookup covers both folders; otherwise add specs/archive/
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_S2_an_archived_drift_change_is_found
  - red: pre-existing (after T54) — the drift lookup of T54 searches both specs/changes and specs/archive
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T67 REQ-STK-004.B1 No stakeholders folder and no section: no stakeholder error (unchanged behavior)
  - tier: light
  - also: expect pre-existing: guard, nothing is checked when no return is recorded
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_B1_no_stakeholders_folder_and_no_section_is_not_checked
  - red: pre-existing — with no return recorded check_stakeholders returns before reading anything, and before T52 no check existed
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T68 REQ-STK-004.B2 An interview file written, no return stored, no section: no stakeholder error
  - tier: light
  - also: expect pre-existing: guard, the product owner may move on without any return
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_B2_an_interview_with_no_return_is_not_checked
  - red: pre-existing (after T1) — the interview file records no return, so check_stakeholders returns before reading the section
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T69 REQ-APR-009.N10 After the intent approval, a changed disposition (finance.P2 decided) is the intent lock error naming Stakeholder input
  - tier: strong
  - also: new mechanism: OPTIONAL_LOCKED gains `Stakeholder input`, which intent_hash and spec_hash read from the main file only when the section holds text; INTENT_LOCK_ERROR names `Topics, Terms or Stakeholder input`; LOCK_LINE of the existing tests takes the new text · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderLockTests.test_REQ_APR_009_N10_a_changed_disposition_is_the_intent_lock_error
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T70 REQ-APR-009.N11 After the intent approval, support.P1 changed from drift to merged is the same lock error
  - tier: light
  - also: expect pre-existing after the APR-009 N10 task: the whole table is hashed · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderLockTests.test_REQ_APR_009_N11_a_drift_row_changed_to_merged_is_the_intent_lock_error
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T71 REQ-APR-009.B5 A change whose intent_hash was written by 1.6.0, with no Stakeholder input section, shows no lock error
  - tier: mid
  - also: expect pre-existing after the APR-009 N10 task: a missing section adds nothing to the fingerprint; the 1.6.0 hash function is kept as a copy in the test
  - test: tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B5_a_160_intent_lock_without_stakeholder_input_holds
  - red: pre-existing (after T65) — an absent Stakeholder input section adds nothing to intent_hash, so the 1.6.0 fingerprint still matches
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T72 REQ-APR-009.B3 After approve spec, an edited Scope shows exactly one lock error, the spec lock's with Stakeholder input in its list
  - tier: mid
  - also: changes existing code: the spec lock message in analyze() becomes `(Intent, Defect, Scope, Requirements, Known gaps, Topics, Terms or Stakeholder input)`; the existing assertion takes the new text
  - test: tests/test_sdd.py::IntentLockTests.test_REQ_APR_009_B3_after_approve_spec_an_edited_scope_shows_only_the_spec_lock
  - red: AssertionError: '(Intent, Defect, Scope, Requirements, Known gaps, Topics, Terms or Stakeholder input)' not found in "  - the spec changed since it was approved (... Known gaps, Topics or Terms): ..." (1 tests, failures=1: the spec lock message has the old list)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T73 REQ-PRP-002.S4 A spec-approved change with a reconciled table, then a decision edited: the spec lock error naming Stakeholder input
  - tier: mid
  - also: expect pre-existing after the APR-009 N10 and B3 tasks: spec_hash reads the same constant; written as its own task because the spec lock is a second main mechanism · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderLockTests.test_REQ_PRP_002_S4_an_edited_decision_after_the_spec_gate_is_the_spec_lock_error
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T74 REQ-PRP-002.N2 A planned mini change with a reconciled table, then a row deleted: the spec lock error
  - tier: mid
  - also: expect pre-existing after the PRP-002 S4 task: the mini lock reads the same constant · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderLockTests.test_REQ_PRP_002_N2_a_row_deleted_from_a_planned_mini_is_the_spec_lock_error
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T75 REQ-PRP-002.B3 A spec-approved change whose spec_hash was written by 1.6.0, no Stakeholder input section: no lock error
  - tier: mid
  - also: expect pre-existing: backward compatibility, a missing section adds nothing; the 1.6.0 hash function is kept as a copy in the test
  - test: tests/test_sdd.py::TopicsLockTests.test_REQ_PRP_002_B3_a_160_spec_lock_without_stakeholder_input_holds
  - red: pre-existing (after T65) — an absent Stakeholder input section adds nothing to spec_hash, so the 1.6.0 fingerprint still matches
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T76 REQ-STK-005.N1 approve intent refuses an open conflict: the conflict error, the not-reconciled error, no intent row, proposal.md unchanged
  - tier: mid
  - also: new mechanism: intent_problems(project, path, fm) runs check_stakeholders into a list when returns are recorded, adds those lines and the error `the stakeholder input is not reconciled` last; approve_intent gains the project argument; the REQ-APR-008 tests call approve intent through main(), so they do not see it · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N1_an_open_conflict_refuses_the_intent_approval
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T77 REQ-STK-005.N2 approve intent refuses a stored point with no row
  - tier: light
  - also: expect pre-existing after the STK-005 N1 task · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N2_a_stored_point_with_no_row_refuses_the_intent_approval
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T78 REQ-STK-005.N3 approve intent refuses a missing Stakeholder input section
  - tier: light
  - also: expect pre-existing after the STK-005 N1 task · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N3_a_missing_section_refuses_the_intent_approval
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T79 REQ-APR-008.N9 approve intent refuses a stored return with no ## Stakeholder input section: the not-reconciled refusal of REQ-APR-008
  - tier: light
  - also: expect pre-existing after the STK-005 N1 task: the same refusal, read through REQ-APR-008 · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_APR_008_N9_a_return_with_no_stakeholder_input_section_is_not_reconciled
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T80 REQ-STK-005.N4 approve intent refuses a deleted stored return, printing the missing-return error
  - tier: light
  - also: expect pre-existing after the STK-005 N1 task · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N4_a_deleted_stored_return_refuses_the_intent_approval
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T81 REQ-STK-005.N5 With the interview uncovered too, both line sets print and the not-covered error comes first
  - tier: mid
  - also: expect pre-existing after the STK-005 N1 task if the stakeholder lines are added after the earlier refusals and errors[0] stays the first; otherwise order them · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N5_an_uncovered_interview_gives_the_interview_refusal_first
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T82 REQ-STK-005.B1 approve intent on a reconciled change records one row and locks the table, returns unchanged
  - tier: mid
  - also: expect pre-existing after the APR-009 N10 and STK-005 N1 tasks: guard, the intent hash includes the table · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_B1_a_reconciled_change_is_approved_and_its_table_locked
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T83 REQ-STK-005.B2 approve intent with an interview file and no return stored succeeds
  - tier: light
  - also: expect pre-existing: guard, nothing is checked when no return is recorded · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_B2_an_interview_with_no_return_is_approved
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T84 REQ-STK-005.B3 approve intent with no stakeholders folder succeeds (unchanged behavior)
  - tier: light
  - also: expect pre-existing: guard
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_B3_no_stakeholders_folder_is_approved
  - red: pre-existing — no stakeholders folder, so approve intent is unchanged
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T85 REQ-STK-006.N1 approve spec refuses a change that had an interview and holds no intent row
  - tier: mid
  - also: new mechanism: require_intent_for_round(path, gate) in cmd_approve: stakeholders/interview.md is a file or read_returns is not empty, and no exact "intent" cell, raises `<gate> approval refused: the stakeholder round needs the product owner's intent approval first (sdd approve intent)`, called in the spec branch right after require_intent_for_ultra; no file changed
  - test: tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_N1_a_round_with_no_intent_row_refuses_the_spec_gate
  - red: AssertionError: 0 != 1 : 0001-x: spec approved → spec-approved (the spec is now locked) (1 tests, failures=1: the refusal does not exist yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T86 REQ-STK-006.N2 approve plan on a mini change refuses a round with no intent row
  - tier: mid
  - also: changes existing code: the mini plan branch calls require_intent_for_round
  - test: tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_N2_a_round_with_no_intent_row_refuses_the_mini_plan_gate
  - red: AssertionError: 0 != 1 : 0001-x: plan approved → planned (1 tests, failures=1: the refusal does not exist yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T87 REQ-STK-006.N3 A recorded return refuses the spec gate even when the interview file was deleted
  - tier: mid
  - also: expect pre-existing after the STK-006 N1 task: the test is interview file OR a recorded return
  - test: tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_N3_a_recorded_return_refuses_the_gate_with_the_interview_deleted
  - red: AssertionError: 0 != 1 : 0001-x: spec approved → spec-approved (the spec is now locked) (1 tests, failures=1: the refusal does not exist yet)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T88 REQ-STK-006.N4 approve spec --ultra on that change gives the ultra intent error first
  - tier: light
  - also: expect pre-existing after the STK-006 N1 task: the call stands right after require_intent_for_ultra
  - test: tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_N4_the_ultra_intent_error_comes_first
  - red: pre-existing (after T1) — once the interview file can be written, require_intent_for_ultra already refuses an ultra approval with no intent row, before any later check (REQ-APR-005.N6)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T89 REQ-STK-006.S1 After approve intent, approve spec passes: status spec-approved, Approvals intent then spec
  - tier: light
  - also: expect pre-existing: guard, the exact intent cell lets the gate through · A1 (the round is closed before the intent approval): the Given changed; redo after T102: add `stakeholders close --evidence "…"` to the fixture before `approve intent`, then rerun; expect pre-existing (after T102)
  - test: tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_S1_the_spec_gate_passes_after_the_intent_approval
  - red: AssertionError: ('stakeholders', 'interview') failed (2): (1 tests, failures=1: at the base HEAD, before 0033's code, the round cannot be run nor closed; the A1 Given closes it with T102's command, listed after this task, so (after T102) cannot be replayed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T90 REQ-STK-006.B1 A change with no stakeholders folder and no intent row still passes the spec gate (unchanged behavior)
  - tier: light
  - also: expect pre-existing: guard, nothing is checked without a round
  - test: tests/test_sdd.py::StakeholderGateTests.test_REQ_STK_006_B1_no_round_and_no_intent_row_passes_the_spec_gate
  - red: pre-existing — a change with no round has nothing to refuse at the spec gate
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T93 REQ-APR-008.S1 REQ-APR-008.S2 REQ-APR-008.S3 REQ-APR-008.S4 REQ-APR-008.N1 REQ-APR-008.N2 REQ-APR-008.N3 REQ-APR-008.N4 REQ-APR-008.N5 REQ-APR-008.N6 REQ-APR-008.N7 REQ-APR-008.N8 REQ-APR-008.B1 REQ-APR-008.B2 Guard: the existing REQ-APR-008 scenarios still hold after the stakeholder refusal is added (their tests are the living ones)
  - tier: light
  - also: guard task, no new test: run the existing IntentApproveTests; they call approve intent through main() and must pass unchanged; the REQ-APR-008 text change (the refusal checked after all others) is carried by the new STK-005 tasks above
  - test: tests/test_sdd.py::IntentApproveTests
  - red: pre-existing — guard: the IntentApproveTests scenarios of REQ-APR-008 pass before and after the stakeholder refusal (12 tests)
  - green: 12 passed, 0 failed, 0 errors, 0 skipped (12 tests)

- [x] T94 REQ-APR-009.S1 REQ-APR-009.S2 REQ-APR-009.S3 REQ-APR-009.N1 REQ-APR-009.N2 REQ-APR-009.N3 REQ-APR-009.N4 REQ-APR-009.N5 REQ-APR-009.N6 REQ-APR-009.N7 REQ-APR-009.N8 REQ-APR-009.N9 REQ-APR-009.B1 REQ-APR-009.B2 REQ-APR-009.B4 Guard: the existing REQ-APR-009 scenarios still hold with the new lock constant and message (their tests are the living ones)
  - tier: light
  - also: guard task, no new test: run the existing IntentLockTests; their LOCK_LINE takes the new text in the APR-009 N10 task
  - test: tests/test_sdd.py::IntentLockTests
  - red: pre-existing (after T72) — guard: the IntentLockTests scenarios of REQ-APR-009 pass with the new lock constant and message once T69, T71 and T72 put their tests and texts in the class (17 tests)
  - green: 17 passed, 0 failed, 0 errors, 0 skipped (17 tests)

- [x] T95 REQ-PRP-002.S1 REQ-PRP-002.S2 REQ-PRP-002.S3 REQ-PRP-002.N1 REQ-PRP-002.B1 REQ-PRP-002.B2 Guard: the existing REQ-PRP-002 scenarios still hold with the new constant (their tests are the living ones). Last scenario task
  - tier: light
  - also: guard task, no new test; release and method text, verified by review (project rule 1, no test): method/stakeholders.md (the round: when, the file, returns, reconciliation, no reply, updated intent, the cut-off since A1), templates/stakeholder-interview.md, the pointers of design.md Method changes (propose.md step 6, interview.md stakeholders topic, SKILL.md phase row and paragraph, format.md, ultra.md, approve.md, amend.md line 17), README (status 1.7.0, roadmap row 0033, counts), RELEASE_NOTES.md 1.7.0 (Behavior entries REQ-STK-001 to 006, REQ-APR-008, REQ-APR-009, REQ-PRP-002, and the method entries), SKILL.md metadata.version 1.7.0
  - test: tests/test_sdd.py::TopicsLockTests
  - red: pre-existing (after T75) — guard: the TopicsLockTests scenarios of REQ-PRP-002 pass with the new constant once T69 and T75 put their texts and test in the class (6 tests)
  - green: 6 passed, 0 failed, 0 errors, 0 skipped (6 tests)

- [x] T96 REQ-STK-001.S2 Gap (Verifier F1): no test names REQ-STK-001.S2; its assertions sit in test_REQ_STK_001_S1_S2_… without the scenario ID, so `SDD check --stage verify` errors
  - tier: light
  - also: label the S2 part with `with self.subTest("REQ-STK-001.S2")` (the convention of test_REQ_APR_008_S1_S2_S4_…), or split it into its own test named test_REQ_STK_001_S2_…; no code change
  - test: tests/test_sdd.py::StakeholderInterviewTests.test_REQ_STK_001_S1_S2_stakeholders_interview_writes_the_file_and_leaves_the_change
  - red: pre-existing (after T1) — only the labels were added
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T97 REQ-STK-002.B3 Gap (Verifier F1): no test names REQ-STK-002.B3; its case sits in test_REQ_STK_002_B1_B3_harmless_words_pass without the scenario ID
  - tier: light
  - also: label the second loop case with `self.subTest("REQ-STK-002.B3")` (and the first with REQ-STK-002.B1), or split the test; no code change
  - test: tests/test_sdd.py::StakeholderPrivateTests.test_REQ_STK_002_B1_B3_harmless_words_pass
  - red: pre-existing (after T19) — only the labels were added
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T98 REQ-STK-003.B1 REQ-STK-003.B3 Gap (Verifier F1): no test names REQ-STK-003.B1 or REQ-STK-003.B3; their case sits in test_REQ_STK_003_S1_B1_B3_… without the scenario IDs
  - tier: light
  - also: label the 40-character, one-point part with `self.subTest("REQ-STK-003.B1 REQ-STK-003.B3")`, or split it into a test named for both; no code change
  - test: tests/test_sdd.py::StakeholderReturnTests.test_REQ_STK_003_S1_B1_B3_a_return_is_stored_byte_for_byte_with_its_fingerprint
  - red: pre-existing (after T29) — only the labels were added
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T99 REQ-STK-004.B3 REQ-STK-004.B4 Gap (Verifier F1): no test names REQ-STK-004.B3 or REQ-STK-004.B4; their cases sit in test_REQ_STK_004_S1_B3_B4_… without the scenario IDs
  - tier: light
  - also: label the B3 and B4 parts with `self.subTest("REQ-STK-004.B3")` and `self.subTest("REQ-STK-004.B4")`, or split them; no code change. Done when `SDD check --stage verify` reports no "no test names this scenario" error (T96-T99)
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_S1_B3_B4_a_reconciled_table_passes
  - red: pre-existing (after T51) — only the labels were added
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T100 REQ-STK-004.S1 REQ-STK-004.B2 REQ-STK-005.B2 REQ-STK-006.N4 REQ-STK-006.S1 REQ-APR-009.S1 REQ-PRP-002.S1 Gap (Verifier F2): `SDD replay --base HEAD` reports 7 mismatches: T51, T68, T83, T88, T89, T94 and T95 claim `pre-existing` with no `(after T<n>)`, but their tests fail at the base (the `stakeholders` command does not exist there, and IntentLockTests and TopicsLockTests now hold the new B5, B3 and lock-line tests)
  - tier: light
  - also: evidence only, no code or test change: rewrite each of those red lines as `red: pre-existing (after T<n>) — <reason>` naming the earliest task whose code the test needs (the stakeholders command and its returns for T51, T68, T83, T88, T89; the new lock texts for T94 and T95), then rerun `SDD replay --base HEAD` until it reports 0 mismatch; this task's own test is the replay run
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_S1_B3_B4_a_reconciled_table_passes
  - red: pre-existing (after T29) — evidence only: seven red lines rewritten with (after T<n>), replay --base HEAD then reported 99 confirmed, 0 mismatch
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T101 REQ-STK-004.N12 Gap (Verifier F6): the `except (UnicodeDecodeError, SddError)` branch of check_stakeholders is untested and has no mutation: a stored return overwritten with bytes that are not UTF-8 must give "the return of <label> changed since it was stored: a stored return is kept as given", not a traceback
  - tier: light
  - also: add a case to the N12 test (or a second N12 test): after a reconciled finance return, overwrite returns/finance.md with b"\xe9\n", run check, assert exit 1, that error line, no traceback and no file changed; add a Mutations entry that deletes `UnicodeDecodeError, ` from that except clause, caught by this test
  - test: tests/test_sdd.py::StakeholderCheckTests.test_REQ_STK_004_N12_a_stored_return_no_longer_utf8_fails_its_fingerprint
  - red: pre-existing (after T64) — the except clause of check_stakeholders already turns a UnicodeDecodeError into the changed error; M89 (clause removed) gives errors=1, a traceback
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T102 REQ-STK-007.S1 REQ-STK-007.B1 stakeholders close records a "returns closed" Approvals row with the evidence and prints the count (one return stored; no return stored)
  - tier: mid
  - also: new subcommand `close` (`--evidence`) on the `stakeholders` parser, cmd_stakeholders_close with append_approval, round_closed(path) (exact `returns closed` cell); new class StakeholderCloseTests(StakeholderBase); S1 and B1 grouped, one minimal code serves both counts; front matter and returns byte-for-byte unchanged
  - test: tests/test_sdd.py::StakeholderCloseTests.test_REQ_STK_007_S1_B1_close_records_the_returns_closed_row
  - red: AssertionError: 2 != 0 : usage: sdd.py stakeholders [-h] {interview,return} ... (1 tests, failures=1: no close subcommand)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T103 REQ-STK-007.N1 An empty --evidence is refused before anything else, no "returns closed" row
  - tier: light
  - test: tests/test_sdd.py::StakeholderCloseTests.test_REQ_STK_007_N1_an_empty_evidence_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: stakeholder round closed (0 returns stored): no further return is taken (1 tests, failures=1: an empty evidence is recorded)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T104 REQ-STK-007.N2 No interview file: the no-round error of REQ-STK-003.N9, no row
  - tier: light
  - test: tests/test_sdd.py::StakeholderCloseTests.test_REQ_STK_007_N2_no_interview_file_is_no_round
  - red: AssertionError: 0 != 1 : 0001-x: stakeholder round closed (0 returns stored): no further return is taken (1 tests, failures=1: a close with no round is recorded)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T105 REQ-STK-007.N3 A change at spec-approved with an interview file: the status error of REQ-STK-001, no row, status unchanged
  - tier: light
  - test: tests/test_sdd.py::StakeholderCloseTests.test_REQ_STK_007_N3_a_change_at_spec_approved_gets_the_status_error
  - red: AssertionError: 0 != 1 : 0001-x: stakeholder round closed (0 returns stored): no further return is taken (1 tests, failures=1: a spec-approved change is closed)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T106 REQ-STK-007.S2 A second close is "already closed, unchanged", exit 0, still one row with the first evidence
  - tier: light
  - test: tests/test_sdd.py::StakeholderCloseTests.test_REQ_STK_007_S2_a_second_close_is_already_closed_unchanged
  - red: AssertionError: '0001-x: stakeholder round closed (0 returns store[26 chars]aken' != '0001-x: the stakeholder round is already closed, unchanged' (1 tests, failures=1: a second close adds a row)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T107 REQ-STK-003.N20 After the close, a new return is refused with the closed error, nothing stored, stakeholder_returns unchanged
  - tier: mid
  - also: round_closed checked in cmd_stakeholders_return after the interview-file check and before the file is read; delete test_REQ_STK_003_S3_… and test_REQ_APR_009_S4_… (their scenarios were removed by A1)
  - test: tests/test_sdd.py::StakeholderCloseTests.test_REQ_STK_003_N20_a_return_after_the_close_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: stored the return of support (1 points) (1 tests, failures=1: a return after the close is stored)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T108 REQ-STK-003.N21 After the close, the identical stored file is refused too, not "already stored, unchanged"
  - tier: light
  - test: tests/test_sdd.py::StakeholderCloseTests.test_REQ_STK_003_N21_the_identical_stored_file_after_the_close_is_refused
  - red: pre-existing (after T107) — the closed check of T107 stands before the return file is read, so the identical stored file gets the closed error too
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T109 REQ-STK-001.N11 After the close, stakeholders interview is refused and interview.md is byte-for-byte unchanged
  - tier: light
  - also: round_closed checked right after round_refusal in cmd_stakeholders_interview
  - test: tests/test_sdd.py::StakeholderCloseTests.test_REQ_STK_001_N11_the_interview_after_the_close_is_refused
  - red: AssertionError: 0 != 1 : 0001-x: wrote specs/changes/0001-x/stakeholders/interview.md: send it to each stakeholder (1 tests, failures=1: the interview file is written again after the close)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T110 REQ-STK-005.N6 approve intent refuses an open round (interview file, no return, no close): the open-round error, no intent row
  - tier: mid
  - also: intent_problems adds the open-round error after the REQ-APR-008 checks when the change had a round (one had_round helper shared with require_intent_for_round) and round_closed is false
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N6_an_open_round_refuses_the_intent_approval
  - red: AssertionError: 0 != 1 : 0001-x: intent approved; the intent is locked (status stays 'draft') (1 tests, failures=1: an open round is approved)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T111 REQ-STK-005.N7 An open round with an open conflict: only the open-round error, no stakeholder point line printed
  - tier: light
  - also: the reconciliation check is skipped while the round is open
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N7_an_open_round_is_refused_before_the_reconciliation
  - red: AssertionError: Lists differ: ['stakeholder point finance.P2 is an open [57 chars]n>)'] != [] (1 tests, failures=1: the reconciliation lines print while the round is open)
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

- [x] T112 REQ-STK-005.N8 An open round with an uncovered interview: the topic line and the REQ-APR-008 not-covered error come first. Last A1 task
  - tier: light
  - also: method text verified by review (project rule 1, no test): method/stakeholders.md "The cut-off" (wait after sending, close with the product owner's words, then reconcile; a later file refused, its content only a new draft) replacing "Late returns", and its pointers in amend.md, ultra.md "Pauses", approve.md, propose.md, format.md, overview.md and SKILL.md; release figures are the Verifier's
  - test: tests/test_sdd.py::StakeholderIntentTests.test_REQ_STK_005_N8_an_uncovered_interview_comes_before_the_open_round
  - red: pre-existing (after T110) — T110 appends the open-round error after every REQ-APR-008 error, so the not-covered refusal comes first
  - green: 1 passed, 0 failed, 0 errors, 0 skipped (1 tests)

## Mutations

<!-- Changed existing rules (stable code, matching once in sdd.py). New rules (the stakeholders subcommands and round_refusal, the interview refusals and their order, private_findings and each finding kind, read_return and each return refusal, the NEAR_POINT test, the fingerprint compare, the stored-label compare, the writable check, check_stakeholders and each of its errors, the intent refusal, require_intent_for_round, the Stakeholder input entry of OPTIONAL_LOCKED) have no code yet: the Implementer adds one entry each once its task is green. A1: the same holds for the close command and each of its refusals, round_closed in return and interview, and the open-round refusal of approve intent; if the stakeholder block of intent_problems moves, M79-M82 take its new find text. -->
- M1 REQ-APR-008.S1 skill/sdd/scripts/sdd.py
  - find: `    append_approval(path, "intent", evidence)`
  - replace: `    pass`
- M2 REQ-APR-008.N7 skill/sdd/scripts/sdd.py
  - find: `    if "intent" in approvals(text):`
  - replace: `    if False:`
- M3 REQ-APR-008.N6 skill/sdd/scripts/sdd.py
  - find: `    if status not in UNLOCKED_STATUSES:`
  - replace: `    if False:`
- M4 REQ-APR-008.N4 skill/sdd/scripts/sdd.py
  - find: `    if not secs.get("Intent", "").strip():`
  - replace: `    if False:`
- M5 REQ-APR-008.N8 skill/sdd/scripts/sdd.py
  - find: `    if not secs.get("Scope", "").strip():`
  - replace: `    if False:`
- M6 REQ-APR-008.N3 skill/sdd/scripts/sdd.py
  - find: `    if open_questions:`
  - replace: `    if False:`
- M7 REQ-APR-008.N2 skill/sdd/scripts/sdd.py
  - find: `        if found:`
  - replace: `        if False:`
- M8 REQ-APR-008.N5 skill/sdd/scripts/sdd.py
  - find: `        if empty:`
  - replace: `        if False:`
- M9 REQ-APR-009.N1 skill/sdd/scripts/sdd.py
  - find: `and intent_hash(path.read_text()) != fm["intent_hash"]):`
  - replace: `and False):`
- M10 REQ-APR-009.N6 skill/sdd/scripts/sdd.py
  - find: `    if read_front_matter(text).get("intent_hash") == current:`
  - replace: `    if False:`
- M11 REQ-APR-009.N5 skill/sdd/scripts/sdd.py
  - find: `    if not amendment_logged(change_text(path)):`
  - replace: `    if False:`
- M12 REQ-APR-009.B1 skill/sdd/scripts/sdd.py
  - find: `!= "root cause"]`
  - replace: `!= "never"]`
- M13 REQ-APR-009.N7 skill/sdd/scripts/sdd.py
  - find: `    if status not in AMENDABLE:`
  - replace: `    if False:`
- M14 REQ-STK-001.S1 skill/sdd/scripts/sdd.py
  - find: `        write_atomic(folder / "interview.md", interview_text(change_id, parts))`
  - replace: `        pass`
- M15 REQ-STK-001.S1 skill/sdd/scripts/sdd.py
  - find: `    if parts["Terms"]:`
  - replace: `    if False:`
- M16 REQ-STK-001.N3 skill/sdd/scripts/sdd.py
  - find: `    if intent_row and "intent" in approvals(path.read_text()):`
  - replace: `    if False:`
- M17 REQ-STK-001.N5 skill/sdd/scripts/sdd.py
  - find: `    if fm.get("type") not in ("feature", "hardening"):`
  - replace: `    if False:`
- M18 REQ-STK-001.N1 skill/sdd/scripts/sdd.py
  - find: `        if not parts[name]:`
  - replace: `        if False:`
- M19 REQ-STK-001.N7 skill/sdd/scripts/sdd.py
  - find: `    if uncovered:`
  - replace: `    if False:`
- M20 REQ-STK-002.N1 skill/sdd/scripts/sdd.py
  - find: `    if word.startswith("/") and len([part for part in word.split("/") if part]) >= 2:`
  - replace: `    if False:`
- M21 REQ-STK-002.N1 skill/sdd/scripts/sdd.py
  - find: `    if private:`
  - replace: `    if False:`
- M22 REQ-STK-002.N8 skill/sdd/scripts/sdd.py
  - find: `    word = word.lstrip(LEADING_MARKS).rstrip(TRAILING_MARKS)`
  - replace: `    word = word`
- M23 REQ-STK-002.N2 skill/sdd/scripts/sdd.py
  - find: `    if word.startswith("~/"):`
  - replace: `    if False:`
- M24 REQ-STK-002.N3 skill/sdd/scripts/sdd.py
  - find: `    if re.match(r"[A-Za-z]:\\", word):`
  - replace: `    if False:`
- M25 REQ-STK-002.N4 skill/sdd/scripts/sdd.py
  - find: `    if address:`
  - replace: `    if False:`
- M26 REQ-STK-002.N5 skill/sdd/scripts/sdd.py
  - find: `        if fence is None and match:`
  - replace: `        if False:`
- M27 REQ-STK-001.N6 skill/sdd/scripts/sdd.py
  - find: `        raise SddError(f"cannot write specs/changes/{change_id}/{STAKEHOLDERS}/interview.md")`
  - replace: `        raise`
- M28 REQ-STK-001.B1 skill/sdd/scripts/sdd.py
  - find: `if row[0].lower() != STAKEHOLDERS],`
  - replace: `if True],`
- M29 REQ-STK-003.S1 skill/sdd/scripts/sdd.py
  - find: `        write_atomic(folder / f"{label}.md", data)`
  - replace: `        write_atomic(folder / f"{label}.md", data + b"\n")`
- M30 REQ-STK-003.S1 skill/sdd/scripts/sdd.py
  - find: `        write_atomic(path, set_front_matter(path.read_text(), RETURNS_KEY, value))`
  - replace: `        pass`
- M31 REQ-STK-003.S1 skill/sdd/scripts/sdd.py
  - find: `    return "\n".join(line.rstrip() for line in text.split("\n"))`
  - replace: `    return text`
- M32 REQ-STK-003.B3 skill/sdd/scripts/sdd.py
  - find: `    points = [match.group(1) for match in map(POINT_LINE.match, lines) if match]`
  - replace: `    points = [match.group(1) for match in map(POINT_LINE.match, lines) if match][:1]`
- M33 REQ-STK-003.S2 skill/sdd/scripts/sdd.py
  - find: `    record = {**stored, label: fingerprint(data)}`
  - replace: `    record = {label: fingerprint(data)}`
- M34 REQ-STK-003.N1 skill/sdd/scripts/sdd.py
  - find: `        raise SddError(f"cannot read {args.file}")`
  - replace: `        raise`
- M35 REQ-STK-003.N2 skill/sdd/scripts/sdd.py
  - find: `    if values["Change:"] != change_id:`
  - replace: `    if False:`
- M36 REQ-STK-003.N13 skill/sdd/scripts/sdd.py
  - find: `    if values["Change:"] is None:`
  - replace: `    if False:`
- M37 REQ-STK-003.N3 skill/sdd/scripts/sdd.py
  - find: `    if values["Stakeholder:"] is None:`
  - replace: `    if False:`
- M38 REQ-STK-003.N4 skill/sdd/scripts/sdd.py
  - find: `    if not LABEL.match(values["Stakeholder:"]):`
  - replace: `    if False:`
- M39 REQ-STK-003.B2 skill/sdd/scripts/sdd.py
  - find: `LABEL = re.compile(r"^[a-z0-9-]{1,40}$")`
  - replace: `LABEL = re.compile(r"^[a-z0-9-]{1,41}$")`
- M40 REQ-STK-003.N5 skill/sdd/scripts/sdd.py
  - find: `    if not points:`
  - replace: `    if False:`
- M41 REQ-STK-003.N6 skill/sdd/scripts/sdd.py
  - find: `        if point in points[:number]:`
  - replace: `        if False:`
- M42 REQ-STK-003.N7 skill/sdd/scripts/sdd.py
  - find: `    if b"\0" in data:`
  - replace: `    if False:`
- M43 REQ-STK-003.N14 skill/sdd/scripts/sdd.py
  - find: `    except UnicodeDecodeError:`
  - replace: `    except ZeroDivisionError:`
- M44 REQ-STK-003.N15 skill/sdd/scripts/sdd.py
  - find: `        if NEAR_POINT.match(line.lstrip(" ")) and not POINT_LINE.match(line):`
  - replace: `        if False:`
- M45 REQ-STK-003.N16 skill/sdd/scripts/sdd.py
  - find: `        if NEAR_POINT.match(line.lstrip(" ")) and not POINT_LINE.match(line):`
  - replace: `        if NEAR_POINT.match(line) and not POINT_LINE.match(line):`
- M46 REQ-STK-003.N8 skill/sdd/scripts/sdd.py
  - find: `    if label in stored and stored[label] != fingerprint(data):`
  - replace: `    if False:`
- M47 REQ-STK-003.B4 skill/sdd/scripts/sdd.py
  - find: `    if label in stored:`
  - replace: `    if False:`
- M48 REQ-STK-003.N9 skill/sdd/scripts/sdd.py
  - find: `    if not (path.parent / STAKEHOLDERS / "interview.md").is_file():`
  - replace: `    if False:`
- M49 REQ-STK-003.N11 skill/sdd/scripts/sdd.py
  - find: `    round_refusal(path, read_front_matter(path.read_text()), intent_row=False)`
  - replace: `    pass`
- M50 REQ-STK-003.N17 skill/sdd/scripts/sdd.py
  - find: `    if (folder / f"{label}.md").exists():`
  - replace: `    if False:`
- M51 REQ-STK-003.N18 skill/sdd/scripts/sdd.py
  - find: `        raise SddError(f"cannot write specs/changes/{change_id}/{STAKEHOLDERS}/returns/{label}.md")`
  - replace: `        raise`
- M52 REQ-STK-003.N19 skill/sdd/scripts/sdd.py
  - find: `    if not os.access(path, os.W_OK):`
  - replace: `    if False:`
- M53 REQ-STK-003.N19 skill/sdd/scripts/sdd.py
  - find: `        (folder / f"{label}.md").unlink(missing_ok=True)`
  - replace: `        pass`
- M54 REQ-STK-003.N19 skill/sdd/scripts/sdd.py
  - find: `        if created and not any(folder.iterdir()):`
  - replace: `        if False:`
- M55 REQ-STK-004.B3 skill/sdd/scripts/sdd.py
  - find: `            points[f"{label}.{point}".lower()] = f"{label}.{point}"`
  - replace: `            points[f"{label}.{point}"] = f"{label}.{point}"`
- M56 REQ-STK-004.N1 skill/sdd/scripts/sdd.py
  - find: `        if key not in seen:`
  - replace: `        if False:`
- M57 REQ-STK-004.N1 skill/sdd/scripts/sdd.py
  - find: `    check_stakeholders(project, path, fm, main_secs, err)`
  - replace: `    pass`
- M58 REQ-STK-004.N2 skill/sdd/scripts/sdd.py
  - find: `        if keyword == "conflict":`
  - replace: `        if False:`
- M59 REQ-STK-004.N3 skill/sdd/scripts/sdd.py
  - find: `            if not (re.match(r"^\d{4}-", rest) and SLUG.match(rest[5:]) and any(f.is_dir() for f in folders)):`
  - replace: `            if False:`
- M60 REQ-STK-004.N13 skill/sdd/scripts/sdd.py
  - find: `        elif keyword == "drift:" and rest == path.parent.name:`
  - replace: `        elif False:`
- M61 REQ-STK-004.N4 skill/sdd/scripts/sdd.py
  - find: `        if point.lower() not in points:`
  - replace: `        if False:`
- M62 REQ-STK-004.N5 skill/sdd/scripts/sdd.py
  - find: `        if point.lower() in seen:`
  - replace: `        if False:`
- M63 REQ-STK-004.N14 skill/sdd/scripts/sdd.py
  - find: `        if not text.strip():`
  - replace: `        if False:`
- M64 REQ-STK-004.N6 skill/sdd/scripts/sdd.py
  - find: `        elif keyword not in ("merged", "decided:"):`
  - replace: `        elif False:`
- M65 REQ-STK-004.N6 skill/sdd/scripts/sdd.py
  - find: `        elif keyword == "drift:" and rest:`
  - replace: `        elif keyword == "drift:":`
- M66 REQ-STK-004.N7 skill/sdd/scripts/sdd.py
  - find: `        elif keyword == "decided:" and not rest:`
  - replace: `        elif False:`
- M67 REQ-STK-004.N8 skill/sdd/scripts/sdd.py
  - find: `    if "Stakeholder input" not in main_secs:`
  - replace: `    if False:`
- M68 REQ-STK-004.N9 skill/sdd/scripts/sdd.py
  - find: `        return err("the Stakeholder input table needs the header | " + " | ".join(INPUT_HEADER) + " |")`
  - replace: `        rows = []`
- M69 REQ-STK-004.N11 skill/sdd/scripts/sdd.py
  - find: `        if not stored.is_file():`
  - replace: `        if False:`
- M70 REQ-STK-004.N12 skill/sdd/scripts/sdd.py
  - find: `            same = fingerprint(data) == recorded`
  - replace: `            same = True`
- M71 REQ-STK-004.N12 skill/sdd/scripts/sdd.py
  - find: `        if point.partition(".")[0].lower() in broken:  # its return has its own error`
  - replace: `        if False:`
- M72 REQ-STK-004.N10 skill/sdd/scripts/sdd.py
  - find: `OPTIONAL_LOCKED = ("Topics", "Terms", "Stakeholder input")  # REQ-PRP-002: locked from the main file when they hold text`
  - replace: `OPTIONAL_LOCKED = ("Topics", "Terms")`
- M73 REQ-STK-004.S2 skill/sdd/scripts/sdd.py
  - find: `            folders = (project.changes / rest, project.archive / rest)`
  - replace: `            folders = (project.changes / rest,)`
- M74 REQ-STK-004.B1 skill/sdd/scripts/sdd.py
  - find: `    if not returns:`
  - replace: `    if False:`
- M75 REQ-APR-009.N10 skill/sdd/scripts/sdd.py
  - find: `    named = [(name, secs) for name in INTENT_SECTIONS] + [(name, main_secs) for name in OPTIONAL_LOCKED]`
  - replace: `    named = [(name, secs) for name in INTENT_SECTIONS] + [(name, main_secs) for name in OPTIONAL_LOCKED[:2]]`
- M76 REQ-APR-009.N10 skill/sdd/scripts/sdd.py
  - find: `INTENT_LOCK_ERROR = (f"{LOCK_ERROR} (the approved intent: Intent, Defect, Scope, Topics, Terms or Stakeholder input): "`
  - replace: `INTENT_LOCK_ERROR = (f"{LOCK_ERROR} (the approved intent: Intent, Defect, Scope, Topics or Terms): "`
- M77 REQ-PRP-002.S4 skill/sdd/scripts/sdd.py
  - find: `    named = [(name, secs) for name in LOCKED_SECTIONS] + [(name, main_secs) for name in OPTIONAL_LOCKED]`
  - replace: `    named = [(name, secs) for name in LOCKED_SECTIONS] + [(name, main_secs) for name in OPTIONAL_LOCKED[:2]]`
- M78 REQ-APR-009.B3 skill/sdd/scripts/sdd.py
  - find: `        err(f"{LOCK_ERROR} (Intent, Defect, Scope, Requirements, Known gaps, Topics, Terms or Stakeholder input): "`
  - replace: `        err(f"{LOCK_ERROR} (Intent, Defect, Scope, Requirements, Known gaps, Topics or Terms): "`
- M79 REQ-STK-005.N1 skill/sdd/scripts/sdd.py
  - find: `    elif read_returns(fm):  # REQ-STK-005: the stakeholder input is reconciled, checked after every other refusal`
  - replace: `    elif False:  # REQ-STK-005: the stakeholder input is reconciled, checked after every other refusal`
- M80 REQ-STK-005.N1 skill/sdd/scripts/sdd.py
  - find: `            errors.append("the stakeholder input is not reconciled")`
  - replace: `            pass`
- M81 REQ-STK-005.N5 skill/sdd/scripts/sdd.py
  - find: `            lines.extend(unreconciled)`
  - replace: `            pass`
- M82 REQ-STK-005.N4 skill/sdd/scripts/sdd.py
  - find: `        check_stakeholders(project, path, fm, sections(blank_fences(strip_comments(whole))), unreconciled.append)`
  - replace: `        pass`
- M83 REQ-STK-006.N1 skill/sdd/scripts/sdd.py
  - find: `        require_intent_for_round(path, "spec")`
  - replace: `        pass`
- M84 REQ-STK-006.N2 skill/sdd/scripts/sdd.py
  - find: `            require_intent_for_round(path, "plan")`
  - replace: `            pass`
- M85 REQ-STK-006.N1 skill/sdd/scripts/sdd.py
  - find: `    if had_round(path) and "intent" not in [row.strip() for row in approvals(path.read_text())]:`
  - replace: `    if False:`
- M86 REQ-STK-006.N3 skill/sdd/scripts/sdd.py
  - find: `    return (folder / "interview.md").is_file() or bool(read_returns(read_front_matter(path.read_text())))`
  - replace: `    return (folder / "interview.md").is_file()`
- M87 REQ-STK-006.N1 skill/sdd/scripts/sdd.py
  - find: `    return (folder / "interview.md").is_file() or bool(read_returns(read_front_matter(path.read_text())))`
  - replace: `    return bool(read_returns(read_front_matter(path.read_text())))`
- M88 REQ-STK-006.S1 skill/sdd/scripts/sdd.py
  - find: `    if had_round(path) and "intent" not in [row.strip() for row in approvals(path.read_text())]:`
  - replace: `    if had_round(path):`
- M89 REQ-STK-004.N12 skill/sdd/scripts/sdd.py
  - find: `        except (UnicodeDecodeError, SddError):`
  - replace: `        except (SddError):`
- M90 REQ-STK-007.S1 skill/sdd/scripts/sdd.py
  - find: `    append_approval(path, "returns closed", evidence)`
  - replace: `    pass`
- M91 REQ-STK-007.N1 skill/sdd/scripts/sdd.py
  - find: `    if not evidence:  # REQ-STK-007.N1: before anything else`
  - replace: `    if False:`
- M92 REQ-STK-007.N2 skill/sdd/scripts/sdd.py
  - find: `    if not interview.is_file():  # REQ-STK-007.N2`
  - replace: `    if False:`
- M93 REQ-STK-007.N3 skill/sdd/scripts/sdd.py
  - find: `    round_refusal(path, fm, intent_row=False)  # REQ-STK-007.N3: the status, then the type`
  - replace: `    pass`
- M94 REQ-STK-007.S2 skill/sdd/scripts/sdd.py
  - find: `    if round_closed(path):  # REQ-STK-007.S2: the first close stays the cut-off`
  - replace: `    if False:`
- M95 REQ-STK-007.S2 skill/sdd/scripts/sdd.py
  - find: `    return "returns closed" in approvals(path.read_text())`
  - replace: `    return "returns closed " in approvals(path.read_text())`
- M96 REQ-STK-003.N20 skill/sdd/scripts/sdd.py
  - find: `    if round_closed(path):  # REQ-STK-003.N20, N21: before the file is read, so no file is taken`
  - replace: `    if False:`
- M97 REQ-STK-003.N21 skill/sdd/scripts/sdd.py
  - find: `    if round_closed(path):  # REQ-STK-003.N20, N21: before the file is read, so no file is taken`
  - replace: `    if round_closed(path) and Path(args.file).read_bytes() not in [f.read_bytes() for f in (path.parent / STAKEHOLDERS / "returns").glob("*.md")]:`
- M98 REQ-STK-001.N11 skill/sdd/scripts/sdd.py
  - find: `    if round_closed(path):  # REQ-STK-001.N11`
  - replace: `    if False:`
- M99 REQ-STK-005.N6 skill/sdd/scripts/sdd.py
  - find: `    if had_round(path) and not round_closed(path):  # REQ-STK-005.N6: after every REQ-APR-008 refusal`
  - replace: `    if False:`
- M100 REQ-STK-005.B2 skill/sdd/scripts/sdd.py
  - find: `    if had_round(path) and not round_closed(path):  # REQ-STK-005.N6: after every REQ-APR-008 refusal`
  - replace: `    if had_round(path):`
- M101 REQ-STK-005.N7 skill/sdd/scripts/sdd.py
  - find: `    elif read_returns(fm):  # REQ-STK-005: the stakeholder input is reconciled, checked after every other refusal`
  - replace: `    if read_returns(fm):`
- M102 REQ-STK-005.N8 skill/sdd/scripts/sdd.py
  - find: `        errors.append("the stakeholder round is still open: when the product owner says every return is in, "`
  - replace: `        errors.insert(0, "the stakeholder round is still open: when the product owner says every return is in, "`
