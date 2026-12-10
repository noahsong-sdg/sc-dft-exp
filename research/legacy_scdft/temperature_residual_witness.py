"""Reject a candidate from complete left rows; never certify a partial action."""
import json
import math
from pathlib import Path
import sys

from compact_tile_material import accepted
from temperature_candidate_readback import vector
from temperature_residual_readback import readback


def witness(index, action, gap, z, action_bound, threshold=1e-10):
    values=(action,gap,z,action_bound,threshold)
    if (not isinstance(index,int) or index<1 or not all(map(math.isfinite,values))
            or 1+z<=0 or action_bound<0 or threshold<=0):
        raise ValueError('Invalid complete-row residual witness')
    residual=-action/(1+z)-gap
    # Control tolerance is an arithmetic comparison allowance, not a physics
    # error certificate. Carry it conservatively when making this rejection.
    allowance=action_bound/(1+z)+8*sys.float_info.epsilon*(abs(action/(1+z))+abs(gap))
    lower=max(0.,abs(residual)-allowance)
    return dict(left_index=index,residual_ry=residual,comparison_allowance_ry=allowance,
                infinity_norm_lower_bound_ry=lower,threshold_ry=threshold,
                rejected=lower>threshold)


def evaluate(manifest,result):
    m,r,closure=accepted(manifest,result,'residual','temperature-residual-readback.json')
    if m['phase']!='qualification' or m['temperature_kelvin']!=2 or r['temperature_kelvin']!=2:
        raise ValueError('Expected accepted 2K qualification')
    cm,cr,cp=accepted(m['candidate_manifest'],m['candidate_result'],'candidate','temperature-candidate-readback.json')
    zm,zr,zp=accepted(m['oracle_manifest'],m['oracle_result'],'temperatureoracle','temperature-oracle-readback.json')
    if (cr['reduced_candidate_verified'] is not True or cr['temperature_kelvin']!=2 or zr['temperature_kelvin']!=2
            or any(closure.get(k)!=v for k,v in {**cp,**zp}.items())):
        raise ValueError('Different accepted candidate/Z closure')
    root=Path(m['cwd']);geometry=Path(zm['geometry_root'])
    completed=Path(json.loads(Path(zm['completed_manifest']).read_text())['cwd'])
    candidate=Path(cm['cwd'])
    checked=readback(root,geometry,completed,candidate,m['context_sha256'],'qualification')
    if checked['context_sha256']!=r['context_sha256'] or not checked['direct_split_bitwise_equal']:
        raise ValueError('Different qualification context')
    dims=list(map(int,(candidate/'temperature-candidate.meta').read_text().splitlines()[1].split()))
    n,rank=dims[2],dims[4]
    gap=vector(candidate/'temperature-candidate.bin',2*rank+4*n)[2*rank:2*rank+2*n]
    z=vector(completed/'full-z.bin',2*n)
    witnesses=[]
    for name,case in zip(('direct','head','tail'),checked['cases']):
        first,last=case['rows']
        controls=vector(root/name/'residual-controls.bin',12)
        # Only the first three uncached values have complete partner sums.
        # Right controls are increments across a partial row range: unusable here.
        for slot,index in enumerate((first,(first+last)//2,last)):
            row=witness(index,controls[slot],gap[index-1],z[index-1],case['uncached_bound'])
            row.update(case=name,uncached_action_ry=controls[slot],tiled_action_ry=controls[6+slot],
                       gap_ry=gap[index-1],z=z[index-1])
            witnesses.append(row)
    return dict(temperature_kelvin=2,context_sha256=m['context_sha256'],accepted_closure_pin_count=len(closure),
                witnesses=witnesses,candidate_rejected=any(w['rejected'] for w in witnesses),
                infinity_norm_lower_bound_ry=max(w['infinity_norm_lower_bound_ry'] for w in witnesses),
                full_native_action_computed=False,full_native_residual_verified=False,
                full_rms_ratio_measured=False,physical_response_verified=False,
                interpretation='Complete-row rejection under qualified sampled arithmetic; no acceptance or physical uncertainty claim')


if __name__=='__main__':
    if len(sys.argv)!=3:raise SystemExit('usage: temperature_residual_witness.py MANIFEST RESULT')
    print(json.dumps(evaluate(*sys.argv[1:]),indent=2))
