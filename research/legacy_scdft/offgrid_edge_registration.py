"""Outcome-directed diagnostic edge selection from the saved response mismatch."""
from collections import Counter
import json
import math
from pathlib import Path

from anisotropic_moment_analysis import coefficients
from compare_legacy_gap import native_arrays
from full_map_segment_analysis import binary,seed_context
from inverse_material_run import identity


def neighbor(cell,axis,n=8):
    if type(cell) is not int or not 1<=cell<=n**3 or axis not in (0,1,2):
        raise ValueError('Periodic native cell/axis required')
    xyz=[(cell-1)//n**2,(cell-1)//n % n,(cell-1)%n]
    xyz[axis]=(xyz[axis]+1)%n
    return 1+xyz[2]+n*xyz[1]+n*n*xyz[0]


def select_edge(samples,mean):
    """Samples: cell -> (thermal coefficient, signed moment, native row index)."""
    if not samples or not math.isfinite(mean):raise ValueError('Finite diagnostic support required')
    if any(type(k) is not int or not 1<=k<=512 or len(v)!=3 or not all(math.isfinite(x) for x in v)
           for k,v in samples.items()):raise ValueError('Finite native samples required')
    candidates=[]
    for cell,(coefficient,moment,index) in samples.items():
        for axis in range(3):
            other=neighbor(cell,axis)
            if other not in samples:continue
            c2,m2,index2=samples[other]
            score=(abs((coefficient-mean)*moment)+abs((c2-mean)*m2))*abs(coefficient-c2)
            candidates.append((score,cell,axis,other,index,index2))
    if not candidates:raise ValueError('Adjacent resolved diagnostic support required')
    return min(candidates,key=lambda x:(-x[0],x[1],x[2]))


def register(root,moment_directory,diagnostic,destination):
    from cell_moment_cache import read_pair
    root=Path(root).resolve();moment_directory=Path(moment_directory).resolve();diagnostic=Path(diagnostic).resolve()
    destination=Path(destination)
    if destination.exists():raise ValueError('Fresh edge registration required')
    result=json.loads(diagnostic.read_text());dims,beta,operator,fields=seed_context(root)
    rows=[r for r in result['rows'] if r['band']==7 and r['term']=='thermal']
    if not rows or result['beta']!=beta:raise ValueError('Matching paired thermal diagnostic required')
    dominant=min(rows,key=lambda r:(-abs(r['split']['difference']),r['xi_ry']))
    xi=dominant['xi_ry'];mean=dominant['left']['mean_coefficient']
    md,physical,raw,averaged=read_pair(moment_directory)
    nx,first,last,cells,sides=md
    if (nx,first,last,cells,sides)!=(100,6,7,512,2):raise ValueError('Registered moment dimensions required')
    ix=list(raw['xi0']).index(xi);denominator=physical[1]*physical[0]**2
    geometry=Path((root/'gap-seed.meta').read_text().splitlines()[3]);_,native=native_arrays(geometry)
    counts=Counter(zip(native['kindx'][:dims[0]],native['bindx'][:dims[0]]));samples={}
    for i in range(dims[0]):
        cell=native['kindx'][i]
        if native['bindx'][i]!=7 or fields[1][i]!=xi or counts[cell,7]<2 or fields[2][i]<=0:continue
        j=ix+nx*((7-first)+(last-first+1)*(cell-1))
        if averaged['dos'][j]<=1e-12:raise ValueError('Changed diagnostic cell support')
        coefficient=coefficients(xi,fields[0][i],beta)[0]
        samples[cell]=(coefficient,raw['dx0'][ix]*raw['second'][j]/denominator,i+1)
    score,cell,axis,other,i,j=select_edge(samples,mean)
    full=binary(root/'full-map.bin',8*dims[2]);n=2*dims[2]
    xyz=[(cell-1)//64,(cell-1)//8%8,(cell-1)%8];base=[x/8 for x in xyz]
    points=[]
    for fraction in (0.,.25,.5,.75,1.):
        kv=list(base);kv[axis]+=fraction/8
        points.append(dict(fraction=fraction,periodic_copy=False,kv=kv))
    for fraction in (.25,.5,.75):
        kv=list(base);kv[axis]+=fraction/8+1
        points.append(dict(fraction=fraction,periodic_copy=True,kv=kv))
    references=[]
    for index in (i,j):
        k=index-1
        references.append(dict(index=index,cell=native['kindx'][k],Z=fields[3][k],
                               normalized_map_ry=full[k]+full[n+k]))
    paths=[diagnostic,root/'run-manifest.json',root/'gap-seed.meta',root/'gap-seed.bin',root/'full-map.bin',
           geometry/'native-init.meta',geometry/'native-init.bin',geometry/'full-z.meta',geometry/'full-z.bin',
           *(moment_directory/f'cell-moments-{phase}.{ext}' for phase in ('raw','averaged') for ext in ('txt','bin')),
           Path(__file__).resolve()]
    registered=dict(schema='offgrid-edge-registration-v1',beta=beta,operator_sha256=operator,band=7,xi_ry=xi,
                    beta_xi=beta*xi,cell=cell,neighbor=other,axis=axis,selection_score=score,
                    selection='Largest absolute band7 thermal energy difference; adjacent positive resolved left support; maximize centered-moment leverage times coefficient contrast; ties cell then axis',
                    selected_from_prior_response_outcomes=True,held_out=False,points=points,
                    endpoint_references=references,files=[identity(p) for p in paths],
                    microscopic_convergence_test=False,physical_response_verified=False)
    destination.write_text(json.dumps(registered,indent=2)+'\n');return registered
