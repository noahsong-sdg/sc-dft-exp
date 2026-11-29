# Saved measured-field cross-block probes

The block correction is numerically feasible, but its transformed cross-side
error is unqualified. The tempting cheap route U=AQ cannot be silently assumed
for every inherited basis column: stream_occupation_enrichment.py explicitly
requires that input qualification and reports inherited_operator_consistency_verified
false. prepare_temperature_occupation_v7.py subtracts inherited actions from a
new measured field image. That algebra preserves a correct input relationship;
it does not independently establish it. This is a qualification boundary, not
proof that inherited actions are wrong.

Instead use the independently measured complete native occupation-field action
at the accepted2K candidate. The P-field diagnostic already binds the normalized
field phi and native image A phi by hashes. The kernel has zero same-side
blocks. For an explicit input v_t=phi_t/D_t supported on side t, the opposite
output is therefore

    Enew_st v_t = T_s [ (A phi)_s + U_s C_t phi_t ],
    T_s=(I-U_s C_s D_s)^-1.

No inherited relationship U=AQ is required. D must be strictly positive and the
chosen input finite/nonzero; no clipping or division fallback is allowed. A
ratio ||Enew_st v_t||2/||v_t||2 above1 numerically excludes this candidate's
unit full2norm contraction criterion. A ratio below1 cannot certify a full
operator norm. These are two side-supported probes from ONE measured field,
not held-out native fields, a full sweep or independent physical experiments.

block_cross_probe.py streams C contractions and U columns, applies the saved
small inverse and then checks (I-U_s C_s D_s) output=base at EVERY state through
the original factors. It retains vector-sized workspace and no dense state
matrix. It reports reproducible input/output hashes, norms and control ratios;
ordinary binary64 controls are not outward-rounded norm certificates.

The owner requires an accepted resolvent with independent full matrix replay
and invertible blocks. It binds the previous independently checked P-field
report, complete native checkpoint and exact normalized field/image hashes,
matching2K/context/counts/rank and derivative bytes. It checks the entire
accepted closure again after analysis. No gap/inverse is adopted and no native
kernel or historical file is changed. This is additional saved-data
postprocessing, not guarded native spending; actual wall/peak must be recorded.

The exact nonsymmetric fixture uses an arbitrary cross-block A unrelated to U,
closed-form rank-one corrections and known norm ratios. It rejects zero/negative
D and a corrupted inverse through the original-factor identity. Parent tests
reject sampled-only or singular records. The source is preferable to a basis
probe because its measured action does not require the inherited qualification,
and preferable to a fresh sweep because it can exclude this route with data
already paid for. Below-one probes still leave the expensive question open.

Native total remains35790.71774099892s/cap36500;709.282259001076s remain.
No native admission or cap increase. Source/public CI before real readback.
Brave/Docker/OrbStack and unrelated studies untouched. Physical current,4K,
grids/reference1% uncertainty and public cold start remain open;goal incomplete.

Source gate: focused2tests PASS0.035s (including final owner rejection test);
full suite833tests PASS131.882s before that final owner test was added.
All605research Python files compiled with py_compile(doraise=True);
moment_refinement.py and git diff --check PASS. Public CI will run the complete
final834-test set. No separate typecheck is configured. Real material analysis
has not run; no resource claim beyond earlier accepted results is made.
