# Independent lattice current control001 — prospective protocol

Purpose: qualify an explicit conditional functional/normalization bridge from
our existing curvature/normal-reference slope to a periodic conventional BCS
reference, with an independent grand-potential check. No Nb data, fitted mass,
current vertex, native solver or new response reconstruction. This is one gate
toward the full goal, not a redefinition of that goal as a synthetic model.

Owning source is linear_response.stiffness. New isolated model code supplies
analytic derivatives of xi=-2cos(x)-.8cos(y)-.3cos(2x+y)-.23 on a full2pi-periodic
zone. Hartree half-shift conventions a=v/2,b=h/8; normalized one-spin grid measure,
volume1. The two shifted material quadratures are not used as a spin multiplier.

Fixed inverse temperatures4,8,12; gap fields0,.4,.4+.07cos(x)+.04cos(y). Uniform
and varying gaps are positive everywhere. Compare256² and512² full-zone grids.
Before inspecting these results, require both the fine-grid integrated identity
and coarse-to-fine change of2*S_H <=1e-9 absolute. Normal gap must give exact0.
The independent conventional form uses cosh-based thermal factors, not the
runtime sech2 helper. For the varying gap include its analytically derived
x-gradient term; omitting it is an explicitly invalid uniform-gap substitution.

Separately evaluate the fixed-gap grand-potential DIFFERENCE from the normal
state using exact xi(k+Q/2),xi(k-Q/2), not band derivatives. On256², beta4,
uniform and varying gaps, use Q=.01,.005; the quantity4*d²Omega/dQ² must agree
with2*S_H. Estimate with symmetric second differences (Omega is even in Q),
then fixed Richardson(4*fine-coarse)/3. Require <=1e-7 absolute agreement.
This is the phase-curvature convention, not a new material spin factor.

Focused tests require finite-difference agreement of analytic band/gap
derivatives, periodicity, even phase energy, zero-gap cancellation, the uniform
reference, explicit varying-gap term, phase curvature and invalid contexts.
Full regression suite and all Python compilation plus moment_refinement and
whitespace check final gate; no separate configured typecheck. No old pinned
source is edited. Model source/results remain separate from the material path.

Forecast<20s/128MiB; proposed hard60s/3GiB,120continuous normal-pressure seconds,
one owned job/watcher. Publish source and fresh run manifest before launch.
Charge actual guard wall, including failure, to25362.349278460108s /26100s;
737.6507215398924s remain before admission. No automatic retry, fitted tolerance
or grid enlargement after failure. Tests/build/staging/model time outside the
guard remains excluded, not zero end-to-end cost.

Passing this check cannot bound Nb quadrature, missing current/geometric or
mass terms, SCDFT auxiliary-field interpretation, gap conditioning, temperature
solutions or1% material error. No empirical penetration depth is computed.
Derivation and source references: FUNCTIONAL_BRIDGE_AUDIT001.md.
