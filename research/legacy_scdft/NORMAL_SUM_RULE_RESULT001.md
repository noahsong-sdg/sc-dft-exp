# Material normal-state band sum-rule diagnostic001

The stored quadrature has a nonzero defect in the periodic normal-band integration-by-parts identity. Independent cache/assignment readers and a separately grouped thermal contraction reproduce all six measured defects within1.735e-18. This is evidence about the diagnostic, NOT a bound on stiffness error or a physical Ward-vertex violation.

For smooth periodic band xi(k), v=dxi/dkx and h=d²xi/dkx²,

    integral d/dkx[v*tanh(beta*xi/2)] = 0
    integral [beta*v²/4*sech²(beta*xi/2) + h/2*tanh(beta*xi/2)] = 0.

The code half-shift conventions a=v/2,b=h/8 give the corresponding normal reference N=integral[beta*a²*sech²+4*b*tanh]. This continuum identity requires a compatible full periodic measure/derivative. Finite-difference and mixed energy/cell quadratures need not obey the derivative product rule exactly.

## Complete declared discrete calculation

At2K,beta78943.75620101669Ry^-1, include ALL signed raw energy nodes for cached bands6/7, not only positive/assigned support. Add the other24bands through their actual singleton assignment xi/dk/dxq/d2xq on each shifted cell grid. Each singleton band has512states;12288states pergrid. This matches the declared hybrid response measure; it does not reconstruct missing continuum states. Raw cache integrals are identical across the two sides in these sums, while singleton sampling differs.

| Derivative case | N, side1 | N, side2 |
|---|---:|---:|
|32second|−0.0002962090912937482|−0.009544012552110803|
|32fourth|+0.0004359779348974807|−0.008811825525919572|
|64fourth|+0.0003949551094825204|−0.008852848351334533|

The normal paramagnetic component changes0.00815547115 ->0.00888765817 ->0.00884663535. The signed raw curvature component is−0.008622826411396056 for every case/side. Singleton contributions remain+0.0001711461725192527/−0.0090766572882978. Their side difference is about−0.0092478. The velocity refinement did not refine those singleton curvature contributions; this is consistent with the already declared support-only velocity replacement. Largest individual singleton band totals are recorded in validationJSON, so their cancellations remain inspectable.

## Owning execution path and interpretation

velocity_moment_probe.f90:80–98 bins fine-grid d_et² and d2_et with signed DOS/interpolation weights. It dumps raw moments at116 before symm_dosk at119–120. response_assignment_dump calls native store_d3k separately. In pinned sctk_ini_delta.f90:548–564, the singleton branch samples et,d_et,d2_et through interpol_indx at shifted coarse-cell coordinates and assigns dk=1/nqbz. calc_d_xi_q builds derivatives on the fine periodic grid. Thus this hybrid sum is not the exact full fine-grid periodic product-rule integral.

Verified facts are the stored sums, matching accepted cache identities, native branch/source path and repeated singleton totals. Inference: coarse sampling/interpolation, derivative/product-rule and energy quadrature deserve separation before using integration-by-parts as a material reference. This diagnostic alone does not isolate their individual contributions or diagnose a source bug. No normalization, state weight, derivative or code was changed.

The corrected response is a superconducting-minus-normal reference. It vanishes at zero gap algebraically, even when N above is nonzero. Deep-band terms can therefore cancel out of that difference. A large N cannot be assigned as an additive response error, used to renormalize stiffness, or compared to experiment as a prediction. Likewise, the small paired-grid spread of a subtracted response does not prove the full discrete normal sum rule. A velocity-only independent reference on this discrete measure must account for its quadrature/product-rule residual rather than assume the continuum identity is exact.

Decision: retain the corrected normal subtraction and qualified raw-moment route. Do not launch another gap-conditioning sweep to repair this diagnostic; it is independent of the gap. Before accepting a material conventional-reference comparison, distinguish same-measure reference subtraction from continuum integration-by-parts and explicitly check the singleton/fine-grid mapping or bound its effect on the subtracted observable. The prior small SINGLESTATE RESPONSE (superconducting minus normal) remains valid in its stated fixed-state scope; it is not contradicted by these much larger separate normal terms.

## Verification and costs

Primary12.09s/70385664B (~67.13MiB), independent8.60s/103006208B (~98.23MiB); zero swaps. The independent existing strict reader temporarily materializes assignment arrays; its128MiB forecast was met. Primary streamed raw fields. Every stored-term exact Fraction sum agrees with fsum within one ulp; independent combined-terms/cosh thermal and perband grouping replay agrees within64eps*absolute-term-sum (largest observed difference1.735e-18). These are floating diagnostics; transcendental error is not interval-enclosed.

All twelve cache/assignment SHA256 identities were matched to their existing accepted result maps before execution, then4721pins checked before/after. The initial prospective draft referenced an older32second root; corrected to accepted response-moment-cache-001 before any run. Public prospective recipe/manifest byte comparisons passed. git diff --check PASS. Production source unchanged from b7298cd/CI46429703286; no full1092-test rerun for this data/docs publication, no new bug fix to test. All handles20875/6044 terminal0; no live owned job.

No SCTK kernels/native helpers/new guard receipt/cap increase. Guard346total41616.82373191463s of42000 remains,383.1762680853717s headroom. Saved analyses, source review, model and publication costs are additional. Brave/Docker/OrbStack untouched. Scientific goal remains incomplete: conditioned equilibrium,4K, grids/derivative error, physical current approximation/matched reference and public cold start are still open.
