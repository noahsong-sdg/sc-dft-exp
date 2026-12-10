# Local native-fixture signature failure during reader qualification

The first full local suite ran376tests in108.557s and failed one subcase in
unchanged test_full_step_segment_analysis.py: a native fixture returned-9 with
empty stdout/stderr before the asserted scientific check. A narrow rerun ran
3tests in6.207s and failed a different subcase at the same execution line.
The new anisotropic reader's ten focused tests all passed in.066s.

Evidence checked: the macOS kernel log at2026-11-28 14:48:01 local reports
load code signature error2 for verify-gap-seed.x. The corresponding crash report
states EXC_CRASH / SIGKILL(Code Signature Invalid), termination namespace
CODESIGNING, indicator Taskgated Invalid Signature. No private crash payload is
redistributed. This establishes signature rejection; it is not evidence of memory
pressure, solver failure or a changed numerical assertion.

Source path: test_full_map_segment_analysis.prepare copies its checkpoint
executable to probe/verify-gap-seed.x. The step fixture calls that preparation,
then shutil.copy2 overwrites that same pathname with a different declared-step
executable before subprocess.run. Stale signature/vnode state from in-place
executable replacement is the leading mechanism inferred from that trace; the
crash record does not independently prove which metadata transition caused it.

Do not weaken scientific assertions, bypass macOS signing, silently retry a
material job or change pinned historical source to obtain a green gate. A future
single-purpose fixture fix should replace the destination inode before copying
and test that replacement rather than add a retry. That fix is outside this
receipt-reader change. All top-level Python source, including this historical
test, is pinned by accepted rank51 results and remains unchanged.

For this Python-only reader change, require its actual-file Mac regression and
the complete public Linux source/native-fixture suite. Report the local full
suite failures separately; Linux success is not a successful full Mac suite.
No new material native executable or source is introduced by the cache replay.

Subsequent terminal evidence: the already-running full local rerun passed all
376tests in88.773s without source changes or signing intervention. Public
sourcef236073 CI46198561738 also passed. This records intermittent signature
rejection rather than claiming a fixture fix; the Mac full-suite gate now also
has a passing run. No further repeats are justified for this source change.
