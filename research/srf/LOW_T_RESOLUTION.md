Follow-up: [the matched clean/scattered64-cell batch](MATCHED_WIDTH_CONTROLS.md) is complete; it retains32.964mT uniform-fold suppression with one matched positive finite-wave control. The original pilot below remains unchanged.

# Low-temperature spatial-resolution pilot

## Decision

Continue with matched 64-cell clean/scattered crossing controls before extending the scattering curve. The ell/xi0=1 unstable endpoint survives halving every cell width. This is a successful feasibility pilot, not accepted Bsh or validation of the approximately32.7mT suppression.

## Fixed-input result

At T/Tc=.2, intrinsic clean kappa=.73109236, Gamma=pi/2 and surface Qs=1.82, retain the10xi0 domain,24x48 angles,68 Matsubara nodes (prefix8, cutoff8192), material constants and boundary conventions. Interpolate the saved32-cell profile only as a Newton guess; independently reconverge all transport and backgrounds.

| Cells | Field (mT) | dB/dQs (T) | Uniform lowest eigenvalue |
|---|---:|---:|---:|
|32|242.536445993|-.01039038037|-.002293217107|
|64|241.895592123|-.01284782181|-.001404946212|

The field changes by-.640853870mT (-.26423%). The uniform mode remains negative, with one negative eigenvalue. Its shift+.000888271 is an observed sensitivity, not an error bound. Both states are on a negative-field-slope branch: their fields do not bound Bsh. Finite-wave calculations were correctly skipped after the uniform instability witness. No statement about an earlier finite-wave instability follows.

## Verification and provenance

The64-cell background residual is5.5752e-11; maximum final Born residual4.7451e-12; work-weighted asymmetry1.0357e-16; eigenpair residual6.4945e-15; eigenvalues have zero imaginary part. Source and seed SHA256 values match the current files. The sole production-source difference from the saved32-cell run is the previously tested exact angular-streaming memory change in born_cell.py; no physics code changed for this pilot. Algebraic closure is distinct from spatial convergence and physical accuracy.

Raw state: `nb_scattering_width_ell1.json`; original baseline: `nb_scattering_joint_ell1.json`; resource receipt: `nb_scattering_width_ell1_receipt.json`; allocation: `nb_low_t_resolution_allocation.json`. Existing driver seed/configuration/interpolation regressions pass (4 tests); the final commit's repository CI supplies the full regression/native-fixture/moment-replay gate.

## Cost and fastest next decision

The complete point cost2273.222s (37.887min), sampled peak process-group RSS115.625MiB, exit0, guardPASS. Three full transport evaluations cost778.139,748.855 and745.956s, versus about157s each at32cells. No finite-wave transport was required. This demonstrates feasible laptop memory and materially higher runtime; it does not predict an entire curve's cost tightly. Existing environment sufficed; no dependencies or physics code were changed, and no unrelated processes were stopped.

The new3000s allocation leaves726.778s (12.113min); historical balances remain unchanged. Do not spend the remainder on a likely incomplete clean positive-state/wave control. Next obtain matched clean and ell1 positive/negative surface-momentum endpoints at64cells, with selected finite-wave checks on positive states, then compare field folds and mesh shifts. Reuse this completed endpoint. A rough extrapolation gives approximately13min per scattered zero-wave evaluation and potentially twice that for finite-wave transport; Newton evaluation counts and clean costs remain unmeasured at64cells. Plan several hours for a matched batch, with a measured pilot before promising completion; quantitative continuum/global-wave qualification remains beyond that batch. No full-map or publication-delivery estimate is justified yet.
