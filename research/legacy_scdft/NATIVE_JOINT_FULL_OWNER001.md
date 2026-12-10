# Complete native joint sweep owner001 — source, no launch

The accepted v4 executable and complete-output reader previously had no material
owner joining their provenance. A successful build cannot establish that a later
material run used the same scientific state or actually completed. In simple
terms, having a checked calculator and a checked answer reader still leaves the
question of which calculation was run.

`temperature_native_joint_full.py` closes that ownership gap. It reconstructs the
accepted v4 build, original native pilot and joint saved-data benchmark closures;
rejects conflicting identities; binds the frozen state, C/U/Q, native input,
weights and reference controls; and stages a fresh root with v4 complete coverage.
Acceptance checks the immutable staged controls and inputs, the terminal scoped
guard receipt, complete console and watcher, then invokes the complete reader.
The old pilot owners remain unchanged. Reusing their exact context reconstruction
avoids introducing a second interpretation of the accepted scientific inputs.

A 1500-second whole-guard reservation is mandatory before any parent IO or root
creation. This is a reservation ceiling, not a runtime prediction or permission
to increase the campaign cap. At the actual new-native ledger total
36004.44660149794s and cap36500s, only495.5533985020593s remain: staging is rejected.
Any future increase needs the prospective scientific-value/cost decision already
required by campaign policy, including scalable outward certification processing.
No full material run, staging root, cap increase or native guard was made here.

Saved-parent preflight on the actual accepted artifacts passed:3662 pinned
identities, counts66867/67940,41.64817679207772s wall,68812800B process peak RSS
(macOS ru_maxrss, about65.63MiB). This is unguarded saved-data validation overhead,
separate from native ledger time; it does not forecast the full-run memory peak.
Only one owned check ran at a time. Brave/Docker/OrbStack were untouched.

Three owner regression tests cover whole-budget admission before parent IO,
conflicting identities, fresh staging, successful terminal binding and rejection
of stale controls, partial console coverage, nonterminal watchers, failed/expired
receipts and excess RSS. They use isolated provenance fixtures; the separate
complete-reader tests exercise native numerical output. Focused tests:3PASS
0.014s. The previous reader's publicCI46339964022 completedSUCCESS.

This source does not establish an outward full-space norm, a conditioned gap
error, current-functional validity, physical response or the scientific target.

Final local gate: `python3.13 research/macos_research_checks_v2.py`1005tests
PASS204.985s, including native fixture builds/execution. All694 research Python
files passed `py_compile(...,doraise=True)`; `moment_refinement.py` exit0;
`git diff --check` PASS. No separate typecheck is configured. These local checks
and the saved-parent preflight are extra validation overhead, not native material
compute. Exact-source public CI follows publication; no launch relies on pending CI.
