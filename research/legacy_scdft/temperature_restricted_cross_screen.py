"""Saved-data RIGHT-output/first64 LEFT-input point screen; no native kernels."""
import array
import json
import math
from pathlib import Path
import resource
import time

from block_factor_readback import vector
from compact_tile_material import accepted
from inverse_material_run import check_pins,identity,require
from restricted_cross_screen import screen
from stream_inverse_action import column
from temperature_cross_projection_combined import parents as combined_parents

R=Path(__file__).resolve().parent


def matrix(values,rows,cols):
    return [[values[j*rows+i] for j in range(cols)] for i in range(rows)]


def prefix(path,count):
    with Path(path).open('rb') as stream:return column(stream,count)


def analyze(manifest,result):
    began=time.perf_counter();mp,rp=Path(manifest).absolute(),Path(result).absolute()
    m,recorded,pins=accepted(mp,rp,'projection','combined-projection-readback.json')
    measured=recorded.get('measured',{})
    if (m['counts']!=[66867,67940] or m['rank']!=58 or m['stopat']!=64 or m['temperature_kelvin']!=2
            or recorded.get('independent_persisted_recheck') is not True
            or measured.get('complete_H') is not False or measured.get('complete_G') is not False
            or recorded.get('source_ci')!=m.get('source_ci') or m.get('source_ci',{}).get('conclusion')!='success'
            or m.get('source_ci',{}).get('headSha')!=m.get('source_commit')
            or measured.get('weighted_square_controls')!=4
            or any(measured.get('projections',{}).get(k,{}).get('independent_coefficients')!=18
                   or measured.get('projections',{}).get(k,{}).get('all_coefficients_compared')!=58*(66867+67940) for k in ('h','g'))):
        raise ValueError('Unaccepted restricted screen parent')
    data=combined_parents(m['parent_manifest'],m['parent_result'])
    if any(m[k]!=v for k,v in data.items() if k!='pins') or any(pins.get(k)!=v for k,v in data['pins'].items()):
        raise ValueError('Different restricted screen closure')
    def parent(path):
        path=Path(path);require(pins,(path,));return json.loads(path.read_text())
    blocked=parent(m['parent_manifest']);layout=parent(blocked['parent_manifest'])
    resolvent=parent(layout['parent_manifest']);spectrum=parent(resolvent['parent_manifest'])
    left,right=m['counts'];n=left+right;rank=m['rank'];width=m['stopat']
    if any(context['counts']!=m['counts'] or context['rank']!=rank or context['upath']!=m['upath']
           or context['cpath']!=m['cpath'] for context in (resolvent,spectrum)):
        raise ValueError('Different restricted factor context')
    sr=Path(spectrum['cwd'])/'unit';rr=Path(resolvent['cwd']);root=Path(m['cwd'])
    names=(sr/'block-factor-control.in',sr/'scaling.bin',sr/'block-2-factor-singular.bin',sr/'block-2-factor-vt.bin',
           rr/'block-2-matrix.bin',rr/'block-2-inverse.bin',root/'combined-h.bin',root/'combined-g.bin')
    require(pins,names)
    control=['saved-block-factor-spectrum-v1',m['upath'],m['cpath'],str(Path(spectrum['cwd'])/'diagonal.bin'),str(sr/'scaling.bin'),f'{left} {right} {rank}']
    if (sr/'block-factor-control.in').read_text().splitlines()!=control or any(x!=1 for x in vector(sr/'scaling.bin',n)):
        raise ValueError('Unit factor spectrum required')
    for name in ('temperature_restricted_cross_screen.py','restricted_cross_screen.py'):
        item=identity(R/name);pins[item['path']]=item
    small_h=matrix(prefix(root/'combined-h.bin',rank*width),rank,width)
    small_g=matrix(prefix(root/'combined-g.bin',rank*width),rank,width)
    c=matrix(prefix(m['cpath'],rank*width),rank,width)
    w=matrix(vector(rr/'block-2-inverse.bin',rank*rank),rank,rank)
    small_m=matrix(vector(rr/'block-2-matrix.bin',rank*rank),rank,rank)
    singular=vector(sr/'block-2-factor-singular.bin',rank)
    vt=matrix(vector(sr/'block-2-factor-vt.bin',rank*rank),rank,rank)
    if any(x<0 for x in singular):raise ValueError('Invalid unit U singular values')
    gram=[[math.fsum((singular[a]*vt[a][k])*(singular[a]*vt[a][l]) for a in range(rank))
           for l in range(rank)] for k in range(rank)]
    state=vector(Path(m['statepath']),5*n);d=state[4*n:4*n+width]
    raw=measured['independently_reconstructed_raw_squares'][1]
    point=screen(small_h,small_g,c,w,small_m,gram,d,raw)
    u=vector(Path(m['upath']),n*rank)
    # Sample ORIGINAL full-RIGHT Gram sums, not a second SVD identity.
    gram_ratios=[]
    for k in sorted({0,(rank-1)//2,rank-1}):
        for l in sorted({0,(rank-1)//2,rank-1}):
            terms=[u[k*n+i]*u[l*n+i] for i in range(left,n)]
            expected=math.fsum(terms);bound=1e-28+1e-10*math.fsum(map(abs,terms))
            error=abs(gram[k][l]-expected)
            if not math.isfinite(error) or error>bound:raise ValueError('Original U Gram mismatch')
            gram_ratios.append(error/bound)
    controls=[]
    for j in sorted({0,31,width-1}):
        bi,offset=divmod(j,32);tilewidth=(32,width-32)[bi]
        with Path(m['kernels'][bi]).open('rb') as stream:
            stream.seek(8*(right*tilewidth+offset*right));kernel=column(stream,right)
        xi,dk=state[n+j],state[2*n+j]
        weight=dk/2*(m['beta']/2 if xi==0 else math.tanh(m['beta']*abs(xi)/2)/abs(xi))
        a=array.array('d',(-kernel[i]*weight/(1+state[3*n+left+i]) for i in range(right)))
        low=point['low'];terms=[]
        for i in range(right):
            value=(a[i]+math.fsum(u[k*n+left+i]*low[k][j] for k in range(rank)))*d[j]
            terms.append(value*value)
        direct=math.fsum(terms);raw_j=math.fsum((x*d[j])**2 for x in a)
        cross_j=2*math.fsum(d[j]**2*low[k][j]*small_g[k][j] for k in range(rank))
        low_j=math.fsum(d[j]**2*low[k][j]*gram[k][l]*low[l][j] for k in range(rank) for l in range(rank))
        predicted=math.fsum((raw_j,cross_j,low_j));bound=1e-28+1e-10*math.fsum(map(abs,(raw_j,cross_j,low_j)))
        error=abs(direct-predicted)
        if not math.isfinite(error) or error>bound:raise ValueError('Original-factor full column mismatch')
        controls.append(dict(input_left_column=j+1,output_right_states=right,direct_squared_norm=direct,
                             expansion_squared_norm=predicted,error_over_bound=error/bound))
    check_pins(dict(files=list(pins.values())))
    return dict(point={k:v for k,v in point.items() if k!='low'},original_gram_entries_checked=9,gram_max_error_over_bound=max(gram_ratios),
                original_full_column_controls=controls,orientation='RIGHT output, first64 LEFT inputs',
                output_states=right,complete_input_columns=width,complete_opposite_orientation=False,
                full_frobenius_route_numerically_excluded=point['frobenius_point']>1,
                operator_two_norm_criterion_rejected=False,full_norm_certified=False,physical_response_verified=False,u_factor_gram_error_enclosed=False,
                source_files={name:identity(R/name) for name in ('temperature_restricted_cross_screen.py','restricted_cross_screen.py')},
                checked_input_identities=len(pins),wall_s=time.perf_counter()-began,
                process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                new_native_kernel_calls=0,guarded_native_total_unchanged=True)
