# Version4: complete controls for both kernel orientations

## Missing evidence found before material launch

The v3driver keeps first64LEFTinput kernel columns. These span all RIGHToutputs,
so a readback can independently reconstruct complete selected LEFTinput H/G/p
and column squares. For RIGHTinputs, the same files contain only first64LEFT
outputs. Those controls cannot check a full RIGHTinput contraction. This is a
coverage gap in the planned readback, not a failed material computation.
No v3build admission/root/guard was launched; sourceCI46336736035 passed.

In simple terms, the saved sample checked one direction completely and the
other only partly. Version4 preserves the same first64controls and adds three
complete RIGHTinput kernel columns at one-based indices
1,1+(RIGHTcount-1)//2,RIGHTcount, including both native kernel planes. During each
32-column tile, the driver copies those rows into an array(LEFTcount,3,2).
At the existing checkpoints it writes cross-right-kernels.bin before metadata.
Unvisited LEFTrows remain zero on a partial run; they are not complete evidence.
At actual66867LEFTstates this adds3209616B (~3.06MiB), not a dense kernel matrix
or a second kernel sweep. Both planes are needed to bind the selected kernel
controls to the same native build. Only the appropriate plane/orientation is
used for any specific A-column check.

The array is the exact emitted native kernel, BEFORE thermal/Z normalization.
Downstream readback must use actual emitted weights and frozen Z, and separately
bound normalization/thermal errors. Independent arithmetic controls are not
kernel-construction or microscopic physical-error bounds. Complete input
coverage and outward dot/square enclosures remain required for q0/K.

## Small versioned root fix

New v4driver, Makefile and build owner select the same joint collector/operator,
adding only sparse control storage/copy/write, stale-output protection and
v4protocol/metadata. Old v3files/CI/receipts remain unchanged; no source already
pinned by a public manifest is edited. Fresh build owner is needed so the new
control-capable executable cannot be confused with the older driver. Exact
19compile/reference-library/strictflag/902cachecheck path is retained.

A second full kernel pass or saving the n-by-n interaction would cost far more
compute/storage. Keeping three complete columns is enough for independent
selected full RIGHTinput dot/square controls at representative positions while
retaining the existing broad LEFTinput controls. It does not assert every entry
was independently regenerated. The smallest change is made before spending
material build/run budget. The previously prepared v3staging recipe was never
executed; no failed guard or charge is being erased.

## Verification

Actual compiled unequal65/67rank3fixture: all6control vectors match independently
constructed native kernel entries bit-for-bit; full one-column tail covered;
partial unvisited row exactly zero; old first64controls still match the pilot.
H/G/p/squares/maxima/metadata/coverage regressions remain. New control-file
freshness and v2/v3protocol rejection precede checkpoint writes.7driver tests
PASS17.993s before adding the explicit v3protocol case; final fullgate covers
that case as well.6build-owner tests PASS0.092s, including v2/v3driver/phase,
old collector, source/library/strictflag/legacy/stale/receipt boundaries.

An initial build-test copy named nonexistent compact_p_native_pass_v4.f90 as
its wrong-source rejection fixture; corrected to the existing v3file. The
first fullgate was stopped as an owned process tree after that known test
failure was observed. Its extra test runtime is separate, not an accepted gate
or native material receipt. Final fullgate and compile/moment results follow.

## Execution gate and next action

No actual native build/material study or cap increase yet. Receipt audit finds
254newattempts/35992.47109883139s versus historical79/11357.646588s separately;
last chronological addition differed by~1.5e-10s from fsum order. Use the audited
sum prospectively, cap36500/headroom507.528901s unchanged to displayed precision.
A fresh60sbuild fits; full material sweep does not yet have a demonstrated fit.
Publish exact-source greenCI plus staged fresh manifest/admission before guard,
120normalquiet/3GiB, scoped caffeinate, independent persisted build recheck and
whole-guard charge. No Brave/Docker/OrbStack change or paid compute.

Then versioned full material owner/readback must check both complete control
orientations, emitted weights, H/G/p/squares shapes/finiteness/coverage, source,
receipt and persisted identities. Prospective full-sweep value/cost decision
must precede any ceiling extension or launch. Actual conditioning/physical
response/4K/grid/reference/1%/rights-cleared cold-start goal remains incomplete.

The next fullgate completed997tests208.572s with one new test-only error: the
v3protocol rejection case attempted to verify an old payload at a protocol-label
path, although that case deliberately creates none. Driver rejection succeeded.
Assertion now checks preserved bytes only for the .bin payload cases. The exact
failed test reran PASS3.497s. This failed fullgate is not claimed green; its
extra test cost remains separate. Final fullgate follows this correction.

Planned readback coverage: reconstruct selected complete LEFTcolumns from the
first64tilecontrols and selected complete RIGHTcolumns from the thin plane1
controls (Fortran plane1 is the A01 kernel). Independently sum C*D0, original U,
and Q*D0 dot products, squares and maxima with actual weights/Z. All output
arrays must be shape/finite checked, LEFTpilot columns compared with accepted
pilot bits, and whole-array weighted maxima checked from amax*D0 by input side.
Global weighted square diagnostics need a count-aware rounding allowance for
billions of positive terms, not the pilot's empirical1e-10relative tolerance.
These are requirements for the next reader, not checks claimed implemented here.

## Qualified final gate

macos_research_checks_v2.py997testsPASS207.645s, including7v4driver and6v4build
owner tests.690Pythonfiles py_compile(doraise=True)PASS; moment_refinement.py
exit0; git diff --check PASS. Receipt audit report
native_joint_prebuild_receipt_audit001.json records all254new guarded attempts,
79historical identities accounted separately, source/hash and audited headroom.
Audit0.4851520829834044s/27279360B additional saved analysis. No v3/v4buildroot
exists (checked filesystem), no guard/admission/ceiling change. v3build-owner
sourceCI46336736035SUCCESS; v4exact-sourceCI is required before build launch.
