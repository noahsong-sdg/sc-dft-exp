# Feasibility decision: revise the comparison before more certification

2026-11-30. This phase reached an evidence-backed feasibility decision, not the
original reliable-response goal. Recommendation: **REVISE**. Reusing microscopic
gap inputs makes response evaluation cheap on this Mac. The current evidence
supports further inexpensive model/convergence tests, but does not justify
another expensive gap-conditioning campaign or a claimed physical anisotropy
result. In particular, prioritize the near-transition state over elaborate2K
certification if the objective is to distinguish anisotropic from isotropic response.

## Actual paired result

The existing2K rank58 and8.05K rank51 states share native8-cubed angular cells,
band/cell/side labels, energy nodes and integration geometry. Each retains its
OWN beta and gap; the2K state is not an8.05K rescaling. Both have previously
passed full native stationary-residual tests, without a conditioned gap-error
bound. The comparison shares bands, signed velocity-second/curvature moments,
volume, support, normal subtraction and scalar current functional. It changes
only the gap passed to that functional. No new K/Z or kernel evaluation.

The constant alternative is the positive-dk weighted RMS absolute gap pooled
across BOTH shifted estimates within |xi|<=kBT, imposed at every represented
state. Its amplitudes are1.421328564meV at2K and.155834573meV at8.05K. It is an
explicit prescribed alternative, not an independently solved isotropic SCDFT
system. Mean-gap and2kBT-window choices are reported as sensitivity controls.

A more specific isotropic control pools gap squares at each EXACT energy across
cells/bands, preserving the energy profile. Unique-energy single states stay
unchanged; this is not a complete continuum isotropization. A second version
pools within each shifted estimate to preserve its own energy-profile amplitude.
Neither construction is fitted to the response.

Below uses64-fourth-order velocities evaluated at the original32 nodes; columns
are separate shifted quadratures, NOT spin components and NOT error endpoints.
All responses are scalar code slopes S_R in the declared Ry/Bohr conventions.

| Temperature | Gap field | Shift1 | Shift2 |
|---|---|---:|---:|
|2K|anisotropic|.008837701950816316|.008835985181299438|
|2K|constant RMS|.008829175888412947|.008829171594046212|
|2K|energy-profile isotropic RMS|.008838976772561003|.008838971448257650|
|8.05K|anisotropic|.00011102736416628256|.00010791669906579990|
|8.05K|constant RMS|.00009448117608390626|.00009448113532631777|
|8.05K|energy-profile isotropic RMS|.00010751587442138989|.00010751581427338460|

For(anisotropic-alternative)/alternative, constant-gap contrast is+.09657%/
+.07717% at2K and+17.5127%/+14.2204% at8.05K. Preserving the energy profile
changes it to-.01442%/-.03379% and+3.2660%/+.3729%, respectively. Pooling per
shift instead gives-.01565%/-.03254% and+2.8450%/+.7855%. Therefore the large
constant-gap contrast does not isolate angular anisotropy; much comes from the
changed energy profile. Remaining angular contrast depends materially on shifted
sampling. No statistical significance, physical discovery or1% accuracy follows.

Normalized8.05K/2K response is.01256292244/.01221331825 anisotropic,
.01070101868/.01070101927 constant-RMS, and.01216383719/.01216383772 energy-profile
isotropic. These are two-temperature diagnostics, not a validated temperature curve.

## What the controls do and do not establish

* Replays reproduce all four previous anisotropic end-to-end values (2temperatures
  times original/refined velocity caches), within2e-14 relative. All input hashes
  checked. Entire active support retained, with the native single-state branch.
* Changing32-second to32-fourth velocity changes absolute2K slope about+8.98%;
  refining that stencil to64 changes it about-.462%. Yet paired contrasts are
  stable: constant contrast near2K stays.076-.097%; energy-isotropic contrast
  near8.05K is.243-3.307% across all three stencils. Common errors can cancel
  in paired contrasts, so an8.98% absolute sensitivity alone does not disprove
  a smaller paired effect. This is observed cancellation, not an error bound.
* Anisotropic shifted-grid spread isabout.0194% at2K and2.84% at8.05K. The latter
  is comparable to the energy-preserving contrast, while the isotropic response
  has almost identical shifted estimates. Small shifted spread is not independent
  convergence evidence. Existing imposed-gap32-to48 response-grid change is+5.52%,
  not a matched actual-gap error bound.
* Expanding the constant-gap definition to2kBT reduces8.05K contrast to5.5433%/
  2.5863%; using the mean rather than RMS gives18.3820%/15.0654%. These demonstrate
  definition sensitivity, not numerical error bars.
* A uniform+1% gap perturbation changes the8.05K anisotropic slope byabout+1.993%,
  versusabout+.008-.009% at2K. This is a sensitivity direction, not a solver-error
  bound. Prior rank38-to51 response changes were onlyabout4ppm on the same
  represented problem; they do not control omitted gap directions or grid error.
* Existing refined2K omitted-support bounds(.0328%/.0417% of slope) are already
  comparable to its energy-isotropic contrast. They cover stored-functional
  missing support only, not total physical/discretization uncertainty.

## Physical validity boundary checked early

The implemented current is the frozen-band, intraband, auxiliary-gap scalar
Q->0 response with normal-state subtraction. Zero-gap outputs are exactly zero;
existing independent parabolic density/normal-fluid and energy-unit controls
pass. The existing periodic varying-gap/free-energy controls support this declared
functional's sign and factors. A constant-gap velocity formula cannot simply
accept Delta(k): its independent anisotropic form needs the gap-gradient term.
The present curvature formula retains that dependence implicitly.

The paper's Eq11 explicitly fixes K/Z in Q; Eq14 subtracts the normal current;
Eq17 and supplementS23-S24 define the auxiliary current. S19 supplies the pair-Q
London relation. Rechecked [primary paper v2](https://arxiv.org/html/2603.05123v2)
on2026-11-30. This supplies conventions, not an independent material validation
of our results. Local source/derivation details: RESPONSE_PATH_REVIEW002.md,
CURRENT_IDENTITY_FINDING.md, CURRENT_UNIT_CONTROL.md and LATTICE_CURRENT_RESULT001.md.
The historical released-current normal-reference defect is documented; agreement
with that uncorrected implementation would not validate the corrected expression.

S_R has energy/length dimension before e/hbar conversion. With Q in inverse
Bohr, beta in inverse Ry and volume in Bohr cubed, the conditional conversion is
lambda^-2=4*pi*alpha^2*S_R/a0^2. No material length is reported. No additional
spin factor, guessed1/(1+Z), electron-phonon mass factor or fit to experiment is
introduced. Z affects the gap solve and is not a separately supplied current
vertex here. State-dependent vertices, interband/geometric terms and the frozen
kernel approximation could invalidate a physical interpretation or alter paired
contrasts; a scalar unit factor cancelling from ratios does not remove them.
The historical tiny-Q/full48 selector and native support remain model/geometry
caveats. Raw moments precede selector averaging, so the cache label alone does
not invalidate their directional content; it also does not qualify all omitted
support or current physics. No matched independent Nb anisotropic response has
been established. The8.05K state is close to the paper's calculated8.09K Tc;
its gap sensitivity is especially consequential.

## Cheapest missing dependency tested

The available finer48/64 fourth-order RESPONSE caches exist, but cannot directly
consume the old gaps through the exact mapper. A.32s/184.69MiB read-only audit
checks their recorded hashes and fails with `Changed single-state assignment`.
Their energy nodes differ (max8.0387e-5/9.5595e-5Ry, chiefly far from EF), weights
and support change. Only701/724 new resolved labels exactly match old gap labels;
48has54642/55938 and64has55097/57580 unmatched resolved labels. Exact-label
counts alone are not a size-of-error estimate: near-EF node changes are small.
This is a gap-transfer dependency, not evidence that finer response is impossible
or that expensive microscopic regeneration is needed just for a frozen-field test.

**Next decisive test:** transport the declared frozen gap field to those existing
response caches using explicit cell/band/side energy interpolation, comparing
linear and nearest-node choices and reporting extrapolated/new support separately.
Verify coarse-node recovery and normal/constant-gap controls. Compare the
ANISOTROPIC-minus-energy-isotropic contrast across32/48/64, not only absolute
slopes. This can use existing files, no equilibrium kernel sweep. A provisional
budget is<=60s/256MiB for that saved-data pilot after the small adapter is checked;
this is a stop cap/forecast, not a measured bound or accepted transfer error.
If new-support/transfer sensitivity is comparable to the contrast, do not escalate
conditioning; first choose a controlled field reconstruction/support treatment.
A fixed-energy export is an alternative if transfer cannot be made informative.

A stable, sign-consistent near-Tc contrast exceeding observed transfer/grid/gap
sensitivities would support further work toward validation. Disappearance, sign
instability or persistent sensitivity comparable to the contrast would overturn
that case and support pivoting to a response-method reliability result. Such a
result still would not complete the original physical-response objective.

## Actual cost, setup, checks and remaining estimate

Final nine-gap-field/six-context replay:5.36s whole(5.32055s internally),
219201536B(209.05MiB) peak RSS,zero swaps; input hashing/loading included.
Earlier informative pilots4.54s/197.86MiB and4.99s/211.28MiB,zero swaps, additional.
Support audit.32s/193658880B,zero swaps. Scripts/readback/source review and
publication are additional untimed workflow overhead. No energy measurement.
No new kernel, guard, native build, budget expansion, app or system setting change.
Brave/Docker/OrbStack/unrelated workloads untouched; normal pressure observed.

Final replay pins51289994B(~48.91MiB) of existing inputs, with15979B derived JSON.
This is incremental reused-input storage, NOT total project/cold-start storage.
Historical cache exports cost37.28/43.81/36.39s andabout126.5-197.9MiB, excluding
source build, band retrieval and previous microscopic/gap setup. Public cold-start
input/basis acquisition rights and complete setup cost remain open. Only our
code and derived summaries/hashes are published, not third-party input payloads.

Focused new tests5PASS, existing parabolic normalization3PASS.123s, existing
linear-response4PASS; two touched Python files compile; whitespace checkPASS.
No full-suite rerun: the unrelated prior suite was stopped at139.99s/83656704B/
zero swaps on redirection and is recorded INTERRUPTED, not passed. Its already
running public CI for old adapter4b237a9 finished successfully; no new source
qualification is inferred from that old run. New analysis uses focused checks
and skips the automatic broad CI per this phase's efficiency instruction.

351material receipts unchanged:41706.9638246228/42000s new guarded time,
293.0361753772013s remaining; historical11357.646588291973s separate. The saved
analyses here are additional overhead, not unreported kernel time. No owned
calculation/test process remains.

The next transfer/grid pilot is plausibly laptop-cheap, as measured replays are
seconds and caches are already present. There is NO defensible total work or
compute estimate yet for the ORIGINAL validated goal: controlled angular
microscopic convergence, actual8.05K/2K conditioning, missing4K, independent
material-current validation and rights-cleared cold start remain unclosed.
Released interactions are8-cubed; finer electronic response caches do not supply
finer two-sided electron-phonon/Coulomb interactions. Do not extrapolate our
five-second replay to a new-material SCDFT study or promise completion in two weeks.

Reproduce the main existing-input pilot from repository root:

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3.13 research/provisional_response_comparison.py /tmp/new-provisional-result.json
python3.13 -m unittest discover -s research -p test_provisional_response_comparison.py -v
```

Authoritative outputs: provisional_response_comparison003_result.json,
provisional_response_support_audit001.json and provisional_feasibility001_checks.json.
Intermediate runs and interrupted-suite logs remain local under
raw/provisional-feasibility-001; none are treated as accepted physical calculations.
