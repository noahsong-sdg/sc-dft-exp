"""Fourth-order velocities at unchanged coarse nodes from nested band energies."""
import array
from itertools import product
import math
from pathlib import Path

from nested_band_mesh import energy


def values(mesh, indices, coarse, q):
    fine = mesh['grid']
    if (not isinstance(coarse,int) or not 2<=coarse<=64 or fine not in (coarse,2*coarse)
            or fine>64 or len(q)!=3 or not all(math.isfinite(v) for v in q) or not any(q)):
        raise ValueError('Bounded same/nested mesh and finite nonzero fractional q required')
    factor = fine//coarse
    output = array.array('d')
    for point in product(range(coarse),repeat=3):
        base = [factor*i for i in point]
        for band in range(mesh['bands']):
            velocity = 0.
            for axis in range(3):
                if q[axis]==0:continue
                neighbors=[]
                for step in (2,1,-1,-2):
                    p=list(base);p[axis]+=step
                    neighbors.append(energy(mesh,indices,p,band))
                a,b,c,d=neighbors
                velocity += fine*(-a+8*b-8*c+d)/12*0.5*q[axis]
            output.append(velocity)
    if not all(map(math.isfinite,output)):
        raise ValueError('Nonfinite nested velocities')
    return output


def write(root, mesh, indices, coarse, q):
    root=Path(root)
    if any((root/name).exists() for name in ('nested-velocity.in','nested-velocity.bin')):
        raise ValueError('Fresh nested velocity payload required')
    payload=values(mesh,indices,coarse,q)
    with (root/'nested-velocity.bin').open('xb') as stream:payload.tofile(stream)
    with (root/'nested-velocity.in').open('x') as stream:
        stream.write(f'nested-velocity-v1\n{coarse} {mesh["bands"]} {mesh["grid"]} 4\n')
        stream.write(' '.join(map(repr,q))+'\n')
    return len(payload)*payload.itemsize
