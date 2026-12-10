"""Bound qualified fine weights to frozen native nodal gaps and reproduce a slice."""
import json
import math
from pathlib import Path
import sys

from anisotropic_moment_analysis import coefficients
from compact_tile_material import accepted
from compare_legacy_gap import native_arrays
from fetch_public_response_inputs import digest
from full_map_segment_analysis import binary,seed_context
from inverse_material_run import check_pins,identity,require
from weighted_gap_slice import contract,compare_reference

RESEARCH=Path(__file__).resolve().parent


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different weighted slice owner')
    if (root/'weighted-slice-readback.json').exists():raise ValueError('Fresh weighted result required')
    pins=check_pins(m)
    parent,pr,closure=accepted(m['weights_manifest'],m['weights_result'],'weights','fine-slice-readback.json')
    if any(pins.get(k)!=v for k,v in closure.items()):raise ValueError('Different qualified fine weights')
    full=Path(m['full_root']);diagnostic=Path(m['coefficient_result']);saved=json.loads(diagnostic.read_text())
    require(pins,(diagnostic,RESEARCH/'weighted_gap_slice.py',Path(__file__).resolve()))
    for path,sha in saved['input_sha256'].items():
        require(pins,(Path(path),))
        if digest(Path(path))!=sha:raise ValueError('Changed original coefficient diagnostic input')
    dims,beta,operator,fields=seed_context(full)
    geometry=Path((full/'gap-seed.meta').read_text().splitlines()[3]);_,native=native_arrays(geometry)
    require(pins,(full/'gap-seed.meta',full/'gap-seed.bin',geometry/'native-init.meta',geometry/'native-init.bin',
                  geometry/'full-z.meta',geometry/'full-z.bin'))
    xi=pr['energy_ry']
    if beta!=saved['beta'] or xi!=parent['target_energy_ry']:raise ValueError('Different native thermal context')
    gap_input=Path(m['original_gap'])
    require(pins,(gap_input,))
    if digest(full/'gap-seed.bin')!=digest(gap_input) or str(gap_input) not in saved['input_sha256']:
        raise ValueError('Different original candidate gap')
    reference=[r for r in saved['rows'] if r['band']==7 and r['term']=='thermal' and r['xi_ry']==xi]
    if len(reference)!=1:raise ValueError('Unique frozen thermal slice required')
    gaps=[]
    for side,count in enumerate(dims[:2]):
        values={};start=side*dims[2]
        for i in range(start,start+count):
            if native['bindx'][i]!=7 or fields[1][i]!=xi or fields[2][i]<=0:continue
            cell=native['kindx'][i]-1
            if cell in values:raise ValueError('Duplicate nodal gap energy')
            values[cell]=fields[0][i]
        if set(values)!=set(range(512)):raise ValueError('Complete native angular gap support required')
        gaps.append([values[i] for i in range(512)])
    wr=Path(parent['cwd']);physical=list(map(float,(wr/'fine-slice.meta').read_text().splitlines()[2].split()))
    fine=binary(wr/'fine-slice.bin',3*32768);projection=binary(wr/'projection.bin',3*1024)
    weights=[physical[1]*d*v*v/(physical[3]*physical[2]**2)
             for d,v in zip(fine[:32768],fine[32768:65536])]
    result=contract(weights,gaps,xi,beta);checks=[]
    for side,key in enumerate(('left','right')):
        ref=reference[0][key]['response'];absolute=result[side]['coefficient_absolute_sum']
        checks.append(compare_reference(result[side]['coefficient_interpolation'],ref,absolute))
        direct=math.fsum(coefficients(xi,d,beta)[0]*projection[1024+side*512+i]*physical[1]
                         /(physical[3]*physical[2]**2) for i,d in enumerate(gaps[side]))
        checks.append(compare_reference(direct,ref,absolute))
    comparisons={}
    for method in ('coefficient_interpolation','gap_interpolation'):
        a,b=(r[method] for r in result);denominator=(abs(a)+abs(b))/2
        if denominator<=0:raise ValueError('Nonzero angular slice scale required')
        comparisons[method]=dict(totals=[a,b],signed_difference=a-b,relative_paired_spread=abs(a-b)/denominator)
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed weighted slice manifest')
    output=root/'weighted-slice.json'
    output.write_text(json.dumps(dict(rows=result,comparisons=comparisons,reference_checks=checks),indent=2)+'\n')
    record=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),
                beta=beta,xi_ry=xi,operator_sha256=operator,band=7,results=result,comparisons=comparisons,
                reference_checks=checks,complete_angular_support=True,signed_weights_retained=True,
                fine_points=32768,nodal_gap_count_each_side=512,new_gap_solved=False,
                native_offgrid_field_evaluated=False,whole_response_error_bounded=False,
                physical_response_verified=False,outputs={'weighted-slice.json':identity(output)})
    (root/'weighted-slice-readback.json').write_text(json.dumps(record,indent=2)+'\n');return record


if __name__=='__main__':run(Path.cwd())
