> **5 December follow-up:** the authorized finer-grid pilot and isolated mesh/polar controls are complete. Field/profile agreement improves substantially, but depth-sensitive mode signs leave GL stability acceptance open. [Results, costs and next test](SPATIAL_GL_PILOT.md).

# Nb wavelength comparison: revise the validation path

**Decision, 4 December 2026: preserve the low-temperature scattering signal, but withhold the proposed physical wavelength contrast.** A matched near-Tc calculation fails its GL control. Independent Fourier response and cell-width controls locate a large normal-gradient discretization error. This phase identifies a concrete qualification dependency; it does not achieve the superconducting-response or publication goal.

## What was computed

At T/Tc=.2 and ell/xi0=1, the existing24-cell/16x32-angle calculation now brackets the uniform crossing at Qs=1.7933–1.7940. The lower state has B=242.876264mT and uniform eigenvalue2.0951e-5. All six finite-wave probes kxi0=1/256,.03125,.0625,.125,.25,.5 are positive; the smallest is2.0813e-5. The upper state's uniform eigenvalue is−4.2390e-5. A Hermite fold estimate is242.876274mT. No global wave minimum or numerical error bound follows; the existing remote-boundary caveat remains. The earlier scattering suppression survives these sampled checks, but remains exploratory.

The independent GL solver at the impurity-adjusted kappa_GL=1.284991 gives its earliest sampled crossing at klambda=.5, Qs_GL=1.257031–1.257227 on both96- and192-cell meshes. Uniform loss occurs at1.261719–1.261914. On192cells the fields are approximately1.214313Bc and1.214338Bc: only about0.002% separation. Its qualitative wave selection agrees with the [published near-Tc bifurcation](https://sethna.lassp.cornell.edu/pubPDF/SuperheatingGL.pdf), but a generic failure of GL extrapolation at low temperature is not itself our novelty.

The homogeneous microscopic current stiffness approaches the independent near-Tc coefficient chi=.544750842: ratios at T/Tc=.98,.99,.995,.999 are .542444077,.543600085,.544176121,.544636003. That checks homogeneous screening, not the normal spatial gradient or a stability threshold.

## The decisive failed control

Choose Qs_GL=1.259472656, between GL's finite-wave and uniform thresholds. At T/Tc=.999, the matched impurity-dependent mapping gives xi_GL/xi0=17.23686 and lambda_GL/xi0=22.14921. A32-cell Born calculation over8lambda_GL,8x16 angles,68 frequency nodes and residual1.04e-11 gives **B/Bc=1.439028**, versus GL's **1.214332**. Both microscopic modes are positive, where GL has positive uniform and negative finite-wave modes. This is a failed physical benchmark despite the successful nonlinear solve, eigensystem and Ward checks. Independent real-energy/Matsubara Bc(T) values agree to2.3e-9 relative; they do not explain the18.5% field discrepancy.

The execution path is cellwise-constant gap/potential/Born self-energy in `born_cell.frequency`, implicit Born feedback, cell-averaged `evaluate`, and `cell_stack.Background`/finite-wave assembly. The much longer near-Tc domain made cells large relative to the collision transport scale. Mesh size relative to xi_GL alone was insufficient.

At homogeneous zero current, project the gap Jacobian onto a normal cosine and subtract the uniform gap mass. The measured normal-gradient coefficient must match the existing independent homogeneous Fourier Born response at the same finite gap, temperature and wave:

| Mesh | Cell coefficient | Independent Fourier | Excess |
|---|---:|---:|---:|
| Actual stretched near-Tc mesh |3.941626|.296955|1227%|
| Uniform h/xi0=1, depth16 |.587719|.294880|99.3%|
| Uniform h/xi0=.5, depth16 |.391466|.294880|32.8%|
| Uniform h/xi0=.25, depth16 |.324207|.294880|9.95%|
| Uniform h/xi0=.25, depth8 |.317679|.288802|10.0%|

These are operator sensitivities, not field-error bounds. The same-width depth control and finite-wave Fourier reference separate the mesh effect from the changed physical wave. Uniform gap mass remains.00199964, consistent with2(1−T/Tc). Homogeneous screening agrees while the normal-gradient response does not. The evidence establishes a serious width-dependent continuum-qualification problem; it does not quantify every contribution to the failed spatial field calculation.

In plain terms, the long-domain cells are too wide to capture scattering-mediated variation inside them. Exact integration and an exact tangent of the chosen cell approximation do not make that approximation continuum-accurate. Production equations have not been patched or fitted to GL.

Follow-up: [the exact discrete dispersion and angular streaming fix](CELL_RESOLUTION.md) now predict required widths and reduce the memory barrier. The matched spatial rerun is prepared but unexecuted pending additional compute allocation.

## Shortest next step

**Revise the validation path before another physical sweep.** Use this inexpensive Fourier/normal-gradient comparison to choose a physically resolved mesh and measure its cost, including relevant low-temperature cells. Then repeat one matched spatial GL control with the qualified discretization. The physical wavelength claim stays withdrawn until that passes and competing low-temperature thresholds are resolved. The tiny GL field separation also weakens the case for making wavelength disagreement the central impact claim; the missing finite-kappa scattering curve remains the broader candidate.

The first remedy is to resolve the transport scale and demonstrate observable convergence. If that is too costly, propose a separate, reviewable asymptotic-preserving discretization change; a field rescaling would not repair the gap/current operator. No production fix, converged field uncertainty, publication date or validated material prediction is claimed here.

## Replay and cost

Run the three experiment drivers sequentially with single BLAS threads and the existing normal-pressure/owned-process guard. Raw JSON embeds each executed protocol, source hashes and settings. The dispersion CLI defaults to the first three meshes; `--refine` computes only the additional meshes and `--reference-only` compares retained outputs with the independent Fourier kernel. Existing outputs are protected against overwrite. Historical dispersion outputs embed their executed driver versions; their self-source hashes refer to those snapshots, not later CLI additions.

`nb_wavelength_receipt.json` records the original allocation, inherited charges, all six new guarded commands, terminal costs, verification and remaining allowance. No budget was reset. Eleven focused checks passed; full regression/native-fixture/moment CI is linked in the public PR. No study remains running. The separate laptop cache cleanup is not included in scientific compute costs.
