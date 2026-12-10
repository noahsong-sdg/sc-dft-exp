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

## Terminal diagnosis001: reject this candidate, do not run fullnorm

AnalysisPASS44.95085608307272s/135151616B (~128.89MiB),2298closurepins;
original native run staysFAIL/unaccepted. All4356Mentries, bothinverseproducts,
396Csamplecomponents and everyelement/norm of all9complete rows independently
PASS. Mmaxerror8.304468224196171e-14, inverseerror2.2538352134695596e-13,
Cerror2.1163626406917047e-16, rowerror3.0357660829594124e-18. Smallmatrix
singularratio2456.155861472238 is not a globalconditionbound.
Source9a5cf3e CI46195099838PASS including Linux SDKfixture repair.

| Globalrow | E63 rowL1 | E66 rowL1 |
|---|---:|---:|
| 1 | 4.83944673189 | 0.845060014354 |
| 32 | 3.65016262808 | 0.617461690804 |
| 64 | 2.16992207168 | 0.365450318311 |
| 68 | 4.57988383265 | 0.770520500949 |
| 26747 | 2.71765354583 | 2.24650548604 |
| 60181 | 3.71859075793 | 2.75601395159 |
| 66871 | 5.92749042994 | 3.80997637435 |
| 94043 | 5.15288929188 | 2.52925588222 |
| 128013 | 4.62390798151 | 2.13732666242 |

All3training rows<1, but5of6validation rows>=1; REJECT this66candidate for
unweighted infinity contraction. No fullnorm sweep/adoption/outwardcertificate/
physicalresponse. All9rows are now viewed history, never fresh again. This
negative result does not reject niobium physics or all possible norms/methods.

Charge25097.71125933513s/25200 leaves102.28874066487s. Caffeinate utility exited
with the diagnostic; its specific process is absent. Other jobs/assertions,
Brave and Docker untouched. No source changes since369test gate.

Verified pattern: training and nearby left68 shrink to~0.17 of baseline, while
farther left and right validations shrink to~0.46–0.83. Coverage of the first
64left training rows is therefore a plausible limitation, not a proven cause.
A read-only row-coordinate table binds exact state/result hashes and records
xi/dk/Z/D; side/index alone is not a causal explanation. Stop the first64-only
augmentation loop here. Next work must audit available saved-row coverage across
both grids and justify representative training plus separately registered fresh
validation before another costly action run. No new kernel/inverse/fullnorm or
budget expansion admitted. Preserve the actual physical-response objective.
