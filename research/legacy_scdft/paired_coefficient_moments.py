"""Exact DOS-centered product split; no gap change or probability interpretation."""
import argparse
import array
from collections import Counter, defaultdict
import json
import math
from pathlib import Path
import sys

from anisotropic_moment_analysis import coefficients, native_arrays, read_pair
from paired_response_decomposition import analyze as qualify


def summary(samples):
    if not samples or any(not all(map(math.isfinite,row)) or row[0]<=0 for row in samples):
        raise ValueError('Finite samples and positive DOS weights required')
    weight=math.fsum(w for w,c,m in samples)
    mean=math.fsum(w*c for w,c,m in samples)/weight
    return dict(states=len(samples),DOS_weight=weight,mean_coefficient=mean,
                moment=math.fsum(m for w,c,m in samples),
                response=math.fsum(c*m for w,c,m in samples),
                centered=math.fsum((c-mean)*m for w,c,m in samples),
                absolute_response_sum=math.fsum(abs(c*m) for w,c,m in samples))


def split(left,right):
    expected=(left['response'] if left else 0)-(right['response'] if right else 0)
    if left is None or right is None:
        return dict(moment_marginal=0.,mean_coefficient=0.,centered_product=0.,unmatched=expected,difference=expected)
    a,b=left['mean_coefficient'],right['mean_coefficient'];x,y=left['moment'],right['moment']
    parts=dict(moment_marginal=(a+b)/2*(x-y),mean_coefficient=(x+y)/2*(a-b),
               centered_product=left['centered']-right['centered'],unmatched=0.)
    bound=128*sys.float_info.epsilon*(left['absolute_response_sum']+right['absolute_response_sum']+math.fsum(map(abs,parts.values())))
    if abs(math.fsum(parts.values())-expected)>bound:
        raise ValueError('Centered product split does not reconcile')
    return dict(parts,difference=expected,reconciliation_bound=bound)


def collect(dims,physical,raw,averaged,counts,state,gap,beta):
    nx,first,last,cells,_=dims;bands=last-first+1
    denominator=physical[1]*physical[0]**2
    if not math.isfinite(denominator) or denominator<=0:raise ValueError('Invalid response denominator')
    active=[(side,i) for side,count in enumerate(counts[:2]) for i in range(side*counts[2],side*counts[2]+count)]
    sizes=Counter((side,state['kindx'][i],state['bindx'][i]) for side,i in active)
    labels={xi:ix for ix,xi in enumerate(raw['xi0'])}
    groups=defaultdict(lambda:[[],[]])
    for side,i in active:
        cell,band=state['kindx'][i],state['bindx'][i]
        if sizes[side,cell,band]<2:continue  # Native-single response is retained separately.
        if not first<=band<=last or state['xi'][i] not in labels:
            raise ValueError('Changed resolved coefficient support')
        xi=state['xi'][i];ix=labels[xi];j=ix+nx*((band-first)+bands*(cell-1+cells*side))
        weight=averaged['dos'][j]*raw['dx0'][ix]
        t,h=coefficients(xi,gap[i],beta)
        for term,c,field in (('thermal',t,'second'),('curvature',h,'curvature')):
            moment=raw['dx0'][ix]*raw[field][j]/denominator
            groups[band,xi,term][side].append((weight,c,moment))
    return groups


def analyze(directory,candidate,prepare,manifest_path):
    checked=qualify(directory,candidate,prepare,manifest_path)
    dims,physical,raw,averaged=read_pair(directory);counts,state=native_arrays(prepare)
    gap=array.array('d');gap.frombytes((Path(candidate)/'reduced-gap.bin').read_bytes())
    groups=collect(dims,physical,raw,averaged,counts,state,gap,checked['beta']);rows=[]
    for (band,xi,term),sides in sorted(groups.items()):
        left,right=(summary(samples) if samples else None for samples in sides)
        rows.append(dict(band=band,xi_ry=xi,term=term,left=left,right=right,split=split(left,right)))
    single=[math.fsum(row['thermal_velocity_squared']+row['curvature'] for row in checked['rows']
                      if row['side']==side and row['branch']=='native-single') for side in (0,1)]
    totals=[math.fsum(row[key]['response'] for row in rows if row[key] is not None)+single[side]
            for side,key in enumerate(('left','right'))]
    scales=[math.fsum(row[key]['absolute_response_sum'] for row in rows if row[key] is not None)
            +math.fsum(row['absolute_term_sum'] for row in checked['rows'] if row['side']==side and row['branch']=='native-single')
            for side,key in enumerate(('left','right'))]
    bounds=[128*sys.float_info.epsilon*x for x in scales]
    if any(abs(a-b)>bound for a,b,bound in zip(totals,checked['totals'],bounds)):
        raise ValueError('Centered rows do not reproduce full response')
    parts={name:math.fsum(row['split'][name] for row in rows)
           for name in ('moment_marginal','mean_coefficient','centered_product','unmatched')}
    parts['native_single']=single[0]-single[1]
    expected=checked['signed_paired_difference']
    if abs(math.fsum(parts.values())-expected)>sum(bounds):
        raise ValueError('Centered components do not reproduce paired difference')
    return dict(rows=rows,components=parts,totals=totals,qualified_totals=checked['totals'],
                paired_difference=expected,reconciliation_bounds=bounds,beta=checked['beta'],
                input_sha256=checked['input_sha256'],centering='Positive native DOS weights at each side/band/energy; signed raw moments',
                causal_error_attribution=False,physical_response_verified=False,discretization_error_bounded=False)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('directory','candidate','prepare','manifest_path'):parser.add_argument(name,type=Path)
    print(json.dumps(analyze(**vars(parser.parse_args())),indent=2,allow_nan=False))
