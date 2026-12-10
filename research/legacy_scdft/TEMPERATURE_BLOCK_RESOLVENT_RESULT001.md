# Saved block correction is numerically feasible, not yet qualified

Both complete saved same-side small systems are invertible with modest measured
condition estimates. Independent replay of ALL3364 entries per matrix, both
inverse products and original-factor correction identities at EVERY state pass.

| Control | LEFT | RIGHT |
|---|---:|---:|
| M one-norm |5.154425149656316|5.200890269797058|
| LAPACK reciprocal condition estimate |0.03999525865925808|0.03938474415177271|
| inverse one-norm |5.211362306642292|5.1835978176843565|
| largest two-sided inverse error |2.9710289297526525e-15|1.5543122344752192e-15|
| full M replay maximum error/bound |0.000155362031501127|0.00018185315410350908|
| every-state identity maximum error/bound |0.00003411048884356264|0.000012805033614376341|
| corrected B R infinity, Ry |1.8485514741136326e-11|1.5338821683878654e-11|

Combined corrected residual infinity is1.8485514741136326e-11 Ry, compared with
old B R1.6824954557284406e-11. This is not a smaller residual or an accepted
solution-error estimate. No candidate gap was shifted, inverse adopted, SCTK
kernel evaluated or physical observable accepted. LAPACK estimates and ordinary
binary64 controls do not constitute rigorous conditioned error bounds.

The tested candidate T_s=(I-U_s C_s D_s)^-1 is implementable using saved factors.
Its exact algebra cancels same-side error for Bnew=diag(T_s)B. The transformed
cross-side defect remains unqualified. Stable small matrices alone cannot
establish full-space contraction, nonlinear radius, equilibrium error or response.

Guard PASS/exit0 in9.426924916449934s/hard90. Individual peak193740800B
(~184.77MiB), sampled group53248000B (~50.78MiB); these are different sampled/
process resource measures, not additive. Whole guard charged. Native total
35781.29081608247 ->35790.71774099892s/cap36500;709.282259001076s remain.
Historical11357.646588s separate;combined47148.36432899892s. Parent preflight
52.72381179081276s/95207424B, staging53.231503709219396s/95240192B and independent
terminal full replay100.01644524978474s/99368960B are additional, as are tests,
quiet waits, model and publication. No owned native job/watcher remains.
Brave/Docker/OrbStack and unrelated workloads untouched; normal pressure.

Evidence: temperature_block_resolvent001_manifest.json3404pins;
temperature_block_resolvent001_result.json3423accepted closure pins. Public
admission7671cba preceded launch. Source05d43ee1c9d8787ea1b0e5cb22a65f22b045d104,
[CI46280348412PASS](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46280348412).
832localtests PASS130.616s;602Python compiled,moment/diffPASS. Reference static
BLAS/LAPACK, Mach-O arm64 executable, no Accelerate dependency. Raw sampled
readback remains unchanged; separate independent_full_matrix_recheck records
the complete recheck. Frozen historical source/results remain intact.

Next examine saved full native basis actions before spending on new kernels.
With the explicitly verified relationship U=AQ and positive D, each saved
column gives a cross-side probe v_t=Q_t[:,j]/D_t and A_st D_t v_t=U_s[:,j],
because A has zero same-side blocks. Thus

    Enew_st v_t = U_s M_s^-1 (e_j+C_t Q_t[:,j]).

This identity could test transformed cross-side error on saved directions,
without new kernels. It is a proposed diagnostic only: the owning action
normalization/provenance must first establish U=AQ in exactly this convention;
finite/positive D, numerator/denominator norms and original-factor actions need
independent controls. Individual probes below1 cannot qualify the full operator.
Do not relabel old P/C or assume a new full norm. No further native action,
budget increase or inverse adoption is admitted by this result.

Physical current/functional interpretation,4K, grids/reference1% uncertainty
and public cold start remain open. The original scientific goal is incomplete.
