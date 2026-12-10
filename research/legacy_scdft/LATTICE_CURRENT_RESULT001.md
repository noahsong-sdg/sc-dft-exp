# Periodic current-functional control001 — accepted conditional bridge

The existing analytic current slope passes the independent periodic conventional
BCS and fixed-gap grand-potential controls. This qualifies its sign and factor
of two IN THE DECLARED MODEL. It does not turn the frozen Nb response into an
accepted physical penetration depth.

Nine cases cover beta4/8/12, zero/uniform/varying real gaps, and256²/512² full
periodic grids of a non-parabolic analytic dispersion. Largest coarse-to-fine
change of2*S_H is1.1102230246251565e-16; largest integrated identity error is
7.676151381197371e-17 (both fixed acceptance bounds1e-9). Zero-gap slopes are
exactly0. No continuum cutoff, empirical number or material normalization fit.

For uniform Delta,2*S_H equals the independent conventional velocity-only
stiffness. For varying Delta, equality requires the explicitly derived gradient
term. Its values at beta4/8/12 are-0.0026620581947968402,
-0.002973694411997627,-0.002881202825088115. Omitting it is not a valid equality
check against the uniform-gap reference. This is an integration-by-parts identity
for a prescribed model gap, not a newly derived physical current vertex.

Separately, direct displaced-band fixed-gap grand potentials, with their normal
references subtracted, give4*d²Omega/dQ²=2*S_H. The two registered256²/beta4
uniform/varying controls use Q=.01/.005 and fixed Richardson extrapolation.
Errors9.720660942846848e-10/9.933261435612906e-10 pass the1e-7 bound. This tests
energy curvature without using analytic band derivatives in that calculation.
It does not prove arbitrary-Q self-consistency, dynamic response or material
transcendental-function error bounds. Two-grid changes are observations, not
rigorous continuum error certificates.

Four focused tests also check analytic band/gap derivatives against finite
differences, periodicity, even phase energy and invalid model contexts. Full
suite447tests75.850sPASS;426PythoncompilePASS;moment_refinement/diffcheck/native
fixturesPASS; no configured separate typecheck. Sourcebcfe6c2 CI46214543441PASS;
prospective protocole7c2108 CI46214576619PASS. No old pinned source changed.
All14 model input/output/receipt/manifest closure identities accepted.

GuardPASS3.8610933334566653s, individual59801600B (57.03125MiB), sampledgroup
57409536B (54.75MiB). Forecast<20s/128MiB met. Guarded total25366.210371793564s
of26100s;733.7896282064357s remain, historical11357.646588s separate. Build/
test/staging/model work outside the guarded ledger is additional cost. This
run is a guarded Python model control, not an SCDFT solve. No livejob/watcher.

Physical mass/vertex and omitted geometric/current terms, auxiliary-energy-gap
interpretation, Nb quadrature/conditioning, other temperatures, isotropic
comparison, <=1% whole-response uncertainty and public cold start remain OPEN.
The scientific goal is NOT achieved. Next bound an affordable path to the2K/4K
states, including actual temperature dependencies of Z/K, before admission.
Do not substitute another synthetic identity or local edge probe for those
material requirements. A temperature-independent Coulomb component must be
separated and qualified before reusing it; full8.05K Z is not reusable as-is.

[Derivation](FUNCTIONAL_BRIDGE_AUDIT001.md),
[protocol](LATTICE_CURRENT_PROTOCOL001.md),
[manifest](lattice_current001_manifest.json),
[accepted result](lattice_current001_result.json).
