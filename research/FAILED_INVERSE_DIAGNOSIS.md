# Diagnose saved data from a failed inverse deadline

The original iterated-inverse001 guard is terminalFAIL, not accepted. Receipt
wall646.7322584167123s vs240s deadline, exit-15; no inverse-readback.json.
Native output files were written2026-11-28T16:04:31UTC. Local macOS power log
records maintenance sleep16:04:32UTC and darkwake16:14:44UTC,612seconds later;
receipt16:14:44UTC. The guard uses mach_continuous_time, deliberately including
sleep, and killed its own process group on resumption. This is a sleep-crossing
deadline failure, not evidence of sixhundredseconds of active inverse arithmetic.
The failure and full elapsed charge are preserved. No automatic rerun.

CI640f948 also failed independently because a new stage unit fixture queried
the Mac-only SDK path on Linux. Test-only SDK identity is now simulated for that
fixture; production SDK selection and all pinned numerical sources are unchanged.
That fixture tests provenance/shape rejection, not Linux material execution.

failed_inverse_diagnosis.py reads the existing files without executing or
modifying the native program. It rechecks qualified complete-action ancestry,
exact failed receipt/command/manifest boundary, every source pin, native output
identities, and reruns the independent M/inverse/Csample/everyrow checks. It
creates only a separate diagnosis. Original native_run_accepted staysfalse,
inverseadopted/fullnorm/outward/physics remainfalse. A failed parent is not
passed through accepted(); only the new bounded analysis can pass its own guard.
Viewed native norm values remain unaccepted until readback; no tuning or further
kernel/inverse/fullnorm admission follows automatically.

## Prospective diagnosis001 only

2292pins/90s/quiet120/3GiB; charge25052.760403252058s/25200 leaves
147.239596747942s, worst90 leaves57.239596747942s. Parentstage9.309507208876312s
separate workflow cost. Expected readback~40s/~300MiB based previous63inverse;
no native rerun/kernels. Stop on guard/provenance/numeric failure, no retry/
adoption/fullnorm/budget expansion. Brave/Docker/other study untouched.

Use /usr/bin/caffeinate -i around this single guarded command. The local macOS
caffeinate(8) manual specifies that the idle-sleep assertion lasts only for the
utility lifetime. It does not keep the display awake or change permanent power
settings, and cannot prevent forced/lid sleep. Original continuous deadline and
pressure checks remain unchanged. A separate180s/-w assertion was used only
while the already-running source test suite finished and has exited.

Focused2diagnosis testsPASS0.025s include unchanged original bytes, stale native/
receipt/owner/output/finalpin and nonfailedreceipt rejection. SDK-fixture repair
is included in final369testsPASS81.643s;358Python sourcescompilePASS;
moment_refinement exit0; diffcheckPASS. No configured separate typecheck.
