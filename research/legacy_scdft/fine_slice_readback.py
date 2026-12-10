"""Qualify single-energy fine weights against saved native raw cell moments."""
import math
from pathlib import Path
import sys

from cell_moment_cache import read_cache
from full_map_segment_analysis import binary

HEADER='fine-response-slice-v1; original32 nodes; band7; no gap or response result'


def compare(got,reference):
    if len(got)!=len(reference) or not got or not all(math.isfinite(x) for x in (*got,*reference)):
        raise ValueError('Finite aligned projection required')
    scale=max(map(abs,reference));absolute_sum=math.fsum(map(abs,reference))
    bound=2e-12*scale+256*sys.float_info.epsilon*absolute_sum
    error=max(abs(a-b) for a,b in zip(got,reference))
    if error>bound:raise ValueError('Fine/native coarse projection mismatch')
    return dict(max_error=error,bound=bound,scale=scale,reference_absolute_sum=absolute_sum)


def analyze(root,cache,target):
    root=Path(root);lines=(root/'fine-slice.meta').read_text().splitlines()
    if len(lines)!=3 or lines[0]!=HEADER:raise ValueError('Native fine slice schema')
    counts=list(map(int,lines[1].split()));physical=list(map(float,lines[2].split()))
    dims,old_physical,raw=read_cache(cache,'raw')
    if dims!=[100,6,7,512,2] or len(counts)!=5 or counts[:4]!=[32,8,7,32768]:
        raise ValueError('Registered native slice dimensions')
    if len(physical)!=4 or not all(map(math.isfinite,physical)) or min(physical[1:])<=0:
        raise ValueError('Finite slice physical context')
    ix=counts[4]-1
    if (not 0<=ix<100 or physical[0]!=target or raw['xi0'][ix]!=target
            or raw['dx0'][ix]!=physical[1] or physical[2:4]!=old_physical[:2]):
        raise ValueError('Different native energy or physical normalization')
    fine=binary(root/'fine-slice.bin',3*32768);projected=binary(root/'projection.bin',3*1024)
    comparisons={}
    for field,j in (('dos',0),('second',1),('curvature',2)):
        reference=[raw[field][ix+100*(1+2*(cell+512*side))] for side in (0,1) for cell in range(512)]
        comparisons[field]=compare(projected[j*1024:(j+1)*1024],reference)
    velocity=fine[32768:65536];denominator=physical[3]*physical[2]**2
    weights=[physical[1]*d*v*v/denominator for d,v in zip(fine[:32768],velocity)]
    return dict(projection_comparisons=comparisons,energy_ry=target,energy_index=ix+1,
                fine_points=32768,weight_signed_sum=math.fsum(weights),weight_absolute_sum=math.fsum(map(abs,weights)),
                negative_weights=sum(w<0 for w in weights),gap_evaluated=False,physical_response_verified=False)
