"""Stream and qualify original100 band7 fine-weight energy slices."""
import array
import math
from pathlib import Path
import sys

from cell_moment_cache import read_cache
from fine_slice_readback import compare
from full_map_segment_analysis import binary

HEADER='fine-response-band7-v1; original100 energies; original32 nodes; no gap result'


def metadata(lines):
    if len(lines)!=103 or lines[0]!=HEADER or list(map(int,lines[1].split()))!=[100,32768,512,2,7]:
        raise ValueError('Original band7 fine energy schema required')
    physical=list(map(float,lines[2].split()));energies=[list(map(float,line.split())) for line in lines[3:]]
    if (len(physical)!=2 or not all(math.isfinite(v) and v>0 for v in physical)
            or any(len(row)!=2 or not all(map(math.isfinite,row)) or row[1]<=0 for row in energies)
            or any(b[0]<=a[0] for a,b in zip(energies,energies[1:]))):
        raise ValueError('Finite original energy/step/normalization required')
    return physical,energies


def slices(path,count=100,nodes=32768):
    path=Path(path)
    if sys.byteorder!='little' or path.stat().st_size!=8*count*nodes:
        raise ValueError('Stale fine energy payload shape/byte order')
    with path.open('rb') as stream:
        for _ in range(count):
            values=array.array('d');values.fromfile(stream,nodes)
            if not all(map(math.isfinite,values)):raise ValueError('Nonfinite fine energy weights')
            yield values


def analyze(root,cache):
    root=Path(root);physical,energies=metadata((root/'fine-band7.meta').read_text().splitlines())
    dims,old,raw=read_cache(cache,'raw')
    if (dims!=[100,6,7,512,2] or physical!=old[:2]
            or [e[0] for e in energies]!=list(raw['xi0']) or [e[1] for e in energies]!=list(raw['dx0'])):
        raise ValueError('Different original energy/physical context')
    projection=binary(root/'projection.bin',3*100*1024);derivatives=binary(root/'derivatives.bin',2*32768)
    velocity=derivatives[:32768];denominator=physical[1]*physical[0]**2;result=[]
    for ix,fine in enumerate(slices(root/'fine-band7.bin')):
        checks={}
        for field,j in (('dos',0),('second',1),('curvature',2)):
            got=[projection[j*100*1024+ix+100*cell] for cell in range(1024)]
            reference=[raw[field][ix+100*(1+2*cell)] for cell in range(1024)]
            checks[field]=compare(got,reference)
        weights=[energies[ix][1]*d*v*v/denominator for d,v in zip(fine,velocity)]
        if not all(map(math.isfinite,weights)):raise ValueError('Nonfinite normalized thermal weights')
        result.append(dict(energy_index=ix+1,xi_ry=energies[ix][0],projection_checks=checks,
                           weight_signed_sum=math.fsum(weights),weight_absolute_sum=math.fsum(map(abs,weights)),
                           negative_weights=sum(w<0 for w in weights)))
    return dict(energies=result,energy_count=100,fine_points=32768,signed_weights_retained=True,
                gap_evaluated=False,physical_response_verified=False)
