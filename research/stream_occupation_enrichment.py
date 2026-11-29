"""Stream a nonlinear occupation direction and its measured linear image.

Requires an independently qualified orthonormal Q and U=AQ for the same A.
The output cannot certify either those inputs or a nonlinear equilibrium.
"""
import array
import math
from pathlib import Path
import sys


def stream_enrich(basis,n,rank,occupation,image):
    basis=Path(basis)
    if (not 1<=rank<min(n,64) or len(occupation)!=n or len(image)!=n
            or basis.stat().st_size!=16*n*rank
            or not all(math.isfinite(x) for values in (occupation,image) for x in values)):
        raise ValueError('Invalid streamed occupation enrichment dimensions/data')
    defect=array.array('d',occupation);action=array.array('d',image)
    initial=[]
    # Three modified-Gram-Schmidt passes; subtract exactly the same coefficients
    # from direction and action. Two extra passes protect a nearly spanned input.
    with basis.open('rb') as incoming:
        for iteration in range(3):
            for j in range(rank):
                incoming.seek(8*n*j);q=array.array('d');q.fromfile(incoming,n)
                incoming.seek(8*n*(rank+j));u=array.array('d');u.fromfile(incoming,n)
                if not all(math.isfinite(x) for values in (q,u) for x in values):
                    raise ValueError('Nonfinite streamed basis')
                alpha=math.fsum(a*b for a,b in zip(q,defect))
                if iteration==0:initial.append(alpha)
                for i,(a,b) in enumerate(zip(q,u)):
                    defect[i]-=alpha*a;action[i]-=alpha*b
    norm=math.sqrt(math.fsum(x*x for x in defect));scale=math.sqrt(math.fsum(x*x for x in occupation))
    if norm==0 or norm<=128*sys.float_info.epsilon*scale:
        raise ValueError('Occupation direction is numerically unresolved')
    direction=array.array('d',(x/norm for x in defect));new_image=array.array('d',(x/norm for x in action))
    if not all(math.isfinite(x) for values in (direction,new_image) for x in values):
        raise ValueError('Nonfinite streamed enriched action')
    overlap=0.
    with basis.open('rb') as incoming:
        for j in range(rank):
            q=array.array('d');q.fromfile(incoming,n)
            overlap=max(overlap,abs(math.fsum(a*b for a,b in zip(q,direction))))
    length=math.sqrt(math.fsum(x*x for x in direction))
    if overlap>1e-10 or abs(length-1)>1e-12:raise ValueError('Streamed direction not orthonormal')
    return direction,new_image,dict(occupation_defect_norm=norm,relative_occupation_defect_norm=norm/scale,
        new_direction_old_basis_overlap=overlap,new_direction_norm=length,projection_coefficients=initial,
        inherited_operator_consistency_verified=False,full_native_residual_verified=False)
