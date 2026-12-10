# Band7 thermal comparison001 — prospective protocol

Implements the scope and exclusions of BAND7_ANGULAR_RECONSTRUCTION_PLAN.md.
No band6/curvature/physical normalization/conditioning claim. Frozen8.05K rank51
state, operator, original100 energies and original32 fine nodes, qualified64
velocity only. No new gap solution or native offgrid field evaluation.

## Stage1 native extraction

Fresh fine_response_band7.f90 driver, generated unchanged velocity geometry and
nested_velocity_input; fresh objects/executable linked to the qualified serial
QE libraries. Check source/link input identities before and after compilation;
record exact command, build log and output identities. Reuse no old custom
objects or executable. Runtime input closure includes the accepted slice001
and saved cache context. Proposed forecast<45s/256MiB; hard90s/3GiB.

Save100 fine band7 DOS rows (26214400B), shared velocity/curvature (524288B),
three coarse projection fields (2457600B), metadata containing original100
energy/step pairs and q/volume. Read back every signed fine value; compare all
3fields x100energies x512cells x2grids to saved raw cache with the fixed
fine_slice_readback.compare bound2e-12*maxabs+256eps*sumabs per field/energy.
Require exact energy/step/normalization, finite fields and complete native marker.
Additionally the registered slice61 must match the prior fine-slice data exactly.
Only terminal guard PASS plus immutable inputs/output identities qualifies data.

## Stage2 Python contraction

A separate fresh manifest consumes the accepted Stage1 result and its complete
closure. Proposed forecast<60s/256MiB; hard120s/3GiB. Stream one fine slice at a
time; same frozen nodal gaps, native trilinear mappings and signed thermal
weights. All53 complete energies (support-based registration, not held-out)
require coefficient-first replay within128eps*sumabs at each energy/grid before
summing either reconstruction. The integrated coefficient-first sum must replay
the saved complete band7 thermal contribution within the declared allowance.
Recheck absence of a band7 native single-state branch; count all100 energies.

For47 energies lacking complete support (35 in original resolved diagnostic,
12 absent), retain missing_bound=4*beta*exp(-abs(beta*xi))*sum(abs(weights)).
Evaluate with70 decimal digits, inflate by fixed2^-40, round upward including
positive underflow. This is a conservative bound from sech^2(t/2)<=4exp(-abs(t));
no unknown gaps are filled. Sum missing bounds and add512eps*sumabs of supported
thermal terms for the contraction/summation roundoff MODEL. This is not a
transcendental-library accuracy certificate or a gap/discretization error bound.
Report totals, signed differences, paired spreads and these model intervals;
no outcome-size threshold and no requirement that the spread improve.

## Admission and stops

Both stages require separate published fresh run manifests and source gate.
Current prior guarded wall25313.189581293464s / cap26100s; at most210s of hard
runtime proposed here and no cap extension. Charge actuals, including failure,
before admitting Stage2.120continuous normal-pressure seconds, one owned
job/watcher, scoped caffeinate; stop only our process group on pressure, memory
or deadline failure. No automatic retry, threshold widening or more local edge
probes. Build/tests/staging/model work are excluded from the guarded ledger and
are not end-to-end costs. Goal stays open regardless of this diagnostic outcome.
