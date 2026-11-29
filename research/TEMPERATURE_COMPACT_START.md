# Explicit 2 K startup for the stable compact passes

Tracing the old compact link path found a second incompatibility after the
derivative fix: its launcher is `nonlinear_map_probe.f90`, which sets beta to
8.05 K before loading Z and the gap seed. Linking stable compact passes into
that launcher would still initialize the wrong temperature for inverse001.
In simple terms, fixing the calculation inside the pass did not fix the state
the launcher would hand it.

`temperature_compact_driver.f90` follows the already validated 2 K residual
startup sequence: read SCDFT input, construct and verify the registered Q0
geometry, check displacement only after allocation, explicitly set 2 K and
finite-temperature mode, load the matching full Z, and consume start1 through
the frozen strict `temperature_residual_candidate.read_candidate`. It then
calls the selected compact pass. The compact pass separately checks its own
state, candidate/operator/source identities and persisted derivative. No old
gap seed or nonlinear residual weights are fabricated.

Startup control `temperature-compact-start.in` has exactly five lines: header
`temperature-2K-compact-start-v1`, geometry root, completed Z root, candidate
root and candidate context digest. There is no configurable temperature.
Candidate handoff and native state counts remain the registered niobium case.
The pass control files retain their existing formats; the future owner must
pin and cross-check all controls and compact-state inputs before launch.

`temperature_compact.mk` explicitly selects `COMPACT_PASS=P` or `defect` and
rejects other values. It links `temperature-compact.x` from the 2 K startup,
strict candidate reader, requested v2 pass, frozen nonlinear derivative core
and shared source-built kernel dependencies, with configured QE reference
libraries. It does not compile the historical 8.05 K launcher or seed loader.
Importing only the shared operator compile rules avoids overriding or merging
the old full-map target's prerequisites. No Accelerate link is added.

This is the smallest coherent temperature fix: reuse the proven 2 K startup
and reader conventions while leaving pinned historical launchers intact.
Parameterizing the old launcher would alter a frozen path and create another
temperature selection boundary; bypassing its checks would conceal the wrong
handoff. The new build is explicit about both temperature and pass selection.

Native lifecycle fixtures verify initialization order, exact 2 K finite-T/Z/gap
handoff and one compact call. Nonzero Q, stale/trailing control, wrong candidate
context and wrong Z root are rejected before that call. These tests use mocked
QE/candidate modules to isolate startup; they are not a full real-material
execution. Make dry-runs verify both source selections, absence of legacy
launcher/seed/Accelerate and rejection of an unknown pass. The existing full
suite covers the frozen strict candidate reader and compact native passes.

Derivative source8c78f14c4727488aab51273474f3b138bfa2ca2b passed public
[CI46268171447](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46268171447).
The next reviewable step is an owner that accepts the inverse001 closure,
builds fresh custom objects against the pinned reference QE libraries, checks
the exact build plan/cache controls, then stages a separately admitted matched
2 K P qualification pilot. Source publication does not launch that build or
pilot. No native ledger change:34958.936757374875 s/cap35300,341.063242625125 s
remain. Full-space conditioning and physical-response gates remain open.

Validation: five startup/residual-lifecycle tests passed in1.639 s. The three
startup/make tests passed again in0.854 s with an explicit command-line source
override attempt; pass selection could not be redirected to the legacy file.
The required macOS suite passed795 tests in111.744 s, including native builds.
All575 Python sources compiled; moment replay and diff whitespace checks
passed. No separate typecheck is configured. These checks qualify source and
fixture behavior, not a full pinned QE material build or operator pilot.
