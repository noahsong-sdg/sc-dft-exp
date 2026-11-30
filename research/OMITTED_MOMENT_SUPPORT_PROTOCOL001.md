# Missing raw-moment support: uniform-gap enclosure001

## Root cause and target

The existing anisotropic reader contracts raw second/curvature moments only
where averaged DOS retains at least two nodes per cell/band, and DOS>1e-12 at
the node. It explicitly does not reconstruct discarded support. Exporter raw
moments precede the faulty absolute-scale symmetry selector. Therefore the cache
label alone is insufficient to reject raw reuse; the missing-support contribution
and native single-state path must be checked instead. No existing reader changes.

A binary64 planning screen gives omitted envelopes2.89e-6/3.67e-6 code units,
about0.035/0.045% of observed2K response. This is not an accepted enclosure.
It motivates the following exact stored-data bound without another native export,
DFT run or assigning missing gaps. Three focused tests pass before final source
qualification: independent80-digit coefficients across60 gap/energy/temperature
cases, signed products/native threshold boundary/single-cell shape, and positive
tails/zero-energy/invalid domains. Full final gate and public sourceCI required.

## Uniform coefficient theorem

For x=abs(xi), E=sqrt(x*x+d*d), b=beta/2, arbitrary real d, define
T=beta*(sech²(b*x)-sech²(b*E)) and signed H=4*(tanh(b*xi)-xi/E*tanh(b*E)).
Continuous zero-energy/zero-gap limits are understood. Since E>=x and sech²
is decreasing on nonnegative arguments,

    0 <= T <= beta*sech²(b*x) <= min(beta,4*beta*exp(-beta*x)).

Since tanh(u)/u decreases for u>0, for x>0,

    0 <= tanh(b*x)-x/E*tanh(b*E) <= 1, so |H|<=4.

At x=0, H=0 identically. Monotonicity follows from tanh(u)-u*sech²(u)>=0,
whose derivative is2u*sech²(u)*tanh(u)>=0 and value at0 is0.
No finite gap envelope, gap interpolation or computed gap accuracy is assumed.

Use exact rational n=min(floor(beta*x),1075), exp(-beta*x)<=2^-n because e>2.
Round min(beta,4*beta/2^n) UP to binary64 before summation. Clamping n weakens
the bound and keeps every tail positive; it never discards a tail. On every
omitted entry accumulate |dx0*m2|*Tupper+|dx0*h|*Hupper in exact Fraction
arithmetic and divide by exact V*Q². Final displayed upper is outward. Signed
DOS/moments are retained via absolute products. Native binary64 DOS threshold
is used exactly. No cancellation or mean-velocity closure enters this bound.

This encloses the complement contribution of the EXACT STORED full raw-moment
functional for ANY finite choice of missing gaps. It does not define those gaps,
certify raw moment/transcendental construction, alter the native single-state
model or prove continuum/physical accuracy. Fractions of the observed response
are scales for reporting, not adopted whole-result error budgets.

## Single-state domain boundary

Trace pinned sctk_ini_delta.f90 compute_dosk -> compute_d3k -> store_d3k.
Only interaction-band cells with >=2 surviving DOS nodes enter the resolved
branch. All other bands use interpolated et/d_et/d2_et at the coarse cell and
weight1/nqbz; this path is independent of symm_dosk. The source audit must bind
actual exporter/geometry and native sources. The material audit must count any
single-cell exceptions INSIDE the cached band range; if nonzero, it must report
that selector-related branch qualification remains open. It must not silently
interpret the omitted bound as correcting an unknown native single-state change.

## Prospective acceptance

Public sourceCI and copied immutable recipes/manifest before audit. Check full
accepted2K replay input closure, output hashes, receipt/command/watch and
beta/Q/volume/dimensions before and after analysis. Bind raw cache files and
qualified exporter showing raw dump before symmetry. Compare retained count
against both accepted2K grids; require no cached-band single-state exceptions
before claiming the separate other-band path is selector-independent. Do not
relax if it fails. Report exact sums and outward upper/observed-scale fractions.
A distinct struct-reader independently traverses raw/averaged disk fields,
reconstructs all omitted labels and exact sums, checks enclosure display and
count flags. No new guarded producer; all analysis/tests/CI/staging/publication
costs are additional to41425.66046037292/42000s guarded ledger.
