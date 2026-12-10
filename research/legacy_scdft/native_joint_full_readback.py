"""Independent complete-coverage native v4 controls; not outward certificates.

The caller must bind accepted reference/state/factor/weight identities and a
terminal receipt. No context provenance is inferred from matching float values.
"""
import math
from pathlib import Path

from block_factor_readback import vector
from fetch_public_response_inputs import digest
from native_weight_readback import check as check_weights
from stream_inverse_action import column


def check(root, reference, statepath, cpath, upath, qpath, counts, rank,
          fingerprint, identities, weight_reference):
    root=Path(root)
    if (len(counts)!=2 or any(isinstance(x,bool) or not isinstance(x,int) for x in counts)
            or counts[0]<64 or counts[1]<1 or isinstance(rank,bool) or not isinstance(rank,int)
            or not 1<=rank<=64 or len(identities)!=3):
        raise ValueError('Invalid full joint context')
    left,right=counts;n=left+right
    meta=(root/'cross-checkpoint.meta').read_text().splitlines()
    if (len(meta)!=6 or meta[0]!='ordered-cross-projection-checkpoint-v4; no resume or norm adoption'
            or meta[1]!=fingerprint or list(map(int,meta[2].split()))!=[left,right,rank,left]
            or meta[3:]!=identities):
        raise ValueError('Different full joint context or incomplete coverage')
    # Scan all emitted projection entries, including unsampled columns, in chunks.
    for label in ('h','g','p'):
        path=root/f'cross-{label}.bin'
        if path.stat().st_size!=8*rank*n:raise ValueError('Stale full projection shape')
        with path.open('rb') as stream:
            for first in range(0,rank*n,4096):column(stream,min(4096,rank*n-first))
        with path.open('rb') as actual,Path(reference[label]).open('rb') as prior:
            if Path(reference[label]).stat().st_size!=8*rank*n:raise ValueError('Stale pilot projection shape')
            if column(actual,64*rank).tobytes()!=column(prior,64*rank).tobytes():
                raise ValueError('Complete LEFT pilot projection bits differ')
    if len(reference['kernels'])!=2:raise ValueError('Two retained LEFT controls required')
    for i,prior in enumerate(reference['kernels'],1):
        target=root/f'cross-kernel-{i}.bin'
        if target.stat().st_size!=8*right*32*2 or digest(target)!=digest(Path(prior)):
            raise ValueError('Different retained LEFT kernel controls')
    w=vector(root/'cross-weights.bin',n)
    if w.tobytes()!=vector(Path(reference['weights']),n).tobytes():
        raise ValueError('Different native pilot weights')
    _,weight_report=check_weights(root/'cross-weights.bin',Path(weight_reference),n)
    state=vector(Path(statepath),5*n);z=state[3*n:4*n];d=state[4*n:];del state
    if min(d)<0 or min(1+x for x in z)<=0:raise ValueError('Invalid full joint state')
    tiles=[vector(root/f'cross-kernel-{i}.bin',2*right*32) for i in (1,2)]
    thin=vector(root/'cross-right-kernels.bin',left*3*2)
    right_indices=[0,(right-1)//2,right-1]
    # Both planes must agree at every overlap, not merely at one chosen entry.
    for plane in range(2):
        for k,i in enumerate(right_indices):
            for j in range(64):
                tile,offset=divmod(j,32)
                if thin[plane*left*3+k*left+j]!=tiles[tile][plane*right*32+offset*right+i]:
                    raise ValueError('Complete RIGHT/retained LEFT kernel overlap differs')
    def entries(j):
        if j<64:
            tile,offset=divmod(j,32)
            for i in range(right):
                yield left+i,-tiles[tile][right*32+offset*right+i]*w[j]/(1+z[left+i])
        else:
            k=right_indices.index(j-left)
            for i in range(left):yield i,-thin[k*left+i]*w[j]/(1+z[i])
    columns=sorted({0,31,63,*(left+i for i in right_indices)})
    ranks=sorted({0,(rank-1)//2,rank-1});projections={}
    for label,path in (('h',cpath),('g',upath),('p',qpath)):
        factor=vector(Path(path),rank*n);ratios=[]
        with (root/f'cross-{label}.bin').open('rb') as stream:
            for j in columns:
                for k in ranks:
                    def factor_at(i):
                        return factor[i*rank+k]*d[i] if label=='h' else factor[k*n+i]*(d[i] if label=='p' else 1.)
                    terms=[factor_at(i)*a for i,a in entries(j)]
                    target=math.fsum(terms);bound=1e-28+1e-10*math.fsum(map(abs,terms))
                    stream.seek(8*(j*rank+k));value=column(stream,1)[0]
                    if not math.isfinite(bound) or abs(value-target)>bound:
                        raise ValueError('Independent complete joint projection mismatch')
                    ratios.append(abs(value-target)/bound)
        projections[label]=dict(independent_complete_coefficients=len(ratios),maximum_error_over_bound=max(ratios))
        del factor
    squares=vector(root/'cross-column-square.bin',n);maxima=vector(root/'cross-amax.bin',n)
    summary=vector(root/'cross-summary.bin',6)
    if min(squares)<0 or min(maxima)<0 or min(summary)<0:raise ValueError('Negative native squares/maxima/CPU')
    if squares[:64].tobytes()!=vector(Path(reference['squares']),n)[:64].tobytes():
        raise ValueError('Complete LEFT pilot squares differ')
    ratios=[]
    for j in sorted({*range(64),*(left+i for i in right_indices)}):
        values=[a for _,a in entries(j)];target=math.fsum(a*a for a in values)
        bound=1e-28+1e-10*abs(target)
        if abs(squares[j]-target)>bound or maxima[j]!=max(map(abs,values)):
            raise ValueError('Independent complete column square or maximum mismatch')
        ratios.append(abs(squares[j]-target)/bound)
    expected_max=[max(maxima[j]*d[j] for j in range(left,n)),max(maxima[j]*d[j] for j in range(left))]
    if summary[2:4].tolist()!=expected_max:raise ValueError('Full weighted maxima mismatch')
    # Diagnostic threshold scales with billions of positive native updates.
    # This is NOT an outward arithmetic enclosure or a replacement for one.
    budget=(8*left*right+8*n)*2.**-53
    if budget>=1:raise ValueError('Unbounded aggregate roundoff diagnostic')
    gamma=budget/(1-budget);aggregate=[]
    for side,indices in enumerate((range(left,n),range(left))):
        target=math.fsum(squares[j]*d[j]*d[j] for j in indices)
        bound=1e-28+gamma*(abs(target)+summary[side])
        if not math.isfinite(bound) or abs(summary[side]-target)>bound:
            raise ValueError('Count-aware weighted square diagnostic mismatch')
        aggregate.append(abs(summary[side]-target)/bound)
    expected=[min(first+32,left) for first in range(0,left,32)
              if first%1024==0 or first+32>=left]
    progress=[row.split() for row in (root/'cross-progress.txt').read_text().splitlines()]
    if (len(progress)!=len(expected) or any(len(row)!=4 for row in progress)
            or [list(map(int,row[:2])) for row in progress]!=[[value,left] for value in expected]):
        raise ValueError('Incomplete full progress coverage')
    times=[list(map(float,row[2:])) for row in progress]
    if (any(not math.isfinite(x) or x<0 for row in times for x in row)
            or any(b<a for one,two in zip(times,times[1:]) for a,b in zip(one,two))
            or times[-1]!=summary[4:6].tolist()):raise ValueError('Invalid full CPU progress')
    return dict(complete_summaries=True,completed_left_rows=left,all_projection_entries_finite=3*rank*n,
                projections=projections,complete_LEFT_column_square_controls=64,
                complete_RIGHT_column_square_controls=len(set(right_indices)),kernel_overlap_entries=2*3*64,
                column_square_max_error_over_bound=max(ratios),count_aware_aggregate_max_error_over_bound=max(aggregate),
                aggregate_operation_budget_fraction=budget,native_weight_error_bound=weight_report,
                kernel_cpu_s=summary[4],contraction_cpu_s=summary[5],
                outward_certified=False,full_space_norm_certified=False,physical_response_verified=False)
