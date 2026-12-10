# Fresh paired candidate measurement path

The accepted build rules still select the frozen cache/projection source files.
Unit success or assembly changes therefore do not change the material executable.
A paired measurement requires an explicit source selection and fresh build.

New temperature_direct_reuse_build_v1.py and three versioned make fragments
select only cached_kel_workspace_v1.f90 and direct_projection_reuse_v1.f90 in
place of the two old object inputs, under phase direct-reuse-v1. All19custom
objects are compiled fresh; the remaining source map, strict flags, reference
libraries,902cache checks and plan/console/object checks are preserved. The
frozen accepted build/manifest remains valid. This avoids hidden Make overrides,
stale custom-object reuse or a change to qualified historical source.

New temperature_direct_reuse_pilot_v1.py keeps the existing partial64LEFT owner
boundaries and requires the independently accepted direct pilot as a paired
baseline. It checks matching state, meta, counts, rank, beta and point-result
context, pins baseline outputs and compares the complete new G file by hash.
The accepted baseline has7,818,806entries; the owner still repeats independent
kernel/weight,18selected G, all summary and checkpoint/coverage controls. Every
change in projected bits, including an unsampled finite entry, rejects paired
acceptance. The returned raw result remains terminal_guard_pass false until
whole-receipt charge publication and separate persisted acceptance.

Nine focused tests check source/plan/flags/library/freshness/limits/failure paths
and the pilot's context/receipt/metadata/progress/paired output boundaries. The
pilot fixture produces its baseline with the old core and executes the locality
candidate in the real native synthetic pass. All396fixture G entries match; an
unsampled finite G mutation is rejected. Cache arithmetic is separately checked
against the old implementation by the1,708pair workspace test. Material dimensions
and performance still require the future actual source build and pilot.

This versions the necessary owner paths because previous source files are pinned
by accepted parents. It is not a new physics model or broader orchestration
framework. No material executable has yet been built from these selections.
The next action is the priced, source-CI-gated build in
DIRECT_REUSE_BUILD_ADMISSION001.md; its admission does not authorize the pilot.

Validation:9focusedtestsPASS3.428s; full1130testsPASS246.363s, whole246.51s/
RSS180371456B/zero swaps; all755research Pythonfiles py_compile(doraise=True)
PASS; moment_refinement.pyPASS; staged diff whitespace PASS. No separate
typecheck configured. Three prospective build recipe blocks compile.
Exact-owner-source public CI pending publication.
