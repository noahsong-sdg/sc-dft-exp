# Physical-functional bridge: source audit001

The current gate remains OPEN. This audit identifies a testable equivalence and
an approximation boundary; it does not certify the Nb penetration depth or
admit another native calculation. Previous turn: progress (new accepted complete
band7 thermal evidence), not a wait or no-progress repetition.

## Primary sources checked now

APS metadata/abstract establishes publication3November2026, PRL137,196001,
DOI10.1103/lrhl-j9bt. Full subscription text was unavailable. Methods inspected
are the public arXiv2603.05123v2 body/supplement, not an assumed exact copy of
the final journal text. Its S69/S73–S78 specify displaced bands and a subtracted
normal reference; Eqs11–13 hold interaction kernels fixed in Q. Its current
uses band velocities and auxiliary gaps. That is a declared approximation,
not an electromagnetic vertex-error certificate.
[Preprint methods](https://arxiv.org/html/2603.05123v2),
[publication metadata](https://journals.aps.org/prl/abstract/10.1103/lrhl-j9bt).

Hiorth et al., arXiv2603.10955v1, Eq4, gives the conventional finite-temperature
mean-field stiffness under uniform pairing and time reversal. Its implemented
DFT workflow specializes to zero temperature and also evaluates a geometric
term. This provides a useful conditional reference, not a substitute for finite-T
anisotropic SCDFT or a bound on the missing geometric/current corrections.
[Reference](https://arxiv.org/html/2603.10955v1).

Higuchi/Higuchi's current-DFT abstract identifies transverse paramagnetic
current as an independent density variable and requires an approximate current
exchange-correlation functional. We have not established that such an independent
functional/vertex is implemented by our frozen response contraction.
[Primary abstract](https://arxiv.org/abs/1610.00109).

## Owning local path and independent algebra

linear_response.stiffness uses native half-shift conventions a=v/2,b=h/8 in
Hartree units, where v=d xi/d k_x and h=d²xi/d k_x². With t(u)=tanh(beta*u/2),
s(u)=sech²(beta*u/2), E=hypot(xi,Delta), its scalar integrand is

    S_H = integral [beta*v²/4*(s(xi)-s(E))
                   + h/2*(t(xi)-xi/E*t(E))].

This is algebra from our source, independent of any fitted material number.
On a periodic Brillouin zone, integrate h*t(xi) by parts. Its derivative cancels
the normal thermal term exactly. For CONSTANT Delta, integrate the remaining
h*(xi/E)*t(E) term by parts and differentiate E with respect to xi. The result is

    2*S_H = integral v²*Delta²/E² * [t(E)/E - beta*s(E)/2].

That matches the conventional uniform-gap stiffness form in the cited reference,
provided the integration measure, spin and energy conventions agree. The factor
two is the current-versus-pair-phase slope convention already isolated by the
parabolic unit control; it is not permission to double the two shifted grids.
The two grids remain separate quadrature estimates. No material scale is fitted.

For a smooth k-dependent Delta, the SAME integration by parts additionally gives

    2*S_H = D_uniform_form
            + integral v*xi*Delta/E² * [beta*s(E)/2-t(E)/E] * dDelta/dk_x.

D_uniform_form means the right side of the constant-gap expression with the
local gap inserted. Thus plugging an anisotropic gap into a uniform-gap formula
is not an independent equality test unless the extra term is accounted for.
This mathematical observation does not prove a physical vertex correction or
justify adding one to the runtime formula. Auxiliary energy-dependent SCDFT
gaps require further care; they are not simply a chosen physical Delta(k).

## Concrete next check and scope

Use a smooth two-dimensional periodic non-parabolic tight-binding dispersion
with analytic first/second derivatives, a finite real uniform gap, positive
finite temperatures, and two successively refined full-zone quadratures. Compare
2*S_H from the existing curvature/normal-reference code with the independent
velocity-only expression. Include Delta=0 and an analytic varying-gap control
with its explicit gradient term. Avoid Fermi-surface interpolation, continuum
cutoff boundary terms, fitted mass factors and experimental numbers. Require
quadrature stability and arithmetic agreement before declaring this bridge
implemented; none was numerically executed in this audit.

This can qualify the model's lattice/uniform-reference normalization, distinct
from the existing continuum/parabolic identity. It cannot close physical mass/
vertex, interband/geometric terms, Nb state/angular convergence, equilibrium
conditioning,2K/4K or <=1% whole-response uncertainty. Do not silently multiply
by 1/(1+lambda_ep), interpret SCDFT Z as an independently derived current
vertex, or use agreement with one experimental length as calibration.

No source changed or native process launched; guarded total25362.349278460108s
of26100s unchanged. This read-only/model audit is outside the guarded native
ledger, not zero end-to-end cost. No budget extension admitted.
