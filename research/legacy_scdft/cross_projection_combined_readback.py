"""Saved combined H/G comparison and independent original-factor controls.

Ordinary binary64 controls; not outward enclosures or a complete operator.
"""
import array
import math
from pathlib import Path

from block_factor_readback import vector
from stream_inverse_action import column


def check(root, cpath, upath, statepath, kernels, counts, rank, stopat, beta, repeats, all_controls=False):
    root = Path(root); left, right = counts; n = left+right
    if (min(counts)<1 or not 1<=rank<=64 or not 33<=stopat<=min(64,left)
            or not 1<=repeats<=16 or not math.isfinite(beta) or beta<=0 or len(kernels)!=2):
        raise ValueError('Invalid combined projection context')
    state = vector(Path(statepath),5*n); xi,dk,z,d = (state[i*n:(i+1)*n] for i in (1,2,3,4))
    if any(x<0 for x in d) or any(1+x<=0 for x in z):raise ValueError('Invalid combined projection state')
    w = array.array('d',(weight/2*(beta/2 if x==0 else math.tanh(beta*abs(x)/2)/abs(x)) for x,weight in zip(xi,dk)))
    blocks = [vector(Path(p),right*width*2) for p,width in zip(kernels,(32,stopat-32))]
    maxima = [max(abs(x) for b,width in zip(blocks,(32,stopat-32)) for x in b[plane*right*width:(plane+1)*right*width]) for plane in (0,1)]
    scales = (maxima[0]*max(map(abs,w[left:]))/min(1+x for x in z[:stopat]),
              maxima[1]*max(map(abs,w[:stopat]))/min(1+x for x in z[left:]))
    ranks = range(rank) if all_controls else sorted({0,(rank-1)//2,rank-1})
    columns = list(range(stopat))+list(range(left,n)) if all_controls else sorted({0,31,stopat-1,left,left+(right-1)//2,n-1})
    reports = {}
    for label,path in (('h',cpath),('g',upath)):
        factor = vector(Path(path),rank*n)
        def f(k,i):return factor[i*rank+k]*d[i] if label=='h' else factor[k*n+i]
        absolute = max(max(math.fsum(abs(f(k,i)) for i in range(stopat)) for k in range(rank))*scales[0],
                       max(math.fsum(abs(f(k,i)) for i in range(left,n)) for k in range(rank))*scales[1])
        bound = 1e-28+1e-10*absolute
        if not math.isfinite(bound):raise ValueError('Nonfinite combined comparison bound')
        outputs = [root/f'{variant}-{label}.bin' for variant in ('separate','combined')]
        if any(p.stat().st_size!=8*rank*n for p in outputs):raise ValueError('Stale combined output shape')
        max_error = 0.
        with outputs[0].open('rb') as one,outputs[1].open('rb') as two:
            for first in range(0,n,1024):
                width=min(1024,n-first); a,b=(column(s,width*rank) for s in (one,two))
                if any(x!=0 for v in (a,b) for j in range(width) if stopat<=first+j<left for x in v[j*rank:(j+1)*rank]):
                    raise ValueError('Nonzero unvisited combined columns')
                max_error=max(max_error,max(abs(x-y) for x,y in zip(a,b)))
        if max_error>bound:raise ValueError('Separate/combined projection mismatch')
        ratios=[]
        with outputs[0].open('rb') as one,outputs[1].open('rb') as two:
            for j in columns:
                for k in ranks:
                    if j<left:
                        bi,offset=divmod(j,32);width=(32,stopat-32)[bi]
                        terms=[f(k,left+i)*(-blocks[bi][right*width+offset*right+i]*w[j]/(1+z[left+i])) for i in range(right)]
                    else:
                        terms=[]
                        for i in range(stopat):
                            bi,offset=divmod(i,32)
                            terms.append(f(k,i)*(-blocks[bi][offset*right+j-left]*w[j]/(1+z[i])))
                    expected=math.fsum(terms); tolerance=1e-28+1e-10*math.fsum(map(abs,terms))
                    observed=[]
                    for stream in (one,two):stream.seek(8*(j*rank+k));observed.append(column(stream,1)[0])
                    error=max(abs(x-expected) for x in observed)
                    if not math.isfinite(error) or error>tolerance:raise ValueError(f'Independent oriented {label} coefficient mismatch')
                    ratios.append(error/tolerance)
        reports[label]=dict(all_coefficients_compared=rank*n,comparison_max_error=max_error,comparison_bound=bound,
                            independent_coefficients=len(ratios),independent_max_error_over_bound=max(ratios))
    # Independently rebuild every weighted square with fsum, not the native recurrence.
    pieces=[[],[]]
    for block,width,first in zip(blocks,(32,stopat-32),(0,32)):
        for plane in (0,1):
            def terms():
                for j in range(width):
                    for i in range(right):
                        output,input_=(first+j,left+i) if plane==0 else (left+i,first+j)
                        a=-block[plane*right*width+j*right+i]*w[input_]/(1+z[output])
                        yield (a*d[input_])**2
            pieces[plane].append(math.fsum(terms()))
    expected_raw=list(map(math.fsum,pieces));raw_ratios=[]
    for variant in ('separate','combined'):
        actual=vector(root/f'{variant}-raw.bin',2)
        for x,target in zip(actual,expected_raw):
            tolerance=1e-28+1e-10*abs(target);error=abs(x-target)
            if x<0 or error>tolerance:raise ValueError('Independent weighted square mismatch')
            raw_ratios.append(error/tolerance)
    lines=(root/'combined-timing.txt').read_text().splitlines()
    if (len(lines)!=3 or lines[0]!='saved-cross-projection-combined-v1; separate calls versus shared tile'
            or list(map(int,lines[1].split()))!=[repeats,stopat]):raise ValueError('Stale combined timing')
    times=list(map(float,lines[2].split()))
    if len(times)!=4 or any(not math.isfinite(x) or x<0 for x in times) or min(times[0],times[2])<=0:
        raise ValueError('Invalid combined timings')
    return dict(projections=reports,weighted_square_controls=4,weighted_square_max_error_over_bound=max(raw_ratios),
                independently_reconstructed_raw_squares=expected_raw,repeated_trials=repeats,stop_left_row=stopat,
                separate_wall_s=times[0],separate_cpu_s=times[1],combined_wall_s=times[2],combined_cpu_s=times[3],
                saved_combined_speedup=times[0]/times[2],complete_H=False,complete_G=False,native_kernels_evaluated=False,
                inverse_adopted=False,full_space_norm_measured=False,outward_certified=False,physical_response_verified=False)
