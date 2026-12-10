"""Own streamed band7 thermal contraction against an accepted native extraction."""
from collections import Counter,defaultdict
import json
import math
from pathlib import Path
import sys

from band7_thermal_reconstruction import missing_bound,summary
from compact_tile_material import accepted
from compare_legacy_gap import native_arrays
from fetch_public_response_inputs import digest
from fine_band7_readback import metadata,slices
from full_map_segment_analysis import binary,seed_context
from inverse_material_run import check_pins,identity,require
from weighted_gap_slice import contract,compare_reference

R=Path(__file__).resolve().parent


def run(root):
    root=Path(root).resolve();mp=root/'run-manifest.json';before=mp.read_bytes();m=json.loads(before)
    if Path.cwd()!=root or m['cwd']!=str(root) or m['command']!=[sys.executable,str(Path(__file__).resolve())]:
        raise ValueError('Different band7 thermal owner')
    if (root/'band7-thermal-readback.json').exists():raise ValueError('Fresh result required')
    pins=check_pins(m)
    pm,pr,closure=accepted(m['weights_manifest'],m['weights_result'],'weights','fine-band7-readback.json')
    if any(pins.get(k)!=v for k,v in closure.items()):raise ValueError('Different accepted band7 weights')
    diagnostic=Path(m['coefficient_result']);audit=Path(m['support_audit']);full=Path(m['full_root'])
    require(pins,(diagnostic,audit,Path(__file__).resolve(),R/'band7_thermal_reconstruction.py',R/'weighted_gap_slice.py'))
    saved=json.loads(diagnostic.read_text());support=json.loads(audit.read_text())
    for path,sha in saved['input_sha256'].items():
        require(pins,(Path(path),))
        if digest(Path(path))!=sha:raise ValueError('Changed original response input')
    dims,beta,operator,fields=seed_context(full)
    geometry=Path((full/'gap-seed.meta').read_text().splitlines()[3]);_,native=native_arrays(geometry)
    require(pins,(full/'gap-seed.meta',full/'gap-seed.bin',*(geometry/n for n in ('native-init.meta','native-init.bin','full-z.meta','full-z.bin'))))
    original=Path(m['original_gap']);require(pins,(original,))
    if beta!=saved['beta'] or digest(full/'gap-seed.bin')!=digest(original) or str(original) not in saved['input_sha256']:
        raise ValueError('Different original gap/temperature')
    counts=Counter();nodes=defaultdict(dict)
    for side,count in enumerate(dims[:2]):
        for i in range(side*dims[2],side*dims[2]+count):
            if native['bindx'][i]!=7:continue
            cell=native['kindx'][i]-1;counts[side,cell]+=1
            if fields[2][i]<=0:continue
            key=(side,fields[1][i])
            if cell in nodes[key]:raise ValueError('Duplicate gap node')
            nodes[key][cell]=fields[0][i]
    if any(n==1 for n in counts.values()):raise ValueError('Unrepresented band7 single branch')
    wr=Path(pm['cwd']);physical,energies=metadata((wr/'fine-band7.meta').read_text().splitlines())
    derivatives=binary(wr/'derivatives.bin',65536);velocity=derivatives[:32768]
    references={row['xi_ry']:row for row in saved['rows'] if row['band']==7 and row['term']=='thermal'}
    rows=[];bounds=[];complete=[]
    for ix,fine in enumerate(slices(wr/'fine-band7.bin')):
        xi,dx=energies[ix];weights=[dx*d*v*v/(physical[1]*physical[0]**2) for d,v in zip(fine,velocity)]
        absolute=math.fsum(map(abs,weights))
        if all(set(nodes.get((side,xi),{}))==set(range(512)) for side in (0,1)):
            gap=[[nodes[side,xi][cell] for cell in range(512)] for side in (0,1)]
            result=contract(weights,gap,xi,beta)
            if xi not in references:raise ValueError('Missing original complete energy reference')
            checks=[compare_reference(result[side]['coefficient_interpolation'],references[xi][key]['response'],result[side]['coefficient_absolute_sum']) for side,key in enumerate(('left','right'))]
            rows.append(dict(energy_index=ix+1,xi_ry=xi,results=result,reference_checks=checks));complete.append(xi)
        else:
            bounds.append(dict(energy_index=ix+1,xi_ry=xi,absolute_weight=absolute,absolute_thermal_bound=missing_bound(beta,xi,absolute)))
    if sorted(complete)!=sorted(support['complete_energies_ry']) or len(rows)!=53 or len(rows)+len(bounds)!=100:
        raise ValueError('Changed registered complete angular support')
    combined=summary([row['results'] for row in rows],[row['absolute_thermal_bound'] for row in bounds])
    for side,key in enumerate(('left','right')):
        original_sum=math.fsum(row[key]['response'] for row in references.values() if row[key])
        current=combined['coefficient_interpolation']
        if abs(current['totals'][side]-original_sum)>current['absolute_sum_roundoff_and_missing_allowance'][side]:
            raise ValueError('Integrated original band7 thermal replay failed')
    check_pins(m)
    if mp.read_bytes()!=before:raise ValueError('Changed contraction manifest')
    output=root/'band7-thermal.json';output.write_text(json.dumps(dict(rows=rows,missing_support=bounds,comparisons=combined),indent=2,allow_nan=False)+'\n')
    record=dict(terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),beta=beta,operator_sha256=operator,
                band=7,complete_energies=53,bounded_energies=47,comparisons=combined,
                roundoff_scope="512eps*sumabs contraction/summation model; not a thermal-transcendental or gap-error certificate",new_gap_solved=False,
                native_offgrid_field_evaluated=False,whole_response_error_bounded=False,physical_response_verified=False,
                outputs={'band7-thermal.json':identity(output)})
    (root/'band7-thermal-readback.json').write_text(json.dumps(record,indent=2,allow_nan=False)+'\n');return record


if __name__=='__main__':run(Path.cwd())
