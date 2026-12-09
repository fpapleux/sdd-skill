> Mini change: short design notes, with no failure modes or contracts.

## Design notes
<!-- Planner: just enough "how" for a small change: modules touched, approach,
test strategy. Keep the test command line; "Test one" runs a single test
for sdd replay and sdd mutate, e.g. `python3 -m unittest {name}`. "Test
component" runs the tests of one capability at a checkpoint; `{prefix}` stands
for its requirement prefix, e.g. `python3 -m unittest -k REQ_{prefix}_`. "Test
report" is the JUnit XML file the runner writes, git-ignored, e.g.
`build/junit.xml`. -->
- Test command:
- Test one:
- Test component:
- Test report:
