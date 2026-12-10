"""Conditional projected-subspace operator bound; supplies no missing inputs.

All five scalar arguments are independently justified binary64 bounds, treated
as their exact stored real values. This function does not certify how they were
obtained or claim that a material operator satisfies their assumptions.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward,sqrt_upper


def operator_bound(total_square_upper, projected_spectral_square_upper,
                   projected_frobenius_square_lower, gram_eigenvalue_lower,
                   gram_eigenvalue_upper):
    """Bound ||E||2 from Y=Z^T E and a I <= Z^T Z <= b I.

    ||E||2² <= ||E||F² + ||Y||2²/a - ||Y||F²/b.
    Endpoints round outward; Gram must be strictly positive definite. Nothing
    requires Z to be exactly orthonormal or to span every retained U direction.
    """
    values=(total_square_upper,projected_spectral_square_upper,
            projected_frobenius_square_lower,gram_eigenvalue_lower,gram_eigenvalue_upper)
    if (not all(math.isfinite(x) for x in values) or min(values[:3])<0
            or not 0<gram_eigenvalue_lower<=gram_eigenvalue_upper):
        raise ValueError('Finite nonnegative norms and positive ordered Gram bounds required')
    total,spectral,frobenius,a,b=map(F.from_float,map(float,values))
    projected=total+spectral/a-frobenius/b
    if projected<0:
        raise ValueError('Inconsistent supplied bounds; negative operator square is not clamped')
    # Both inequalities apply to the same operator. A loose subspace cannot
    # worsen the independently supplied full Frobenius bound.
    square=min(total,projected)
    square_upper=outward(square,True)
    return dict(operator_square_upper=square_upper,operator_upper=sqrt_upper(square_upper),
                improves_frobenius=projected<total,independently_justified_inputs_required=True,
                material_norm_certified=False,physical_response_verified=False)
