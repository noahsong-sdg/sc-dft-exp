# Qualify finer band data without changing gap support

The same rank51gap responds9.15–9.28% differently to the saved32-grid velocity
stencils. Direct48/64cache reuse fails state-layout matching. The next route is
to use finer energies for derivatives at original32coordinates, retaining the
original gap, DOS and quadrature. This page registers only its necessary mesh
mapping control; no derivative or response result is presumed.

## Execution path and bounded implementation

The pinned native `sctk_read_file.read_a2fsave` reads irreducible energies,
coordinates and mesh; `fermisurfer_common.rotate_k_fs` uses crystal rotations to
expand them. `current_geometry.calc_d_xi_q` subsequently indexes periodic
neighbors using i3+n*i2+n*n*i1, and includes the native half-momentum factor.
Input coordinates are Cartesian in2pi/alat; the native fractional conversion is
the dot product with each direct primitive vector divided byalat. XML energies
are Hartree; the serialized SCTK arrays are Rydberg. Confusing either convention
would invalidate a derivative comparison even when the array shapes agree.

`nested_band_mesh.py` reconstructs this index association using only the saved
XML and explicit integer crystal rotations. XML rotations are column-major,
confirmed against the native exported matrices. Only nonmagnetic scalar26-band,
one-atom32/64contexts with explicit inversion are admitted; no time-reversal
symmetry is inferred. Integer mesh matching uses a fixed1e-8scaled tolerance;
overlapping irreducible orbits and incomplete coverage fail. Positive lattice
scale, finite data, nonsingular primitive cell and bounded sizes are enforced.

The representation stores one int32 source index per full-grid point and the
irreducible energies. A64-grid index payload is1MiB; the dense26-band binary64
energy payload it avoids is54,525,952bytes. These are allocations, not measured
RSS. Periodic energy lookup remains by source index and band, with no energy
interpolation, fitted shift or gap mapping.

`nested_band_mesh_bridge.f90` invokes the unchanged, independently brute-force-
qualified `mesh_equivalence.f90`. Its zero-origin grid ordering, coordinate and
rotation stream formats are explicit. The bridge is freshly compiled from
source, checks shapes/trailing controls, writes one-based source indices, and
has no QE/SCDFT runtime or historical-object dependency. Every index must agree
with the separate Python construction; a native failure stops the experiment.
This cross-check does not execute the full SCTK band reader or its tetrahedra.

## Prospective map001, before material outcomes

Three frozen sources: released32, regenerated32 and finer64. The latter two are
bound to the already accepted owning QE serialization results, preserving all
parent XML coordinates/energies/weights. Original failed band-output protocols
remain failed; the separate serializer is the accepted path. The owner compares
all26bands at every irreducible point with the corresponding a2Fsave, tolerance
1e-12Ry, and requires coordinate agreement1e-12 and native rotation-set identity.
No new band calculation, electronic density, kernel, gap or derivative is run.

1896pins/45s/quiet120/3GiB, fresh root and job-only idle-sleep prevention.
Initial staging3.4665678748860955s is separate workflow cost. Chargebefore
25112.686398876216s/25200 leaves87.31360112378388s; worst45 leaves42.3136s.
Estimated below256MiB, unmeasured. No retry, new native material study or budget
expansion. All three exact maps and serialization controls must pass before
using this representation for a future derivative experiment.

## Verification and remaining gates

Focused7testsPASS.641s: independent inversion-orbit enumeration, all four band
edges/active indices, periodic wrapping, nonorthogonal lattice conversion,
column-major rotations, Hartree/Ry conversion, stale/malformed XML/mesh/inputs,
wrong owner/output, and compiled native agreement at every small-fixture point.
Native controls also reject trailing binary/control data before output.368Python
sources compilePASS; moment_refinement exit0. Final full source gate383testsPASS83.270s, including native fixture builds.
No separate configured typecheck;368source compilations and moment replay PASS.

This change is deliberately limited to a demonstrated mapping requirement;
no general interpolation or solver framework is added. The owner retains
explicit false flags for derivatives, gap transfer, conditioning and physical
response. After material mapping qualification, reproduce the native same-grid
velocity/curvature expressions and momentum convention before a nested-mesh
stencil comparison. Finer derivatives alone cannot qualify original DOS,
quadrature, stationary gap error, response functional,2K/4K or1%total uncertainty.
