"""Freeze metadata-selected native row reproduction controls, not held-out physics."""
from collections import Counter
import json
import math
from pathlib import Path
import sys

from compare_legacy_gap import native_arrays, digest
from full_map_segment_analysis import binary, seed_context
from inverse_material_run import identity


def select(xi, weights, cells, bands, beta):
    if (not xi or len({len(x) for x in (xi,weights,cells,bands)})!=1
            or not math.isfinite(beta) or beta<=0
            or any(not math.isfinite(x) for x in (*xi,*weights))
            or any(type(k) is not int or k<1 for k in (*cells,*bands))):
        raise ValueError('Finite aligned native row metadata required')
    counts=Counter(zip(cells,bands))
    eligible=[i for i,x in enumerate(xi) if x!=0 and weights[i]>0 and bands[i]==7
              and counts[(cells[i],7)]>=2]
    if not eligible:raise ValueError('Resolved positive-weight nonzero-energy band7 rows required')
    chosen=[]
    for target in (-1.,0.,1.):
        available=[i for i in eligible if i not in chosen]
        if not available:raise ValueError('Distinct energy controls required')
        chosen.append(min(available,key=lambda i:(abs(beta*xi[i]-target),cells[i],i)))
    boundary=max(cells[i] for i in eligible)
    available=[i for i in eligible if cells[i]==boundary and i not in chosen]
    if not available:raise ValueError('Distinct boundary control required')
    chosen.append(min(available,key=lambda i:(abs(xi[i]),i)))
    return chosen


def register(root,recorded_path,destination):
    root=Path(root).resolve();recorded_path=Path(recorded_path).resolve();destination=Path(destination)
    if destination.exists():raise ValueError('Fresh registration output required')
    record=json.loads(recorded_path.read_text());dims,beta,operator,fields=seed_context(root)
    if (record.get('terminal_guard_pass') is not True or record.get('complete_left_row_coverage') is not True
            or record['checkpoint']['dimensions']!=dims[:3] or record['checkpoint']['beta']!=beta):
        raise ValueError('Complete recorded native reference required')
    manifest_path=root/'run-manifest.json'
    if digest(manifest_path)!=record.get('manifest_sha256'):
        raise ValueError('Recorded reference manifest differs')
    manifest=json.loads(manifest_path.read_text());pins={x['path']:x for x in manifest['files']}
    for name,sha in {**record['checkpoint']['sha256'],**record['full_candidate']['full_readback']['sha256']}.items():
        if digest(root/name)!=sha:raise ValueError('Changed saved row reference: '+name)
    n=2*dims[2];state=binary(root/'full-map-checkpoint-state.bin',8*n)
    for j,f in enumerate(fields):
        if state[j*n:(j+1)*n].tobytes()!=f.tobytes():raise ValueError('State/source binding differs')
    full=binary(root/'full-map.bin',4*n);image=binary(root/'linear-image-checkpoint.bin',4*n)
    if full[:n].tobytes()!=fields[0].tobytes():raise ValueError('Saved map gap differs')
    geometry=Path((root/'gap-seed.meta').read_text().splitlines()[3]);_,native=native_arrays(geometry)
    context_paths=[root/'gap-seed.meta',root/'gap-seed.bin',geometry/'native-init.meta',
                   geometry/'native-init.bin',geometry/'full-z.meta',geometry/'full-z.bin']
    if any(pins.get(str(p))!=identity(p) for p in context_paths):
        raise ValueError('Recorded reference input context differs')
    active=dims[0];chosen=select(fields[1][:active],fields[2][:active],
                               native['kindx'][:active],native['bindx'][:active],beta)
    rows=[]
    for label,i in zip(('beta_xi_near_minus1','beta_xi_near0','beta_xi_near_plus1','last_supported_cell'),chosen):
        value=-image[i]/(1+fields[3][i]);bound=2e-18+2e-13*abs(value)
        if abs(value-(full[i]+full[n+i]))>bound:raise ValueError('Reference map normalization differs')
        rows.append(dict(label=label,side=1,index=i+1,cell=native['kindx'][i],band=7,
                         xi_ry=fields[1][i],beta_xi=beta*fields[1][i],weight=fields[2][i],
                         gap_ry=fields[0][i],Z=fields[3][i],unnormalized_map=image[i],
                         normalized_map_ry=value,residual_ry=full[n+i]))
    paths=[Path(__file__).resolve(),recorded_path,manifest_path,root/'gap-seed.meta',root/'gap-seed.bin',
           geometry/'native-init.meta',geometry/'native-init.bin',geometry/'full-z.meta',geometry/'full-z.bin',
           *(root/name for name in record['checkpoint']['sha256']),root/'full-map.bin',root/'full-map.txt']
    result=dict(schema='offgrid-row-reproduction-registration-v1',dimensions=dims,beta=beta,
                operator_sha256=operator,rows=rows,files=[identity(p) for p in paths],
                selection_uses_new_outcomes=False,held_out_conditioning_validation=False,
                new_native_evaluation_performed=False,physical_response_verified=False,
                scope='Existing saved-value reproduction controls only; no new stationarity or off-grid qualification')
    destination.write_text(json.dumps(result,indent=2)+'\n');return result


if __name__=='__main__':register(*sys.argv[1:])
