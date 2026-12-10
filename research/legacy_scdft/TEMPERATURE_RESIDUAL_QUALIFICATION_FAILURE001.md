# Native nonlinear pilot001 failed before initialization completed

Guard terminal FAIL, exit1, wall68.96745570842177s. Native child diedSIGSEGV.
No nonlinear weights, action checkpoints, controls or terminal readback exist.
2288input pins unchanged; frozen failed source/root retained. This supplies no
measurement of native nonlinear residual or rank1 action performance.
Peak individual133152768B, sampled group142180352B; low residency reflects
early failure, not a successful memory improvement. All failed time charged:
new total28918.96682016723s/cap30000, remaining1081.0331798327716s. Historical11357.646588s
separate. Source/test/staging/quiet/model/publication costs additional.

Source trace: temperature_residual_driver.f90 line53 calls ANY(dxq/=0) right
after stdin_scdft. The upstream sctk_val declares dxq allocatable; fresh-path
sctk_ini_delta compute_dosk allocates/zeros it at lines461-468, reached only
later through energy_grid/ini_delta. Existing nonlinear_map_probe checks Q0
AFTER initialization. Frozen executable symbol dxq is0x1009485f0; disassembly
immediately after stdin_scdft accesses that descriptor, before read_elph.
Console ends at stdin report, before coefficient hashes or grid construction.
This is an invalid initialization-order check. An actual-driver lifecycle
regression is still required to reproduce and verify its correction offline.

Plain cause: the new driver inspected the displacement array before creating
it. Proposed smallest fix: move only that invariant check after verified grid
initialization, keeping Q0 rejection. Do not initialize a substitute array or
loosen the invariant. New driver/make/owner versions preserve all pinned files.
No automatic retry or full pass admitted. Source/build/regression/CI and a new
explicit resource decision/manifest must precede any corrected-source attempt.
Machine record: temperature_residual_qualification001_failure.json.
