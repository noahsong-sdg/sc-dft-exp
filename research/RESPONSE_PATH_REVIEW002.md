# Response-path review002: next material gate

## Evidence checked

Read the owning supercurrent path in the pinned public-response-build-004
sctk_broyden.f90 (150–225), and the calc_d_xi_q -> compute_dosk -> compute_d3k
path in sctk_ini_delta.f90. Cross-checked CURRENT_IDENTITY_FINDING.md,
SYMMETRY_SCALE_FINDING.md, GAP_RESPONSE_MAPPING_GATE.md,
COMPACT_RESPONSE_2K_RESULT001.md, ANISOTROPIC_MOMENT_GATE.md,
NESTED_BAND_MESH.md, ANGULAR_INPUT_FEASIBILITY.md,
LATTICE_CURRENT_RESULT001.md and CURRENT_FUNCTIONAL_IDENTIFIABILITY001.md.
This is a local source/evidence review; it does not verify today's upstream
revision, execute a new material calculation or derive a current functional.

## Verified boundaries

The native current contracts xi, delta, dxq, d2xq, dk, beta, cell volume and Q.
Z participates in the gap problem; there is no separately supplied current
functional derivative in this contraction. The regular normal-reference
numerator and its branch boundary have a documented gap dependence in the
pinned routine. Existing compiled synthetic controls already reproduce this;
repeating them adds no material qualification. The corrected analytic response
must not be compared to that uncorrected routine as independent agreement.

The2K fixed-support result matches134807 xi/dk entries and its own temperature
without gap interpolation. It uses the historical full48-operation tiny-Q
absolute-selector diagnostic cache. Its0.01939% two-grid spread is not an error
bound or qualification of directional momentum. Separately, the narrow relative
selector preserves the tested unshifted (1,0,0) geometry across q1e-4/1e-12,
retaining4 operations and62850/64662 states. Those counts differ from the2K
Q0 gap layout66867/67940. Exact file/context matching cannot be replaced by
count-based interpolation or by combining the two unrelated acceptances.

The older8.05K rank51 same-support study already isolates finer velocity:
64-fourth versus32-fourth changes response about-0.50/-0.49%, while paired
spread remains2.84%. Coefficient/moment decomposition attributes that particular
spread chiefly to gap-dependent coefficient weighting. This does not establish
the same percentages at2K. Finer electronic bands alone are not a justified
next explanation. Coarse interpolation coefficients reproduce exactly in the
registered geometry, but floating interactions/Z/map/off-grid accuracy remain
separate requirements.

Periodic lattice and free-energy controls qualify sign/normalization for the
declared scalar model. They do not identify Nb current vertices, mass or omitted
interband/geometric response. No guessed Z factor or experimental calibration
closes this gate. Conditioning the Q0 gap cannot determine an unrestricted
current functional.

## Decision and concrete next checkpoint

Inference: before allocating a harder conditioning campaign, establish whether
a corrected directional moment cache can consume the actual temperature-bound
Q0 state with an explicit, independently checked symmetry/state map. Trace the
native cell/index assignments under the relative selector and verify the full
gap field's orbit dependence; do not copy a gap by matching energies alone.
First perform a read-only schema/source and available-artifact inventory. Reuse
existing corrected geometry if its identities, band/energy/cell conventions,
curvature and both grid shifts can be proved compatible. If full directional
moments are absent, prepare one bounded export protocol with sourceCI, exact
mapping controls, measured pilot forecast and memory budget before admission.
No new run is authorized by this review.

Acceptable mapping evidence must preserve band/cell/side ordering, native signed
weights, both surviving-DOS and single-state branches, actual beta and Q/vector
conventions. If symmetry reduction loses nonidentical gap values, quantify the
response difference or retain unreduced support; silently averaging the gap
would change the model. Require corrected-normal-reference constant controls
and an independent analytic contraction at the same discrete approximation.
Keep physical-functional uncertainty explicit even if these controls pass.

This gate is necessary, not sufficient: no accepted conditioned gap radius,
4K state, complete derivative/response/kernel grid error, matched independent
reference or rights-cleared public cold start yet. No heavy process was launched;
Brave, Docker, OrbStack and unrelated processes remain untouched. Guarded ledger
unchanged41425.66046037292/42000s; source reading/model/publication are additional
workflow costs. The two-week scientific goal remains active and incomplete.
