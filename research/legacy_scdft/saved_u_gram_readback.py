"""Original-factor Gram arithmetic enclosures and exact selected-dot controls."""
from fractions import Fraction as F
import math
from pathlib import Path

from block_factor_readback import vector
from gram_dot_enclosure import enclosure,radius
from block_frobenius_enclosure import outward


def check(root,upath,counts,rank):
    root=Path(root);left,right=counts;n=left+right
    if min(counts)<1 or not 1<=rank<=64:raise ValueError('Invalid original Gram context')
    lines=(root/'gram-arithmetic.txt').read_text().splitlines()
    if (len(lines)!=2 or lines[0]!='original-u-gram-v1; binary64 nearest gradual; no kernel or inverse'
            or list(map(int,lines[1].split()))!=[left,right,rank]):raise ValueError('Stale Gram arithmetic record')
    u=vector(Path(upath),n*rank);reports=[]
    for side,first,last in ((1,0,left),(2,left,n)):
        gram=vector(root/f'block-{side}-gram.bin',rank*rank)
        maxima=vector(root/f'block-{side}-maxima.bin',rank)
        if maxima.tolist()!=[max(abs(u[k*n+i]) for i in range(first,last)) for k in range(rank)]:
            raise ValueError('Original U maxima mismatch')
        intervals=[list(enclosure(gram[j*rank+i],last-first,maxima[i],maxima[j])) for j in range(rank) for i in range(rank)]
        controls=[]
        for i in sorted({0,(rank-1)//2,rank-1}):
            for j in sorted({0,(rank-1)//2,rank-1}):
                exact=sum(F.from_float(u[i*n+k])*F.from_float(u[j*n+k]) for k in range(first,last))
                low,high=intervals[j*rank+i]
                if not F.from_float(low)<=exact<=F.from_float(high):raise ValueError('Exact original Gram dot outside enclosure')
                controls.append(dict(row=i+1,column=j+1,exact_dot_inside_enclosure=True))
        reports.append(dict(side=side,states=last-first,rank=rank,gram_intervals_fortran_order=intervals,
                            all_entries_enclosed=rank*rank,exact_dot_controls=controls,
                            largest_radius_upper=outward(max(radius(last-first,a,b) for a in maxima for b in maxima),True)))
    if any(not math.isfinite(x) for b in reports for pair in b['gram_intervals_fortran_order'] for x in pair):
        raise ValueError('Unbounded Gram enclosure')
    return dict(blocks=reports,roundoff_model='binary64 nearest gradual; <=2n rounded operations; finite intermediates',
                input_factor_treated_as_exact_binary64=True,physical_factor_error_enclosed=False,
                full_space_norm_measured=False,physical_response_verified=False,native_kernels_evaluated=False)
