# Scoped guard ownership: root-cause fix001

The previous one-off recipe assumed Popen(caffeinate command) returned an
assertion process. On this Mac, caffeinate execs the guard in that PID and forks
a separate assertion child. Thus the guard and caffeinate labels aliased, and
a command-substring search first mistook the assertion child for numerical
work because its arguments included the study command. The live process tree
qualified actual ownership without changing or repeating the numerical run.

Plainly, the process we launched changed its role; its ID was not the identity
our labels assumed. A separate short helper now launches the guard directly,
then starts caffeinate-i-w with that known guard PID. Both roles are explicit
Popen objects. If assertion spawning fails, it terminates/reaps only that owned
guard, which is still in its prelaunch quiet gate. Existing guard/resource
policy and numerical command remain unchanged. No fallback or unrelated refactor.

This13line helper is preferred to repeating manual role corrections or relying
on OS-specific fork/exec labels. The next experiment observes numerical children
by actual parent and new-session PGID=PID, not substrings of argument text.
The old recipes/logs/qualified observation remain immutable.

Three regressions pass0.031s: exact separate launch/wait-target calls; assertion
spawn failure reaps only owned guard; actual macOS process names, distinct IDs
and assertion lifetime tied to guard completion. The live control uses a fresh
file handoff instead of assuming a sleep duration. It creates no study kernels
or system changes and reaps both test processes. Linux skips only this macOS
process-contract case; its mock controls still run.

Final local1087testsPASS247.239s/no skips, outer247.52s/189497344B;735research
Python files compile doraise; moment_refinement and diffPASS. No separate
typecheck. Earlier sleep-based control0.676s additional before deterministic
fixture; all tests/build/model/publication are additional workflow cost. Exact
public sourceCI required before actual use. Guarded41426.57375133131/42000s
unchanged. No further numerical replay admitted by this source fix alone.
