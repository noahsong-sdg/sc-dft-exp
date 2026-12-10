# Early information gate for the alternative inverse family

The new complete moment pass supplies R=||L||F² and C=(ZᵀL)(ZᵀL)ᵀ, L=AD. Before spending time selecting K for B=I+ZKZᵀ, test whether a Frobenius certificate is even available in this fixed family. The existing point optimizer alone cannot answer this rigorously: midpoint input moments do not enclose the true optimum, and exact rational fitting does not remove input uncertainty.

The actual selected Gram H=ZᵀZ has independently accepted spectral lower bound a>0, reconstructed by `joint_projected_pilot.basis` from original Gram inputs and the exact stored transforms. With P=ZH⁻¹Zᵀ, every fixed K satisfies

    ||I-B(I-L)||F² >= ||(I-P)L||F²
                     = R-tr(H⁻¹ C)
                     >= R-tr(C)/a.

The first step is orthogonal projection of the defect: (I-P)Z=0. The last step uses H⁻¹<=I/a and C>=0, not a commutation assumption or exact whitening. Therefore R_lower-sum(C_ii_upper)/a_lower is a valid lower bound. Clamp a negative result to zero only using the squared-norm invariant. If it is at least one, stop this family's Frobenius-certificate attempt before fitting. This does not prove operator norm at least one, absence of an equilibrium or failure of another basis/inverse. If it is below one, the test is inconclusive and fixed-candidate selection/evaluation remains necessary.

`inverse_irreducible_floor.lower_floor` implements this conditional small-moment calculation with exact rational endpoints and an outward result. It requires1..32directions, finite positive Gram lower bound, ordered finite intervals and symmetry-compatible projected Gram intervals; impossible negative squared-norm/diagonal upper bounds reject. Provenance remains the caller's responsibility: accepted complete coverage, original Gram/selected transforms, input model, exact pins and both persisted analyses must match before material adoption. No material IO or kernel evaluation exists in this helper.

Four focused tests pass: exact nonorthogonal basis/nonsymmetric model with several independently formed candidate defects; scalar and interval-boundary controls; a concrete Frobenius obstruction with operator norm0.75<1; invalid shapes, nonpositive/nonfinite bounds, inconsistent symmetry and negative-square domains. Tests establish arithmetic and scope, not the material result. Full source regression suite, compilation, moment replay, diff check and public exact source CI remain required before material use. No separate typecheck. This helper is separate from the currently running complete-moment owner and does not change its pinned sources.

Final local source gate:1070tests232.598s/no skips, outer232.87s/203718656B RSS;723Pythoncompile doraise, moment/diffPASS. Four focused tests0.001sPASS. No separate typecheck. Exact public source CI and a concrete public prospective saved-analysis recipe remain required before material use. All checks/model/publication costs are additional; no kernel calls, guard allocation or cap change.
