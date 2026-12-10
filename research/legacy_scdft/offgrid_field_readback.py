"""Offgrid evaluator invariants and local coefficient diagnostic, not an error bound."""
import math
from anisotropic_moment_analysis import coefficients


def analyze(text,registration):
    results={}
    for line in text.splitlines():
        parts=line.split()
        if len(parts)!=5:raise ValueError('Offgrid row schema')
        key=tuple(map(int,parts[:2]));values=list(map(float,parts[2:]))
        if key not in {(tr,p) for tr in (1,2) for p in range(1,9)} or key in results:
            raise ValueError('Offgrid row coverage')
        if not all(map(math.isfinite,values)) or 1+values[0]<=0:
            raise ValueError('Offgrid finite normalization domain')
        if abs(values[2]+values[1]/(1+values[0]))>2e-18+2e-13*abs(values[2]):
            raise ValueError('Offgrid normalization identity')
        results[key]=values
    if len(results)!=16:raise ValueError('Complete offgrid rows required')
    checks=[]
    def compare(label,a,b):
        errors=[abs(x-y) for x,y in zip(a,b)]
        bounds=[2e-13+2e-12*abs(x) for x in b]
        if any(e>bound for e,bound in zip(errors,bounds)):raise ValueError(label+' failed')
        checks.append(dict(label=label,errors=errors,bounds=bounds))
    for tr in (1,2):
        for point,ref in zip((1,5),registration['endpoint_references']):
            compare('saved endpoint',[results[tr,point][0],results[tr,point][2]],
                    [ref['Z'],ref['normalized_map_ry']])
        for original,copy in ((2,6),(3,7),(4,8)):
            compare('periodicity',results[tr,copy],results[tr,original])
    for point in range(1,9):compare('time reversal',results[2,point],results[1,point])
    diagnostic=[]
    for tr in (1,2):
        left,right=results[tr,1][2],results[tr,5][2]
        for point,fraction in ((2,.25),(3,.5),(4,.75)):
            field=results[tr,point][2];linear=(1-fraction)*left+fraction*right
            actual_c=coefficients(registration['xi_ry'],field,registration['beta'])[0]
            linear_c=coefficients(registration['xi_ry'],linear,registration['beta'])[0]
            diagnostic.append(dict(time_reversal=tr==2,fraction=fraction,field_gap_ry=field,
                                   linear_endpoint_gap_ry=linear,gap_difference_ry=field-linear,
                                   field_thermal_coefficient=actual_c,linear_thermal_coefficient=linear_c,
                                   thermal_coefficient_difference=actual_c-linear_c))
    return dict(rows=[dict(time_reversal=tr==2,point=p,values=v) for (tr,p),v in sorted(results.items())],
                invariant_checks=checks,local_diagnostic=diagnostic,
                global_response_error_bounded=False,microscopic_convergence_test=False)


def expansion(text):
    seen=set();result=[]
    for line in text.splitlines():
        parts=line.split()
        if len(parts)!=7:raise ValueError('Offgrid expansion schema')
        key=tuple(map(int,parts[:2]));lo,hi,wlo,whi=map(float,parts[2:6]);count=int(parts[6])
        if key not in {(tr,p) for tr in (1,2) for p in range(1,9)} or key in seen:
            raise ValueError('Offgrid expansion coverage')
        if not all(map(math.isfinite,(lo,hi,wlo,whi))) or not 0<lo<=hi or not 0<=wlo<=whi<=1 or count<1:
            raise ValueError('Positive normalized convex expansion required')
        seen.add(key);result.append(dict(tr=key[0],point=key[1],normalizer_min=lo,normalizer_max=hi,
                                         weight_min=wlo,weight_max=whi,nonzero_weights=count))
    if len(seen)!=16:raise ValueError('Complete offgrid expansions required')
    return result


def periodic_interactions(path,block=8*(20*26*512+3*2*512+3*512)):
    if path.stat().st_size!=16*block:raise ValueError('Offgrid payload size')
    with path.open('rb') as f:
        for tr in (0,1):
            for original,copy in ((1,5),(2,6),(3,7)):
                f.seek((tr*8+original)*block);a=f.read(block)
                f.seek((tr*8+copy)*block);b=f.read(block)
                if a!=b:raise ValueError('Periodic interaction bytes differ')
    return True
