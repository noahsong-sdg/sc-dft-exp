"""Independent persisted nonlinear occupations, action controls and full residual."""
import math
from pathlib import Path
import struct

from compare_legacy_gap import native_arrays
from temperature_candidate_readback import vector
from temperature_z_run import expected_beta

HEADER='temperature-2K-native-residual-action-v1; unnormalized'


def checkpoint(root,context,counts,done):
    root=Path(root);lines=(root/'linear-image-checkpoint.meta').read_text().splitlines();n=counts[2]
    if (len(lines)!=4 or lines[0]!='ordered-linear-image-checkpoint-v1; unnormalized partial sums'
            or lines[1]!=context or list(map(int,lines[2].split()))!=[*counts[:3],1,done]
            or float(lines[3])!=expected_beta(2)):
        raise ValueError('Stale nonlinear action checkpoint')
    values=vector(root/'linear-image-checkpoint.bin',2*n)
    if any(values[done:n]) or any(values[n+counts[1]:]):raise ValueError('Nonzero uncomputed/padded action')
    return values


def case_readback(root,rows,previous,context,counts):
    root=Path(root);first,last=rows;n=counts[2]
    if (first<1 or last<first or last>counts[0] or (first-1)%64 or (last!=counts[0] and last%64)
            or ((first==1)!=(previous=='-'))):raise ValueError('Invalid nonlinear action range')
    prior=[0.]*(2*n) if previous=='-' else checkpoint(previous,context,counts,first-1)
    completed=[i for i in range(first,last+1) if i%8192==0 or i==last]
    old=prior;old_completed=first-1
    for done in completed:
        saved=checkpoint(root/f'checkpoint-{done:06d}',context,counts,done)
        if any(struct.pack('=d',a)!=struct.pack('=d',b) for a,b in zip(saved[:old_completed],old[:old_completed])):
            raise ValueError('Changed completed nonlinear action rows')
        old=saved;old_completed=done
    lines=(root/'residual-diagnostics.meta').read_text().splitlines()
    if len(lines)!=4 or lines[0]!=HEADER or lines[1]!=context or list(map(int,lines[2].split()))!=rows:
        raise ValueError('Stale nonlinear action diagnostics')
    diagnostics=list(map(float,lines[3].split()))
    values=vector(root/'residual-controls.bin',12);expected,actual=values[:6],values[6:]
    error=max(abs(a-b) for a,b in zip(expected,actual));largest=max(map(abs,expected));bound=2e-13+2e-12*largest
    if (len(diagnostics)!=4 or not all(map(math.isfinite,diagnostics)) or diagnostics[0]<=0
            or diagnostics[1:]!=[error,bound,largest] or error>bound):raise ValueError('Uncached nonlinear action mismatch')
    selected=[saved[i-1] for i in (first,(first+last)//2,last)]
    selected += [saved[n+i-1]-prior[n+i-1] for i in (1,max(1,counts[1]//2),counts[1])]
    if max(abs(a-b) for a,b in zip(selected,actual))>bound:raise ValueError('Persisted nonlinear action/control mismatch')
    return dict(rows=rows,rows_wall_s=diagnostics[0],uncached_error=error,uncached_bound=bound,
                internal_checkpoints=completed,completed_left_bytes_preserved=True),saved


def readback(root,geometry,completed,candidate,context,phase):
    root,geometry,completed,candidate=map(Path,(root,geometry,completed,candidate))
    counts,state=native_arrays(geometry);n=counts[2];beta=expected_beta(2)
    if counts[:4]!=[66867,67940,67940,100]:raise ValueError('Different nonlinear material geometry')
    cm=(candidate/'temperature-candidate.meta').read_text().splitlines()
    if len(cm)!=7:raise ValueError('Stale nonlinear candidate handoff')
    dims=list(map(int,cm[1].split()));rank=dims[4] if len(dims)==6 else 0
    if (len(cm)!=7 or cm[0]!='temperature-2K-nonlinear-candidate-v1; FULL native residual required'
            or dims!=[*counts[:4],rank,2] or not 1<=rank<=64 or float(cm[2].split()[0])!=beta):
        raise ValueError('Stale nonlinear candidate handoff')
    gap=vector(candidate/'temperature-candidate.bin',2*rank+4*n)[2*rank:2*rank+2*n]
    weights=vector(root/'nonlinear-weights.bin',2*n)
    expected=[]
    for x,d,w in zip(state['xi'],gap,state['dk']):
        energy=math.hypot(x,d)
        expected.append(0. if energy==0 else w/2*d/energy*(-math.expm1(-beta*energy))/(1+math.exp(-beta*energy)))
    weight_error=max(abs(a-b) for a,b in zip(weights,expected));weight_bound=5e-15+5e-14*max(map(abs,expected))
    if weight_error>weight_bound:raise ValueError('Independent nonlinear occupation mismatch')
    zm=(completed/'full-z.meta').read_text().splitlines()
    if (len(zm)!=4 or zm[0]!='native-Z-v1; binary64 Fortran order' or list(map(int,zm[1].split()))!=[*counts[:4],1]
            or float(zm[2].split()[0])!=beta or zm[3].strip()!='F'):raise ValueError('Stale full2K Z')
    z=vector(completed/'full-z.bin',2*n)
    if any(1+a<=0 for a in z):raise ValueError('Invalid nonlinear renormalization')
    if phase=='qualification':
        cases=[('direct',[1,128],'-'),('head',[1,64],'-'),('tail',[65,128],str(root/'head/checkpoint-000064'))]
    elif phase=='full':cases=[('full',[1,counts[0]],'-')]
    else:raise ValueError('Unknown residual phase')
    reports=[]
    for name,rows,previous in cases:
        report,saved=case_readback(root/name,rows,previous,context,counts);reports.append(report)
    equal=False;norms=None;qualified=False
    if phase=='qualification':
        equal=((root/'direct/checkpoint-000128/linear-image-checkpoint.bin').read_bytes()==
               (root/'tail/checkpoint-000128/linear-image-checkpoint.bin').read_bytes())
        if not equal:raise ValueError('Nonlinear direct/split actions differ')
    else:
        residual=[-a/(1+b)-d for a,b,d in zip(saved,z,gap)]
        if not all(map(math.isfinite,residual)):raise ValueError('Nonfinite full residual')
        active=[i for g,count in enumerate(counts[:2]) for i in range(g*n,g*n+count)]
        rinf=max(abs(residual[i]) for i in active)
        ratio=math.sqrt(math.fsum(residual[i]**2 for i in active)/math.fsum(gap[i]**2 for i in active))
        norms=dict(infinity_ry=rinf,rms_residual_over_rms_gap=ratio,infinity_limit_ry=1e-10,rms_ratio_limit=1e-5)
        qualified=rinf<=1e-10 and ratio<=1e-5
    if (root/'native.log').read_text().count('TEMPERATURE_2K_NATIVE_RESIDUAL_ACTION_PASS')!=1:
        raise ValueError('Missing nonlinear native action marker')
    return dict(temperature_kelvin=2,beta=beta,context_sha256=context,phase=phase,cases=reports,
                nonlinear_occupation_error=weight_error,nonlinear_occupation_bound=weight_bound,
                direct_split_bitwise_equal=equal,full_native_action_computed=phase=='full',residual=norms,
                full_native_residual_verified=qualified,full_space_conditioning_verified=False,physical_response_verified=False)
