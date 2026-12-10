# Direct projection source-build owner 001

The frozen v4 build owner expects the legacy compact reader, joint contraction
and v4 pass. Its exact source/object checks correctly reject the new direct pass.
In plain terms, changing only the Makefile would leave the build record describing
the wrong program. The separate `temperature_direct_projection_build_v1.py`
retains the proven parent/input/tool/library checks and targets only the v1 direct
reader, contraction and pass. Frozen owners and manifests remain unchanged.

The owner stages a fresh root from the qualified matched2K inverse parent, pins
configured absolute compiler binaries, all custom sources/Makefiles, public-QE
make.inc and inherited source/library inputs, then checks the exact19-object
compile/link plan. It requires -O2, -ffp-contract=off and -fcheck=all, rejects unsafe
math/Accelerate/legacy object substitutions, uses static reference BLAS/LAPACK,
and compares actual console/object outputs to the plan. The separate executable
cache check must report all902controls. Output identities and raw build readback
are emitted only after unchanged input/manifest checks; terminal_guard_pass stays
false until independent persisted guard/output acceptance.

This narrowly versioned owner was chosen over relaxing the v4 object list or
mutating its globals: old reproducibility records keep their exact meaning, and
the new binary gets a reviewable source closure. It does not add runtime fallback,
change physical equations or accept material outputs.

Six focused tests cover the actual Make source mapping, stale/duplicate/legacy
sources and objects, missing reference libraries, unsafe flags, changed pins,
incorrect cache counts, mismatched console, stale persisted outputs and widened
resource limits. Compiler execution is isolated in these owner tests; the actual
public-QE build/cachecheck remains a separately admitted experiment. The native
reader/pass arithmetic already has independent fixtures from source0ea97d0.
Source gates and exact public CI must pass before staging/launch. One build is
bounded by60guarded seconds,120continuous normal-pressure seconds,3GiBgroup/
workspace limits,1.5GiBdisk reserve,256MiBfiles and16MiBconsole; no automatic retry.
Whole terminal guard cost must be charged and published before independent
persisted acceptance. Build qualification is not material/runtime/norm/response
qualification. Any material pilot needs its own owner, input pins, readback,
whole-cost forecast and admission.
