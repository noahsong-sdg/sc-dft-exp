# macOS fixture executable replacement

The second final diagnostic check ran562tests in104.058s and failed one subtest
BEFORE applying its receipt mutation. Its private native fixture exited-9 during
`FullStepSegmentAnalysisTest.prepare`, not during receipt validation. The preceding
561test run, the focused3test rerun(5.340s), and public b930ded CI46237236052 passed.
Do not describe the failed run as a passing scientific gate.

Verified OS evidence: local diagnostic report
`verify-gap-seed.x-2026-11-28-231944.ips` reports `SIGKILL (Code Signature Invalid)`
and termination namespace`CODESIGNING`, indicator`Taskgated Invalid Signature`,
at23:19:44Pacific. It does not report an out-of-memory kill. A later read-only
memory query showed58% system memory-free metric; that does not reconstruct
pressure at the instant of the kill. No unrelated process/settings changed.

Execution path: the frozen test prepares and EXECUTES one binary at
`probe/verify-gap-seed.x`, then `shutil.copy2` writes a different compiled binary
over that same path and executes it again. In-place replacement reuses the
inode. The code-signature report and this path support macOS retaining stale
signature state as the mechanism; the report itself does not identify an inode
cache. In plain terms, the test changes a program file after the OS has already
recognized it as another program.

Smallest coherent fix under immutable-source provenance: a new macOS runner
scopes a copy helper to that frozen fixture's prepare method. For the existing
private executable only, it copies to a fresh temporary inode and uses
`os.replace` after success. Failed copies preserve the old file and remove the
temporary. Everything else uses ordinary copy2. The patch is removed when the
fixture preparation returns. Linux runs the ordinary suite. No test is skipped,
no SIGKILL is retried, no tolerance is relaxed, no signing policy is disabled,
and no production executable/source is changed. Historical test source remains
byte-identical because it is hash-pinned in accepted campaign manifests.

Use on this Mac:
`python3 research/macos_research_checks_v2.py`

This is preferable to re-signing binaries or retrying failures: it removes the
in-place replacement demonstrated by the execution path, requires no OS-policy
change, preserves failure evidence, and has a two-test regression for inode
replacement/source/mode preservation and failure atomicity/temporary cleanup.
Final suite/build/compile/moment results are recorded in the ledger.

Validation on this Mac: new replacement regression2testsPASS0.003s;
`python3 research/macos_research_checks_v2.py`:564testsPASS122.469s, including
fresh native fixture builds and the previously interrupted receipt subtest.
476maintainedPythonfilescompilePASS; moment_refinement replayexit0;
gitdiffcheckPASS. No separate typecheck or production-native rebuild applies.
