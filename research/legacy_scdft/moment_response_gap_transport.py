"""Global gap sensitivity for fixed signed second-moment response data.

Mandatory exact absolute sums cover the same retained and single-state support.
No gap radius, response-evaluation, quadrature or physical error is supplied.
"""
from fractions import Fraction as F
import math

from block_frobenius_enclosure import outward


def lipschitz_upper(second_absolute_sum, curvature_absolute_sum, beta, volume, qnorm):
    """Upper L for |delta S|<=L*||delta gap||inf in Rydberg conventions.

    S=sum w*(beta*(sech2(beta*xi/2)-sech2(beta*E/2))*m2
              +4*(tanh(beta*xi/2)-xi/E*tanh(beta*E/2))*h)/(volume*qnorm²).
    Inputs must bound sum|w*m2| and sum|w*h|, respectively, in exact arithmetic.
    m2/h can be signed. Single-state terms use m2=dxq²,h=d2xq,w=dk.
    """
    values = (second_absolute_sum, curvature_absolute_sum, beta, volume, qnorm)
    if any(isinstance(x, bool) or not isinstance(x, (int, float, F)) for x in values):
        raise ValueError('Exact rational or finite numeric response bounds required')
    if any(isinstance(x, float) and not math.isfinite(x) for x in values):
        raise ValueError('Finite response bounds required')
    second, curvature, beta, volume, qnorm = map(F, values)
    if min(second, curvature) < 0 or min(beta, volume, qnorm) <= 0:
        raise ValueError('Nonnegative absolute sums and positive beta/volume/qnorm required')
    # 2/(3sqrt(3)) < 2/5 because 27>25; avoid an unqualified rounded sqrt.
    bound = (F(2,5)*beta*beta*second+beta*curvature)/(volume*qnorm*qnorm)
    return outward(bound, True)
