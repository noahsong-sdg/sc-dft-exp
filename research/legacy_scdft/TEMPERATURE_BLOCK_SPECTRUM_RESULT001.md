# Saved same-side spectra: current fixed inverse fails three2norm criteria

Both entire saved same-side blocks were evaluated, not selected rows. Every
fixed scaling has a block singular norm above1:

| Scaling h | LEFT block | RIGHT block |
|---|---:|---:|
| unit |1.7113453026549736|1.841111818268593|
| gap/thermal |2.5665049267093267|2.6175143137109447|
| quadrature/derivative |1238.38439637879|3846.7743391170634|

For positive h these are norms of diag(1/h_s) U_s C_s D_s diag(h_s).
A complete same-side block is a restriction/projection of the full operator,
so an above1 block numerically excludes that corresponding full2norm sufficient
criterion. No additional cross-side kernel evaluation can make that block
smaller for this same B/h. This does not exclude different inverses/norms or
establish physical solution nonexistence. Ordinary binary64 controls are not
an outward-certified theorem or nonlinear-radius enclosure.

The source computes two thin SVDs without singular-value truncation. Independent
original-factor witness actions at EVERY output state reproduce these norms.
For unit scaling, independently reconstructed image norms are1.711345302654953
and1.8411118182685529. Maximum first-factor orthogonality error across all modes
is2.886579864025407e-15, maximum sampled factorGram error/bound
0.00010567948698400172, maximum original-action error/bound
0.00010751515084636779. Every witness is unit-normalized and all controls pass.
The unit block spectra have2LEFT and3RIGHT singular values above1; this points
to specific low-rank errors rather than just an infinity-row-sum artifact.
It is not a measured full-E spectrum or justification to discard other modes.

The sole guard returned PASS/exit0 after13.951102333609015s/hard90. Individual
peak256376832B (~244.50MiB), sampled group281657344B (~268.61MiB); normal pressure.
No SCTK kernels were evaluated. Entire guard is charged: native total
35781.29081608247s/cap36500,718.7091839175264s remain. Historical11357.646588s
separate;combined47138.93740408248s. Additional staging47.12352020898834s/92241920B,
parent preflight47.39018112514168s/91734016B and terminal recheck
56.52189795766026s/95682560B. Tests/model/publication/quiet waits additional.
No owned native job or watcher remains; Brave/Docker/OrbStack untouched.

Evidence: temperature_block_spectrum001_manifest.json (3357pins),
temperature_block_spectrum001_result.json (3395accepted closure pins), saved
original-factor witnesses and all outputs. Sourceac3323d5eefce1c02adea1cfe9dd059d8fceac8c,
[CI46278619639PASS](https://github.com/noahsong-sdg/sc-dft-exp/actions/runs/46278619639).
Local828tests PASS130.117s,598Python compiled,moment/diffPASS;no separate typecheck.
Mach-O arm64 executable links pinned reference archives, no Accelerate dependency.

## Next reviewable split: assess a block correction before any new kernels

The current inverse's same-side error is exactly E_ss=U_s C_s D_s in the tested
finite algebra. Its entire effect can be studied via the58-dimensional matrix
M_s=I-C_s D_s U_s using only saved factors. If M_s is invertible, Woodbury gives

    T_s=(I-E_ss)^-1=I+U_s M_s^-1 C_s D_s.

For T=diag(T_LEFT,T_RIGHT) and candidate Bnew=T B,

    I-Bnew J = I-T(I-E) = T E_off,

so the same-side defect vanishes in exact arithmetic. This targets the observed
failure without deleting a required term, fitting a norm or rerunning kernels.
It is a PROPOSED candidate, not a qualified inverse or proof that M_s is stable.

Split work into small-system conditioning/inverse and rank-deficient/singular/
nonsymmetric regression controls; then independent application/cancellation and
saved preconditioned-residual checks; only then new cross-block action/norm
qualification if justified. The transformed off-diagonal defect T_s E_st is
not the historical C/P result: additional projected native actions may be needed.
Do not relabel old outputs, assume cancellation survives rounding or infer
fullspace contraction from zero diagonal blocks. A poorly conditioned M_s ends
this candidate before native kernel spending. No new native admission, budget
increase, full sweep or inverse adoption is made by this result.

Physical current/functional interpretation,4K state, grids/reference1% numerical
uncertainty and public cold start remain open. The original scientific goal is
unchanged and not achieved.
