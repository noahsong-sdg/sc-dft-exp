# A state-dependent conditioning metric is excluded

The proposed natural state weight also fails for the PRIOR fixed corrected
inverse Bnew. Exact saved-data witnesses give

    ||H^(1/2) (I-Bnew J) H^(-1/2)||2 > 7.8.

This rules out a contraction certificate with this Bnew and this exact H. It
does not exclude other metrics, other inverses, multistep methods, an equilibrium
root, or a physical response. Unlike the earlier constant-two-side result, this
tests a genuinely state-dependent weight; it is not a universal diagonal-metric
exclusion. Stop spending on proving contraction for this candidate.

The candidate H is the exact positive binary64 evaluation of
(1+Z_j)*dk_j*D_j*w_j, with w=tanh(beta*abs(xi_j)/2)/(2*abs(xi_j)) and w(0)=beta/4,
at the actual 2 K rank58 state. Its range is1.4698037590976963e-12 to
0.0581853471158944. This weight would symmetrize a reciprocal kernel's linearized
operator. The actual kernel is not assumed reciprocal. Any positive chosen H
still defines a valid norm; no certified transcendental evaluation is required
to DEFINE this particular stored H. This does not enclose nearby metrics.

For a nonzero selected output vector z, y=z^T E and E=I-Bnew J,

    ||H^(1/2) E H^(-1/2)||2²
      >= (sum_j y_j²/H_j) / (sum_j z_j²/H_j).

The identity yH^(-1/2)=(z^T H^(-1/2))*(H^(1/2)EH^(-1/2)) and the operator-norm
inequality prove this lower bound. Accepted complete projected columns enclose
y for the exact stored z=U*S. Rows2 and18 give squared-norm lower displays
61.51647451982358 and0.3600823208078258. The first is sufficient: the exact
rational numerator exceeds (78/10)² times its denominator. A failing sufficient
upper estimate is not being mistaken for a norm lower bound.

[Result](state_metric001_result.json) holds exact dyadic numerator-lower and
denominator-upper sums and the original unweighted z² controls. Each z_j is
reconstructed as an EXACT dot product of stored original U and transform entries,
with its own side's support. Every projected row includes all134807input columns;
no sampled-vector claim or output Gram normalization assumption. Unweighted
row squares also lie under the accepted Gram upper, checking the layout.
Original parent covers16896exact entry controls and two full saved replays.
All accepted parent pins and sourceCI are rebound before/after the audit.

[Independent validation](state_metric001_validation.json) fully reproduces the
sums using a distinct struct-based binary reader,128column tiles and exact
integer superaccumulation for U*S. Main implementation uses array tiles256and
Fraction-per-product. Both exact numerator and denominator sums agree; rational
inequality norm>7.8 passes. Validation separately rebinds the relevant accepted
parent, state, original U, projected payload and recipe bytes before/after.
No new kernels or production source changes were needed.

Prospective main recipe/manifest downloaded-byte verified atff9efb7 before
execution. Main handle62298 terminal0:24.34s/44646400B (~42.58MiB), zero swaps;
internal24.276453s/44630016B. Prospective validation/result bytes verified
at0ab3c76 before independent execution. Validator handle62359 terminal0:
6.42s/80347136B (~76.63MiB), zero swaps; internal6.335434s. These are additional
unguarded analysis costs. Recipe syntax compilation and final git diff --check
pass. No production source/build change or separate configured typecheck;
producer's exactbd427e7/CI46380941733SUCCESS qualifies its stored intervals,
previous local1050tests/713compile/momentPASS recorded in its manifest.

345whole guarded receipts remain41427.595098789316/cap42000s;
572.4049012106843s headroom, historical11357.646588291973s separate.
No retry/cap increase, live study/watch or persistent worker. Brave/Docker/
OrbStack/unrelated processes untouched. Model/publication/setup/check costs
are extra and no accepted-result energy cost is claimed.

The next conditioning route needs a changed inverse, a genuinely different
metric with a justified screening test, or a multistep certificate. Merely
finishing nonlinear remainder bounds cannot rescue an already excluded q0 for
this choice. Any native action must first have a route to a sufficient full-space
upper bound and fit the remaining budget; none is admitted here. Current,
4 K, matched reference, derivative/grid accuracy and rights-cleared public cold
start remain open. The actual scientific objective is incomplete.
