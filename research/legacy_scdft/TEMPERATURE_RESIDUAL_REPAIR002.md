# Versioned Q0-check lifecycle repair002

Problem: qualification001 diedSIGSEGV after stdin, before coefficient loading,
grid construction or any nonlinear action. The new driver's combined input
condition evaluated ANY(dxq/=0) before the fresh grid allocated dxq. A Fortran
array descriptor has no valid payload then; -fcheck=all did not prevent this
invalid array reduction. Upstream declares dxq allocatable and allocates/zeros
it in grid construction. Existing map checks it after initialization.
In simple terms, the check read an array before the calculation created it.

Verification: a lightweight fixture compiles the actual frozen and corrected
drivers. Its stdin leaves dxq unallocated and its grid routine allocates it,
matching native lifecycle. Frozen driver fails before INIT_STATE_READY;
corrected driver reaches all three qualification actions and completion. A
second case sets a nonzero initialized dxq and the corrected driver rejects it
before any action. This tests the driver's ordering, not only an isolated ANY.
Native failure/source/symbol/receipt evidence remains in failure001 records.

Smallest fix: separately version the driver and move only ANY(dxq/=0) from the
pre-grid condition to just after verify_initialized_state. The original input
checks remain in place; actual initialized Q0 is still mandatory. New make/
owner files select the versioned driver object. All pinned failed-source files
and failed runtime are preserved. Core tiled arithmetic, occupations, candidate,
Z, phases, tolerances, row ranges, checkpoint schema and readback are unchanged.

This placement is preferable to checking ALLOCATED and skipping the invariant,
allocating a stand-in zero array, or changing a numerical tolerance. Those would
hide the lifecycle error or weaken the intended domain check. The existing
verified initializer establishes when actual derived displacement is available.

Adjacent controls: initialized nonzero Q rejection; unchanged fresh-root,
lineage, context, pins, checkpoint, owner, failure and terminal requirements.
No corrected material attempt is authorized by this repair. Source/build/tests/
CI plus an explicit resource decision and public fresh manifest are required.
Failed001's68.96745570842177s remains charged: total28918.96682016723s/cap30000;
remaining1081.0331798327716s. No automatic retry or cap increase.

Source gate: lifecycle2testsPASS1.424s;owner6PASS0.050s;full557PASS166.522s;
471PythoncompilePASS;moment replay exit0;fresh16objectbuildPASS5.260382875s.
No separate configured typecheck. Staged diff check required. Public CI must
pass the exact new source before any prospective corrected-source admission.
Machine source gate: temperature_residual_source_gate002.json.
