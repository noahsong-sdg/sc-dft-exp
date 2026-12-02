"""Cell/link Maxwell closure for the exact-characteristic specular film.

Finite-k coating sector has zero perturbed field at both insulating surfaces.
A forced outer field is used to probe it; this is not a Bsh acceptance rule.
The background optionally fixes the inner q and field from a saved substrate.
"""
import numpy as np


def geometry(widths):
    h=np.asarray(widths,dtype=float);n=len(h)
    if n<2 or not np.isfinite(h).all() or min(h)<=0:
        raise ValueError('At least two positive finite cells required.')
    distance=(h[:-1]+h[1:])/2
    gradient=np.zeros((n-1,n))
    for i in range(n-1):gradient[i,i:i+2]=[-1/distance[i],1/distance[i]]
    divergence=np.zeros((n,n+1))
    for i in range(n):divergence[i,i:i+2]=[-1/h[i],1/h[i]]
    return h,distance,gradient,divergence


def forced_response(response,widths,gap,wave,coefficient):
    """Solve real-gap and both Maxwell rows, inspect every phase row.

    Unknowns U_cell, theta_internal_link, V_cell, H_outer; V_outer_cell=1.
    No surface Qx unknown and no imposed surface phase/gap boundary equation.
    """
    if wave<=0 or coefficient<=0:raise ValueError('Positive wave/coefficient required.')
    h,distance,gradient,divergence=geometry(widths);n=len(h);count=3*n-1
    magnetic=np.zeros((n+1,count))
    magnetic[1:-1,n:2*n-1]=-wave*np.diag(1/distance)
    magnetic[1:-1,2*n-1:]=gradient
    normal=-wave*magnetic[1:-1]-coefficient*response['jx'][1:-1]
    parallel=-np.einsum('ij,jk->ik',divergence,magnetic)-coefficient*response['jy']
    matrix=np.zeros((count+1,count+1))
    matrix[:-1,:-1]=np.vstack([response['gap_tangent'],normal,parallel])
    matrix[2*n-1,-1]=1/h[0]
    matrix[-1,2*n-1]=1
    rhs=np.zeros(count+1);rhs[-1]=1
    mode=np.linalg.solve(matrix,rhs)
    phase=response['phase']@mode[:-1]
    jx=response['jx']@mode[:-1];jy=response['jy']@mode[:-1]
    ward=np.diff(jx)/h-wave*jy-2*np.sqrt(6)/np.pi*np.asarray(gap)*phase
    # The forced H acts only in the outer cell. At H=0 all phase rows vanish.
    expected=np.zeros(n);expected[0]=-wave*mode[-1]/(coefficient*h[0])
    phase_source=2*np.sqrt(6)/np.pi*np.asarray(gap)*phase
    return dict(h=float(mode[-1]),mode=mode[:-1],phase=phase,
        ward_defect=float(max(abs(ward))),
        phase_closure_defect=float(max(abs(phase_source-expected))),
        retained_residual=float(max(abs(np.einsum('ij,j->i',matrix,mode)-rhs))),
        mode_max=float(max(abs(mode[:-1]))),condition=float(np.linalg.cond(matrix)))


def background(evaluate,widths,coefficient,inner_q,inner_field,seed,tolerance=2e-9):
    """Reconverge gap/current with fixed substrate-side q and magnetic field.

    Cell-center boundary extrapolation is second order; its depth sensitivity
    must be measured before a stack result. No substrate stability is implied.
    """
    h,_,gradient,divergence=geometry(widths);n=len(h)
    columns=np.r_[np.arange(n),np.arange(2*n-1,3*n-1)]
    def assemble(state):
        gap,q=state[:n],state[n:]
        response=evaluate(gap,q,0.)
        magnetic=np.r_[0.,gradient@q,inner_field]
        maxwell=divergence@magnetic+coefficient*response['current']
        mapping=np.zeros((n+1,n));mapping[1:-1]=gradient
        jac=np.c_[np.zeros((n,n)),np.einsum('ij,jk->ik',divergence,mapping)]+coefficient*response['jy'][:,columns]
        boundary=q[-1]+h[-1]*inner_field/2-inner_q
        residual=np.r_[response['gap'],maxwell[1:],boundary]
        end=np.zeros(2*n);end[-1]=1
        matrix=np.vstack([response['gap_tangent'][:,columns],jac[1:],end])
        return residual,matrix,response,float(magnetic[1]+coefficient*h[0]*response['current'][0])
    state=np.array(seed,dtype=float);history=[]
    values=assemble(state)
    for _ in range(18):
        residual,jac,response,outer_field=values;norm=float(max(abs(residual)));history.append(norm)
        if norm<tolerance:
            return dict(gap=state[:n],q=state[n:],outer_field=outer_field,history=history,response=response)
        step=np.linalg.solve(jac,-residual)
        for power in range(12):
            trial=state+step*2.**(-power)
            if min(trial[:n])<=0:continue
            tested=assemble(trial)
            if max(abs(tested[0]))<norm:state=trial;values=tested;break
        else:raise RuntimeError('Cell-film Newton line search failed: '+str(history))
    raise RuntimeError('Cell-film Newton failed: '+str(history))
