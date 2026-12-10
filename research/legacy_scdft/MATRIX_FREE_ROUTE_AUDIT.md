# Matrix-free route: cost and acceptance audit

The saved-row spectrum changes the next action: do not continue the proposed
six-direction enrichment, and do not replace it automatically with GMRES.
This audit derives costs from four completed material action receipts and traces
the actual operator source. It does not forecast convergence or prove a general
laptop impossibility. Raw values, input identities and projection assumptions are
in `matrix_free_route_audit001.json`.

## What a new iterative solve would execute

At the fixed candidate, Jv = v - A(Dv). `enrichment_action_core.f90` constructs
both distinct kernel orientations, normalizes each with the matching source
weight and destination Z, and contracts a batch of trial vectors. The unchanged
native action drivers generate every tile through the cached phonon/Coulomb
path; they do not retain the full kernel between independent actions. D depends
on the candidate; K/Z/geometry/beta must remain fixed within a linear solve.
Applying the stored low-rank B is cheap relative to regenerating A, but it cannot
turn the measured rejection of I-BJ into a full inverse bound.

Four complete batched passes took 503.86–559.91 seconds; kernel CPU was
445.77–494.35 seconds, about 94.5–95.3% of kernel-plus-contraction CPU. These are
3/9-vector batch measurements, not single-vector GMRES timings. Batch width
therefore cannot be multiplied into a serial iteration speedup. Ten serial
passes at those observed wall costs project to 1.40–1.56 hours; twenty to
2.80–3.11 hours; forty to 5.60–6.22 hours. Those are conditional accounting
scenarios, not iteration requirements, guaranteed lower bounds or measurements.
Temperature changes invalidate reuse unless independently established otherwise.

Memory alone does not rule out a Krylov method. At n=134807, one binary64
21-vector basis occupies 22,647,576 bytes; two flexible bases with 41 vectors
occupy 44,216,696 bytes, before operator/work arrays. At restart40 the analogous
payloads are 44,216,696/87,354,936 bytes. The measured operator process was about
1GiB, rather than a 68GiB dense matrix. Storing both entire kernel orientations
would require 72,687,103,680 bytes; current free disk is also below that payload.
Do not trade normal laptop disk headroom for an unqualified dense cache.

## Why a small solve residual would not close this goal

If a computed correction s has r = H(d0)-J(d0)s, then the missing correction is
J(d0)^(-1)r. Without an independently justified inverse bound, small r does not
bound its size. A constructed direction outside the tested Krylov space can
remain arbitrarily sensitive. Reduced singular values and a happy breakdown
cannot certify the unmeasured complement. An adjoint solve for one response
likewise needs its error and the nonlinear remainder controlled; it does not
remove this requirement. This is the same missing quantity already identified
in `GAP_CONDITIONING_PROTOCOL.md`, not a new tolerance to relax.

The current candidate already passes the registered full stationary residual
thresholds. Another residual-only correction solve therefore has weak value
unless it supplies an independently checkable error/response bound. Do not add
a general solver implementation or spend hours demonstrating only that.

## Decision and concrete next step

No matrix-free material pilot or budget expansion is admitted. Current charged
native time is 25109.819158877097 seconds against 25200, leaving 90.180841122903.
The first safe next experiment is to reuse the existing response cache with the
full-residual-qualified rank51 gap. The published response replay still used
rank38. Compare the same observable/support and two-grid discrepancy, retaining
the separate conditioning, functional and discretization gates. This directly
updates the scientific observable at low cost, without inventing a new solver.
See `RANK51_RESPONSE_REPLAY.md` for the prospective bounded experiment.
