# What zero-momentum gap verification cannot determine

This is an identifiability boundary, not a new correction, numerical pass or
reason to stop the admitted image sweep. Physical current qualification remains
open. The source/version inventory is current_functional_identifiability001.json.

## Verified source statements

The inspected finite-momentum SCDFT preprint holds K/Z fixed in Q (Eq11 and
nearby discussion), uses auxiliary Kohn–Sham amplitudes for current (S21–S24),
and evaluates displaced-band velocities (S73–S78). These are specified model
choices. Its Eq8 defines the gap-equation Z through an anomalous-density
derivative; that definition is not an electromagnetic vertex identity.
[Methods version2603.05123v2](https://arxiv.org/html/2603.05123v2).

The separate current-density functional construction takes transverse
paramagnetic current as an independent variable. Its effective vector field
contains a derivative of Fxc with respect to that current (SecV.2), and its
reference system is chosen to reproduce current as well as other densities.
This audit inspected the two-author2016 arXiv version; it does not assert
identity with the later three-author2017 publication cited by the response
paper. [Full derivation1610.00109v1](https://arxiv.org/html/1610.00109v1).

The independent uniform-electron GW0–Eliashberg benchmark distinguishes
frequency- and momentum-derivative contributions to effective mass (Eq28).
It is not a Nb current calculation or a justification for multiplying our
response by a scalar1/(1+Z).
[Benchmark2508.13779v1](https://arxiv.org/html/2508.13779v1).

Locally inspected owning paths: QE/SCTK sctk_broyden.f90:150–225 supercurrent
contracts xi,delta,dxq,d2xq,dk,beta, volume and Q. It has no separate supplied
current-functional derivative. Our linear_response.stiffness contracts the
same fixed-band/gap scalar limit. Z enters the equilibrium gap problem, not an
independently qualified response field in these contractions. This local fact
does not prove that every physical interaction effect is absent or quantify
an error in the published approximation.

## Explicit logical counterexample, with its boundary

Consider a homogeneous periodic, single-component coarse-grained superconducting
amplitude eta with phase theta. Define gauge-invariant pair momentum
q_s=grad(theta)-(2e/hbar)A and add a term to a candidate free-energy model:

    delta f_c = (c/2) |eta|^2 |q_s|^2.

Here c is a new gradient coefficient, not a fitted parameter proposed for this
study. At q_s=0 this term and its first amplitude derivative vanish. Every
uniform-amplitude zero-momentum gap equation is therefore unchanged for all c;
so are its uniform-amplitude derivatives. Yet the phase-twist curvature changes
by c|eta|². For a stable baseline, choosing any additional c>=0 preserves
stability while changing that curvature. The expression is gauge invariant
because q_s is. This elementary model counterexample is not a microscopic
SCDFT functional derivation or a numerical estimate for Nb. In a real crystal,
eta denotes the long-wavelength envelope; it does not replace the full
intra-cell anomalous density by a spatial constant.

Inference: zero-momentum equilibrium data alone cannot identify an unrestricted
gradient/current functional. One must additionally specify and justify that
functional, derive its relevant derivative, or validate against a matched
independent response calculation. Fixing the interaction kernels in Q is an
additional approximation that closes a model, not something established by a
small Q0 gap residual. This argument does not show that the fixed-kernel
approximation is inaccurate; its size remains unknown.

## Consequence for the active goal

Continue the admitted2K images and bounded fresh-mode check: they are required
for an equilibrium calculation in the specified SCDFT model. Keep its numerical
error separate from uncertainty in the physical functional. Do not declare the
registered1% numerical tolerance met from residuals or synthetic identities;
quadrature/conditioning still fail to close it. Do not interpret even a future
1% numerical result as a1% physical-accuracy certificate. Do not add a guessed
mass factor, tune to a penetration-depth experiment or silently substitute a
uniform-gap formula for the anisotropic auxiliary-gap response.

Before further expensive response allocation, require a recorded mapping from
the implemented fixed-kernel current to the declared approximation, including
normal-state cancellation, units and omitted current/geometric/interband terms;
and an independent reference sharing those approximations. If no such reference
or derivation is available, report that physical interpretation as unqualified.
This audit changes no thresholds, runtime input, source, resource cap or goal.
