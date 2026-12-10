"""Native-convention stencils on a qualified lazy periodic band mesh.

Outputs are directional d_et and d2_et in Ry, not Cartesian velocities or
physical stiffness. Caller owns mesh provenance and native comparison.
"""
import math

from nested_band_mesh import energy


def directional(mesh, index_map, point, band, q, order=2):
    if order not in (2, 4) or len(q) != 3 or not all(math.isfinite(v) for v in q):
        raise ValueError('Finite fractional three-vector and order2/4 required')
    n = mesh['grid']
    center = energy(mesh, index_map, point, band)

    def shifted(*steps):
        p = list(point)
        for axis, step in steps:
            p[axis] += step
        return energy(mesh, index_map, p, band)

    plus = [shifted((i, 1)) for i in range(3)]
    minus = [shifted((i, -1)) for i in range(3)]
    if order == 2:
        velocity = sum(n*(plus[i]-minus[i])*q[i]/4 for i in range(3))
    else:
        velocity = sum(n*(-shifted((i, 2))+8*plus[i]-8*minus[i]
                          +shifted((i, -2)))*q[i]/24 for i in range(3))
    curvature = [[0.0]*3 for _ in range(3)]
    for i in range(3):
        curvature[i][i] = n*n*(plus[i]+minus[i]-2*center)
        for j in range(i):
            curvature[i][j] = curvature[j][i] = n*n*(
                (shifted((i, 1), (j, 1))+shifted((i, -1), (j, -1)))/2
                -(plus[i]+minus[i])/2-(plus[j]+minus[j])/2+center)
    shift = sum(q[i]*sum(curvature[i][j]*q[j] for j in range(3)) for i in range(3))/8
    return velocity, shift
