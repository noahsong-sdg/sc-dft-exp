"""Independent saved occupations, resumed action and COMPLETE partner controls."""
import math
from pathlib import Path
from compare_legacy_gap import native_arrays
from temperature_candidate_readback import vector
from temperature_z_run import expected_beta
from temperature_residual_readback import case_readback

def readback(root,geometry,completed,candidate,context,previous,done):
    if done<64 or done%64:raise ValueError("Invalid completion prefix")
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
    report,saved=case_readback(root/'full',[done+1,counts[0]],str(previous),context,counts)
    residual=[-a/(1+b)-d for a,b,d in zip(saved,z,gap)]
    if not all(map(math.isfinite,residual)):raise ValueError('Nonfinite full residual')
    active=[i for g,count in enumerate(counts[:2]) for i in range(g*n,g*n+count)]
    rinf=max(abs(residual[i]) for i in active)
    ratio=math.sqrt(math.fsum(residual[i]**2 for i in active)/math.fsum(gap[i]**2 for i in active))
    norms=dict(infinity_ry=rinf,rms_residual_over_rms_gap=ratio,infinity_limit_ry=1e-10,rms_ratio_limit=1e-5)
    qualified=rinf<=1e-10 and ratio<=1e-5
    if (root/'native.log').read_text().count('TEMPERATURE_2K_COMPLETION_ACTION_PASS')!=1:
        raise ValueError('Missing nonlinear native action marker')
    controls=vector(root/'completion-controls.bin',18)
    lines=(root/'completion-controls.meta').read_text().splitlines()
    indices=[1,max(1,done//2),done,done+1,(done+1+counts[0])//2,counts[0],1,max(1,counts[1]//2),counts[1]]
    error=max(abs(a-b) for a,b in zip(controls[:9],controls[9:]));largest=max(map(abs,controls[:9]))
    bound=2e-13+2e-12*largest
    if (len(lines)!=4 or lines[0]!='temperature-2K-complete-prefix-controls-v1' or lines[1]!=context
            or list(map(int,lines[2].split()))!=[done,*indices]
            or list(map(float,lines[3].split()))!=[error,bound,largest] or error>bound):
        raise ValueError('Invalid complete imported/new native controls')
    selected=[saved[i-1] for i in indices[:6]]+[saved[n+i-1] for i in indices[6:]]
    if max(abs(a-b) for a,b in zip(selected,controls[9:]))>bound:
        raise ValueError('Saved complete action/control mismatch')
    return dict(temperature_kelvin=2,imported_left_rows=done,complete_partner_control_indices=indices,
                complete_partner_control_error=error,complete_partner_control_bound=bound,beta=beta,context_sha256=context,phase="completion",cases=[report],
                nonlinear_occupation_error=weight_error,nonlinear_occupation_bound=weight_bound,
                imported_prefix_preserved=True,full_native_action_computed=True,residual=norms,
                full_native_residual_verified=qualified,full_space_conditioning_verified=False,physical_response_verified=False)
