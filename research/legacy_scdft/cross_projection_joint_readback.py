"""Independent saved-input controls for joint summaries; not norm enclosures."""
import math
from pathlib import Path

from block_factor_readback import vector
from stream_inverse_action import column


def check(root, cpath, upath, qpath, statepath, weights, kernels, counts, rank, stopat, repeats):
    root=Path(root);left,right=counts;n=left+right
    if (min(counts)<1 or not 1<=rank<=64 or not 33<=stopat<=min(64,left)
            or not 1<=repeats<=16 or len(kernels)!=2):raise ValueError('Invalid joint context')
    state=vector(Path(statepath),5*n);z=state[3*n:4*n];d=state[4*n:]
    if min(d)<0 or min(1+x for x in z)<=0:raise ValueError('Invalid joint state')
    del state
    w=vector(Path(weights),n)
    blocks=[vector(Path(p),2*right*width) for p,width in zip(kernels,(32,stopat-32))]
    def entries(j):
        if j<stopat:
            bi,offset=divmod(j,32);width=(32,stopat-32)[bi]
            for i in range(right):yield left+i,-blocks[bi][right*width+offset*right+i]*w[j]/(1+z[left+i])
        elif j>=left:
            for i in range(stopat):
                bi,offset=divmod(i,32)
                yield i,-blocks[bi][offset*right+j-left]*w[j]/(1+z[i])
    # Exact bytes compare preserves signed zero and catches any frozen output drift.
    for label,size in (('h',rank*n),('g',rank*n),('raw',2),('amax',n),('vmax',2),('p',rank*n)):
        variants=('control','joint') if label=='p' else ('frozen','joint')
        paths=[root/f'{variant}-{label}.bin' for variant in variants]
        if any(p.stat().st_size!=8*size for p in paths):raise ValueError('Stale joint output shape')
        with paths[0].open('rb') as a,paths[1].open('rb') as b:
            for first in range(0,size,4096):
                count=min(4096,size-first)
                if column(a,count).tobytes()!=column(b,count).tobytes():raise ValueError('Frozen joint output mismatch')
    columns=sorted({0,31,stopat-1,left,left+(right-1)//2,n-1});ranks=sorted({0,(rank-1)//2,rank-1})
    reports={}
    for label,path in (('h',cpath),('g',upath),('p',qpath)):
        factor=vector(Path(path),rank*n);ratios=[]
        with (root/f'joint-{label}.bin').open('rb') as stream:
            for j in columns:
                for k in ranks:
                    def f(i):return factor[i*rank+k]*d[i] if label=='h' else factor[k*n+i]*(d[i] if label=='p' else 1.)
                    terms=[f(i)*a for i,a in entries(j)];target=math.fsum(terms)
                    bound=1e-28+1e-10*math.fsum(map(abs,terms));stream.seek(8*(j*rank+k));value=column(stream,1)[0]
                    error=abs(value-target)
                    if not math.isfinite(bound) or error>bound:raise ValueError('Independent joint coefficient mismatch')
                    ratios.append(error/bound)
        reports[label]=dict(independent_coefficients=len(ratios),maximum_error_over_bound=max(ratios))
        del factor
    squares=vector(root/'joint-column-square.bin',n);control=vector(root/'control-column-square.bin',n)
    if squares!=control or any(x<0 for x in squares):raise ValueError('Joint column control mismatch')
    ratios=[];weighted=[[],[]]
    for j in range(n):
        target=math.fsum(a*a for _,a in entries(j));bound=1e-28+1e-10*abs(target);error=abs(squares[j]-target)
        if not math.isfinite(bound) or error>bound:raise ValueError('Independent joint column square mismatch')
        ratios.append(error/bound)
        weighted[int(j<left)].append(math.fsum((a*d[j])**2 for _,a in entries(j)))
    weighted_raw=vector(root/'joint-raw.bin',2)
    for value,pieces in zip(weighted_raw,weighted):
        target=math.fsum(pieces);bound=1e-28+1e-10*abs(target)
        if value<0 or abs(value-target)>bound:raise ValueError('Independent joint weighted square mismatch')
    # Check unused columns for every rank, independent of a matching-corruption comparison.
    for label in ('h','g','p'):
        with (root/f'joint-{label}.bin').open('rb') as stream:
            stream.seek(8*rank*stopat)
            for _ in range(stopat,left):
                if any(column(stream,rank)):raise ValueError('Nonzero unvisited joint column')
    lines=(root/'joint-timing.txt').read_text().splitlines()
    if (len(lines)!=3 or lines[0]!='saved-cross-projection-joint-v1; actual weights; frozen HG versus joint HGP and columns'
            or list(map(int,lines[1].split()))!=[repeats,stopat]):raise ValueError('Stale joint timing')
    times=list(map(float,lines[2].split()))
    if len(times)!=4 or any(not math.isfinite(x) or x<0 for x in times) or min(times[::2])<=0:raise ValueError('Invalid joint timing')
    return dict(projections=reports,independent_column_squares=n,column_square_max_error_over_bound=max(ratios),
                frozen_wall_s=times[0],frozen_cpu_s=times[1],joint_wall_s=times[2],joint_cpu_s=times[3],
                joint_over_frozen_wall_ratio=times[2]/times[0],repeats=repeats,stopat=stopat,
                actual_weights_used=True,complete_operator=False,outward_certified=False,physical_response_verified=False)
