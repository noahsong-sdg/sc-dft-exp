# Complete native joint readback001

## Root cause and target

The pilot reader requires checkpoint64 and compares whole H/Garrays to partial
pilot outputs. A complete run changes RIGHTinput contractions as further LEFT
outputs are visited; reusing that reader would either reject valid full data or
mistake partial coverage for a full operator. The v4driver now retains complete
selected controls in both orientations, but needs an appropriate independent
reader. This slice implements that reader only; material owner/receipt/context
binding and actual material execution remain separate gates.

In simple terms, pilot summaries cannot be used as the expected answer for an
entire run. native_joint_full_readback.check requires v4metadata with completed
LEFTcount, complete expected progress and matching identities. It scans every
H/G/p entry for shape/finiteness, compares complete first64LEFTcolumns and their
squares byte-for-byte with accepted pilot data, checks both retained kernel
hashes and every overlap with the three complete RIGHTkernel controls, and
compares all emitted weights with the accepted native pilot then with qualified
thermal intervals. The caller MUST bind all reference/state/factor/weight paths
to accepted identities and the actual terminal receipt before adopting results.
Matching numbers alone do not establish provenance; the function supplies none.

## Independent selected full controls

LEFTinput columns0,31,63 use the saved first64kernel tiles across every RIGHT
output. RIGHTinputs0,(RIGHTcount-1)//2,RIGHTcount-1 use complete thin plane1
controls across every LEFToutput. For three sampled factor coordinates, the
reader independently forms normalized A from native kernels/weights/frozen Z,
then math.fsum of C*D0*A, original U*A and Q*D0*A. Actual rank58 gives18complete
coefficients per projection. All64complete LEFTcolumn squares/maxima and three
complete RIGHTcolumn squares/maxima are reconstructed separately. No dense
interaction matrix or second native kernel sweep is required.

The fixed preconditioner uses stored D0, deliberately not mathematical D.
Both kernel planes must agree at every thin/retained overlap. Projection
controls retain their ordinary signed1e-10sum-absolute diagnostic tolerance;
they are not outward enclosures of H/G/p. Full weighted maxima must equal the
maxima of exported amax*D0 by input side. Positive weighted square diagnostics
compare raw sums with sums of per-column squares times D0². Their threshold is
count-aware: t=(8LEFT*RIGHT+8n)*2^-53, gamma=t/(1-t), allowance
1e-28+gamma*(|target|+raw). t>=1 rejects. This is explicitly a diagnostic
threshold, NOT a newly proved arithmetic enclosure, error certificate or
replacement for later exact outward dot/square models. The operation count
prevents silently treating the pilot tolerance as adequate for billions of
updates. It does not tighten the physics accuracy claim.

## Why this scope and remaining invariants

The new reader leaves frozen pilot sources/results unchanged. It reuses the
existing finite streamed binary reader and actual-weight interval comparison.
Complete coverage is distinguished from sampled arithmetic controls and from
full-space norm/physical certification in the return fields. Fresh references,
normalization/state identities, sourceCI and receipt ownership belong to the
forthcoming material owner; no fallback or inferred provenance is introduced.
Allcomplete projection entries and all square/maxima entries are finite checked,
including unsampled columns. Negative squares/D0/maxima/CPU and nonpositive
1+Z reject. Progress CPU values must be finite/nonnegative/monotone and match
the final binary summary. Final short tiles are covered by the driver fixture.

Resource shape: retained64kernels (~66.35MiB at actual geometry), thin kernels
(~3.06MiB), one factor (~59.65MiB), state and selected dot work. Factors are
released one at a time; complete projection scans use4096-value chunks. These
are storage estimates, not a measured material readback peak. The actual full
operator/output arrays are not loaded together. No native guard/cap increase or
Brave/Docker/OrbStack operation is performed by this source change.

## Verification and next step

5focusedtests PASS3.463s use an actual compiled full65/67rank3v4producer plus
64pilot and independent small-fixture kernel/factor data. Complete orientations,
one-column tail, pilot bits, all18coefficients per projection and64+3squares
pass. Tests reject old v3/partial metadata, partial progress, corrupted RIGHT
tail/overlap, projection values, unselected-column NaNs, truncated arrays,
weights, maxima, negative squares and aggregate/weighted-max summaries. An early
metadata-test mutation failed to change Fortran's whitespace-padded line; test
now replaces that line explicitly and verifies it differs. No material defect
was hidden by that test correction. Full source gate follows.

Next source slice: material owner binds accepted fresh v4build, exact fixed2K
startup/state/thermal/factor/pilot contexts, stages fullcoverage controls, requires
public sourceCI and manifest/guard/receipt, invokes this reader, rechecks pins
and exposes complete summaries only. After that qualification, price one full
sweep and any prospective scientific-value ceiling extension before launch.
Current native36004.44660149794s/cap36500;495.5533985020593sheadroom. Full q0/K/
eta/root, physical functional/current/reference/4K/grids/1% and rights-cleared
cold-start remain open. The actual scientific goal is incomplete.

## Qualified source gate

macos_research_checks_v2.py1002testsPASS213.900s;692researchPythonfiles
py_compile(doraise=True)PASS; moment_refinement.py exit0; git diff --check PASS.
Native fixture compilation/execution is included in the fullgate; no separate
typecheck configured. Fresh actual v4build checkpointCI46339010380SUCCESS.
This reader's exact-sourceCI runs after publication; no material/native admission
relies on a pending check. Native accounting is unchanged.

The full-admission cost review must include outward saved-data enclosure and
projected-norm processing as well as native kernels, setup/IO/readback. r-by-n
arrays contain millions of entries and exact-Fraction r²n products cannot be
assumed cheap from a64column pilot. Select/measure a bounded-memory proof
implementation before spending a full sweep merely to discover that its
certification processing is impractical. No unmeasured full-analysis forecast
or silent change of the scientific acceptance criteria is adopted here.
