# Randomized conditioning: useful theorem, unresolved material feasibility

Status: read-only route assessment. No computation, admission, certificate or
change to the frozen infinity-norm contraction protocol follows from this note.

The [primary paper, arXiv:0909.4061v2](https://arxiv.org/pdf/0909.4061),
Halko, Martinsson and Tropp, Lemma4.1 (printed page24, PDF page24), gives, for
a fixed real matrix E, independent standard Gaussian vectors omega_i, r>=1
and alpha>1:

    ||E||_2 <= alpha sqrt(2/pi) max_i ||E omega_i||_2

except with probability alpha^(-r). This is a spectral/operator 2-norm bound;
the probes are not normalized to unit length. The lemma and its surrounding
error-estimation discussion were checked in the versioned primary PDF. It does
not certify any niobium calculation by itself.

## Why this does not close our existing gate

The existing [streamed defect route](STREAMED_FULL_DEFECT_ROUTE.md) requires
the induced infinity norm of E=I-BJ and a whole-radius derivative enclosure.
An upper bound q2 on ||E||_2 implies only ||E||_infinity<=sqrt(n)*q2 in general.
At n=134807 active states, this conversion costs about367.16. Thus q2<1 is
insufficient for the existing infinity-norm contraction test. A finite set of
ordinary normalized directional defects, including the saved0.48070172 probe,
is also not this theorem's probabilistic upper bound.

A different Euclidean contraction proof could use q2<1 directly, but would
need its own coherent radius, nonlinear-Jacobian variation, residual norm,
evaluation-error bounds and response-error transport. It would not establish
the existing infinity-norm proof by substitution. An unfavorable bound is an
inconclusive sufficient test, not proof that the gap or response cannot exist.

## Conditions before considering a material pilot

Freeze the exact candidate, operator, inverse and active-state norm before
drawing validation probes. Never use fitting/enrichment probes as independent
validation. Register r, alpha, failure probability and any multiple-test budget
before results. Do not redraw until a favorable answer appears. A recorded
pseudorandom seed supports reproduction; the theorem assumes independent exact
Gaussian draws, so finite PRNG/distribution effects need explicit treatment.

Bound the error of each computed E omega action in the SAME norm and include
that allowance inside the maximum. Merely checking arithmetic agreement on
small controls does not furnish a rigorous material action-error allowance.
Kernel approximation and rounding remain part of that problem. A power-based
estimator would additionally require a verified adjoint action and its own
theorem; neither is available merely because forward actions exist.

Trace and cost a batched full-space action first. Applying r probes separately
would repeat expensive kernel generation; sharing tiles may reduce that cost
but has not been measured for this route. No dense n-by-n matrix is required
by the theorem. Avoid claiming a runtime or memory improvement from that fact.
Source-built small nonsymmetric controls, a low-memory batch pilot, a credible
forecast and explicit admission would precede any material sweep.

Decision: retain as a possible Euclidean proof route, not the next admitted
job and not an alternative label for a missing certificate. Finish the already
admitted2K images and interpret the fresh Ritz result first. Physical-current,
grid, other-temperature and rights-cleared cold-start gates remain separate.
