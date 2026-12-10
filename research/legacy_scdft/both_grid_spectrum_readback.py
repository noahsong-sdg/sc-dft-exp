"""Independent controls on side-balanced saved rows; diagnostic directions only."""
import math
from pathlib import Path

from compact_p_readback import integers
from compact_tile_readback import finite_file
from defect_spectrum_readback import matrix
from stream_inverse_action import column


def check(root,compact,cfile,kfile,indices,counts,reference,reference_indices):
    root,compact,cfile,kfile,reference=map(Path,(root,compact,cfile,kfile,reference))
    left,right,rank=counts;n=left+right;m=len(indices);nl=sum(i<=left for i in indices);nr=m-nl
    if not 1<=rank<=66 or not 2<=m<=88 or min(nl,nr)<1 or indices!=sorted(set(indices)) or not 1<=indices[0]<=indices[-1]<=n:raise ValueError('Invalid both-grid readback shape')
    if not reference_indices or len(set(reference_indices))!=len(reference_indices) or any(i not in indices for i in reference_indices):raise ValueError('Uncovered reference rows')
    lines=(root/'row-spectrum.txt').read_text().splitlines()
    if len(lines)!=m+2 or lines[0]!='both-grid-spectrum-v1; diagnosis only, no adopted inverse':raise ValueError('Stale both-grid spectrum metadata')
    dims=integers(lines[1],5);kept=dims[-1]
    if dims[:4]!=[left,right,rank,m] or not 1<=kept<=6:raise ValueError('Different both-grid dimensions')
    eig=list(map(float,lines[2:]));g=matrix(root/'row-gram.bin',m,m);lv=matrix(root/'row-eigenvectors.bin',m,m)
    if not all(map(math.isfinite,eig)) or eig!=sorted(eig) or eig[-1]<=0 or eig[0]<-1e-10*eig[-1] or kept!=min(6,sum(x>1e-10*eig[-1] for x in eig)):raise ValueError('Invalid both-grid spectrum')
    scale=max(1.,max(abs(x) for col in g for x in col))
    eigen_error=max(abs(math.fsum(g[j][i]*lv[k][j] for j in range(m))-eig[k]*lv[k][i]) for i in range(m) for k in range(m))
    lo=max(abs(math.fsum(a*b for a,b in zip(lv[i],lv[j]))-float(i==j)) for i in range(m) for j in range(m))
    if eigen_error>1e-9*scale or lo>1e-9:raise ValueError('Both-grid eigenpair mismatch')
    summaries=matrix(root/'row-summary.bin',m,3);norms,baseline,weights=summaries
    expected_weights=[1/math.sqrt(nl if i<=left else nr) for i in indices]
    if any(abs(a-b)>1e-15 for a,b in zip(weights,expected_weights)):raise ValueError('Different side balance')
    v=matrix(root/'sensitivity-directions.bin',n,kept);qv=matrix(root/'basis-overlap.bin',rank,kept)
    qg=matrix(root/'basis-gram.bin',rank,rank);vg=matrix(root/'direction-gram.bin',kept,kept)
    qerror=max(abs(qg[j][i]-float(i==j)) for i in range(rank) for j in range(rank))
    products=[[math.fsum(a*b for a,b in zip(v[i],v[j])) for j in range(kept)] for i in range(kept)]
    verror=max(abs(products[i][j]-float(i==j)) for i in range(kept) for j in range(kept))
    if qerror>1e-8 or verror>1e-5 or any(abs(vg[j][i]-products[i][j])>1e-9 for i in range(kept) for j in range(kept)):raise ValueError('Nonorthonormal both-grid basis')
    with (compact/'compact-q.bin').open('rb') as stream:
        for k in sorted({0,(rank-1)//2,rank-1}):
            stream.seek(8*n*k);q=column(stream,n)
            for j in range(kept):
                terms=[a*b for a,b in zip(q,v[j])]
                if abs(math.fsum(terms)-qv[j][k])>1e-28+1e-10*math.fsum(map(abs,terms)):raise ValueError('Both-grid basis overlap mismatch')
    pairs=sorted({(0,0),(0,m-1),(nl-1,nl-1),(nl-1,nl),(nl,nl),(m-1,m-1)})
    gp=[[] for _ in pairs];parts=[[] for _ in indices];images=[[[] for _ in indices] for _ in range(kept)];referror=0.
    finite_file(root/'row-errors.bin',m*n);finite_file(reference,len(reference_indices)*n)
    positions=[indices.index(i) for i in reference_indices];rc=len(reference_indices)
    with (root/'row-errors.bin').open('rb') as stream,reference.open('rb') as rs:
        for first in range(0,n,1024):
            width=min(1024,n-first);values=column(stream,m*width);rv=column(rs,rc*width)
            for p,i in enumerate(positions):
                error=max(abs(a-b) for a,b in zip(values[i::m],rv[p::rc]));referror=max(referror,error)
                if error>1e-12*(1+max(map(abs,rv[p::rc]))):raise ValueError('Previously checked complete row changed')
            for i in range(m):
                row=values[i::m];parts[i].append(math.fsum(map(abs,row)))
                for k in range(kept):images[k][i].append(math.fsum(a*b for a,b in zip(row,v[k][first:first+width])))
            for part,(a,b) in zip(gp,pairs):part.append(weights[a]*weights[b]*math.fsum(values[j*m+a]*values[j*m+b] for j in range(width)))
    rows=list(map(math.fsum,parts));gram_error=max(abs(math.fsum(part)-g[b][a]) for part,(a,b) in zip(gp,pairs))
    if gram_error>1e-9*scale or any(abs(a-b)>1e-28+1e-10*max(abs(a),abs(b)) for a,b in zip(rows,norms)):raise ValueError('Both-grid row/Gram mismatch')
    action_error=max(abs(weights[i]*math.fsum(images[k][i])-math.sqrt(eig[m-kept+k])*lv[m-kept+k][i]) for i in range(m) for k in range(kept))
    if action_error>1e-8*max(1.,math.sqrt(eig[-1])):raise ValueError('Both-grid sensitivity action mismatch')
    state=matrix(compact/'compact-state.bin',n,5);beta=float((compact/'compact-state.meta').read_text().splitlines()[2]);wd=[]
    for x,dk,d in zip(state[1],state[2],state[4]):wd.append(dk/2*(beta/2 if x==0 else math.tanh(beta*abs(x)/2)/abs(x))*d)
    finite_file(kfile,n*m)
    with kfile.open('rb') as stream:
        for i,index in enumerate(indices):
            kernel=column(stream,n);same=kernel[:left] if index<=left else kernel[left:]
            if any(same):raise ValueError('Nonzero same-side saved kernel')
            value=math.fsum(abs(a*b/(1+state[3][index-1])) for a,b in zip(kernel,wd))
            if abs(value-baseline[i])>1e-28+1e-10*max(abs(value),abs(baseline[i])):raise ValueError('Both-grid A-only mismatch')
    us=[[] for _ in indices]
    with (compact/'compact-u.bin').open('rb') as stream:
        for _ in range(rank):
            u=column(stream,n)
            for row,index in zip(us,indices):row.append(u[index-1])
    finite_file(cfile,rank*n);sample_error=0.
    with cfile.open('rb') as cs,kfile.open('rb') as ks,(root/'row-errors.bin').open('rb') as es:
        for j in sorted({0,n//7,left-1,left,left+right//7,n-1}):
            cs.seek(8*rank*j);c=column(cs,rank);es.seek(8*m*j);native=column(es,m)
            for i,index in enumerate(indices):
                ks.seek(8*(n*i+j));kernel=column(ks,1)[0];terms=[a*b for a,b in zip(us[i],c)]
                av=-kernel*wd[j]/(1+state[3][index-1]);expected=math.fsum(terms)*state[4][j]+av;error=abs(native[i]-expected)
                if error>1e-28+1e-10*(math.fsum(map(abs,terms))*abs(state[4][j])+abs(av)):raise ValueError('Both-grid scalar row mismatch')
                sample_error=max(sample_error,error)
    trace=math.fsum(g[i][i] for i in range(m))
    if trace<=0 or abs(math.fsum(eig)-trace)>1e-9*trace:raise ValueError('Both-grid trace mismatch')
    return dict(rows=m,left_rows=nl,right_rows=nr,indices_one_based=indices,kept_directions=kept,raw_eigenvalues=eig,
        retained_energy_fractions={str(k):math.fsum(eig[-min(k,m):])/trace for k in (1,3,6,13)},
        weighting='sum of the two grid means of squared row errors; not a physical norm',row_norms=rows,
        max_left_row_norm=max(rows[:nl]),max_right_row_norm=max(rows[nl:]),basis_projection_squared_norms=[math.fsum(x*x for x in col) for col in qv],
        shared_reference_element_max_error=referror,scalar_row_max_error=sample_error,gram_eigenpair_max_error=eigen_error,
        gram_fsum_max_error=gram_error,sensitivity_action_max_error=action_error,basis_orthogonality_error=qerror,direction_orthogonality_error=verror,
        training_only=True,diagnosis_only=True,original_native_run_accepted=False,adopted_directions=False,inverse_adopted=False,
        full_space_norm_measured=False,outward_certified=False,physical_response_verified=False)
