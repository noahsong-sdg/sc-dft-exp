# 2 K full-native residual trace and source split

Candidate002 is accepted only in the rank51 projected nonlinear equations.
The necessary next test is R(delta)=-K chi(delta)/(1+Z)-delta using all
66867x67940 native pairs, both nonsymmetric orientations, actual2K beta/Z,
and the first prescribed candidate (the second independently agrees1.14e-12).
Original residual requirements remain Rinf<=1e-10Ry and RMS(R)/RMS(delta)<=1e-5.
A completed application can legitimately fail these numerical requirements.

Existing nonlinear_map_probe.f90 sets beta to8.05K. Its full-map branch also
applies four vectors for finite-difference/Jacobian controls. Reusing that binary
would check the wrong temperature; changing pinned sources would invalidate old
manifests. The new path must be separately versioned. In plain terms, a good
answer to the small problem still has to satisfy every equation in the large one.

Small source slices: (1) strictly read current candidate payload/temperature/
context/support and form finite2K nonlinear occupations; (2) initialize native
geometry and qualified2K Z, apply one vector with ordered64row tiles and existing
rank1 checkpoint storage, uncached selected sums in both orientations; (3) owner/
independent readback and prospective runtime admission. No historical code edit.

Slice1 loads only the two saved candidate gaps and rank coefficients (about2MiB),
not the110MB Q/U basis. Its native input geometry is supplied by the already
verified initializer; it checks matching counts, nx, beta, operator context,
Fermi window, finite payload, zero padding, positive supported Fermi gaps,
nonzero means and registered cross-start agreement. Independent Python full
candidate acceptance/provenance is still required by the eventual owner. The
reader cannot independently prove nonlinear coefficient convergence from metadata.
Occupation formula is dk*delta*tanh(beta*hypot(xi,delta)/2)/(2*hypot(xi,delta));
the zero-energy value is zero. Test stable exponential equivalents and the
linear-weight/occupation-ratio identity, including zero energy and padding.

This source split keeps the numerical algorithm unchanged and avoids loading
unneeded Q/U or four derivative vectors. It is preferable to relabeling the old
temperature or writing another full operator implementation. No measured overall
memory improvement follows from this allocation trace.

Resource decision remains OPEN. Only1150.000635541193guarded seconds remain
under30000s. Prior8.05K map took688.877349s plus36.779333qualification;2K
rank51 images took2015.69s including repeated initialization. Neither directly
predicts a new single-vector full pass. A pilot/segmentation forecast and source
CI must fit remaining time with stop conditions before material execution.
No cap increase, automatic retry, altered residual threshold or runtime is
admitted by this trace. Full-space conditioning and physical response remain open.

## Bounded execution design to qualify next

Prefer one native initialization per job, not nine separately initialized image
segments. A rank1 pass can write ordered unnormalized checkpoints every8192rows
(~1.09MB each), while retaining only a64row pair tile and one full accumulated
vector. On a guard stop, report the last complete checkpoint without promoting
an incomplete residual. No resume is automatically admitted. The kernel remains
the existing nonsymmetric tiled native pair implementation, not a low-rank map.

First source-qualify direct128rows versus64+64 in the same initialized process
and require bitwise final checkpoint equality plus independent uncached selected
sums. Then, only after a separate bounded scientific-value decision, consider
one complete pass with a deadline supported by that pilot and historical full
pass. The1150s remainder must cover qualification and production failures too.
This design avoids roughly eight repeated cold initializations; actual time and
memory benefit must be measured. Proposed internal checkpoints are not yet
implemented or admitted. Candidate input reader alone does not run a kernel.
