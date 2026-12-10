"""Decompose a qualified fixed-gap response; signed terms are not probabilities."""
import argparse
import array
from collections import defaultdict
import json
import math
from pathlib import Path
import sys

from anisotropic_moment_analysis_v2 import analyze as qualify
from anisotropic_moment_analysis import coefficients, native_arrays, read_pair, read_assignment


def decompose(dims, physical, raw, averaged, counts, state, assigned, gap, beta):
    nx,first,last,cells,_=dims;bands=last-first+1
    denominator=physical[1]*physical[0]**2
    if denominator<=0 or not math.isfinite(denominator):raise ValueError('Invalid response denominator')
    groups=defaultdict(list)
    for side,count in enumerate(counts[:2]):
        for i in range(side*counts[2],side*counts[2]+count):
            groups[side,state['kindx'][i],state['bindx'][i]].append(i)
    terms=defaultdict(lambda:[[],[]]);seen=set();numbers=defaultdict(int)
    for (side,cell,band),indices in groups.items():
        offset=nx*((band-first)+bands*(cell-1+cells*side)) if first<=band<=last else None
        labels=[ix for ix in range(nx) if averaged['dos'][offset+ix]>1e-12] if offset is not None else []
        resolved=len(labels)>=2
        if resolved:
            by_energy={state['xi'][i]:i for i in indices}
            if len(by_energy)!=len(indices) or set(by_energy)!={raw['xi0'][ix] for ix in labels}:
                raise ValueError('Changed resolved energy support')
            entries=[(by_energy[raw['xi0'][ix]],offset+ix,ix) for ix in labels]
        else:
            if len(indices)!=1:raise ValueError('Changed native single-state branch')
            entries=[(indices[0],None,None)]
        for i,j,ix in entries:
            xi=state['xi'][i];t,h=coefficients(xi,gap[i],beta)
            window=('negative' if xi<0 else 'nonnegative')+('/<=kBT' if abs(beta*xi)<=1 else '/1-10kBT' if abs(beta*xi)<=10 else '/>10kBT')
            branch='resolved' if resolved else 'native-single'
            key=(side,band,window,branch,xi if resolved else None)
            if resolved:
                if j in seen:raise ValueError('Duplicate resolved support')
                seen.add(j);weight=raw['dx0'][ix]/denominator
                v=weight*t*raw['second'][j];c=weight*h*raw['curvature'][j]
            else:
                weight=assigned['dk'][i]/denominator
                v=weight*t*assigned['dxq'][i]**2;c=weight*h*assigned['d2xq'][i]
            terms[key][0].append(v);terms[key][1].append(c);numbers[key]+=1
    expected={offset+ix for offset in range(0,len(averaged['dos']),nx)
              if sum(v>1e-12 for v in averaged['dos'][offset:offset+nx])>=2
              for ix in range(nx) if averaged['dos'][offset+ix]>1e-12}
    if seen!=expected:raise ValueError('Incomplete resolved support')
    rows=[]
    for key,(v,c) in sorted(terms.items()):
        side,band,window,branch,xi=key
        rows.append(dict(side=side,band=band,energy_window=window,branch=branch,xi_ry=xi,
                         states=numbers[key],thermal_velocity_squared=math.fsum(v),curvature=math.fsum(c),
                         absolute_term_sum=math.fsum(map(abs,v))+math.fsum(map(abs,c))))
    totals=[math.fsum(row['thermal_velocity_squared']+row['curvature'] for row in rows if row['side']==side) for side in (0,1)]
    return rows,totals


def analyze(directory,candidate,prepare,manifest_path):
    baseline=qualify(directory,candidate,prepare,manifest_path)
    dims,physical,raw,averaged=read_pair(directory);counts,state=native_arrays(prepare)
    _,_,assigned,_,_=read_assignment(directory)
    gap=array.array('d');gap.frombytes((Path(candidate)/'reduced-gap.bin').read_bytes())
    rows,totals=decompose(dims,physical,raw,averaged,counts,state,assigned,gap,baseline['beta'])
    expected=[r['combined_raw_second'] for r in baseline['grids']]
    bounds=[64*sys.float_info.epsilon*math.fsum(r['absolute_term_sum'] for r in rows if r['side']==side) for side in (0,1)]
    if any(abs(a-b)>bound for a,b,bound in zip(totals,expected,bounds)):
        raise ValueError('Decomposition does not reconcile qualified response')
    return dict(rows=rows,totals=totals,qualified_totals=expected,reconciliation_bounds=bounds,
                signed_paired_difference=totals[0]-totals[1],beta=baseline['beta'],
                state_counts=counts[:2],input_sha256=baseline['sha256'],
                physical_response_verified=False,discretization_error_bounded=False)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('directory','candidate','prepare','manifest_path'):parser.add_argument(name,type=Path)
    print(json.dumps(analyze(**vars(parser.parse_args())),indent=2,allow_nan=False))
