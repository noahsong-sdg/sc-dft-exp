"""Periodic model checks of the current functional, not a material stiffness."""
import json
import math
from pathlib import Path

from linear_response import stiffness


def band(x,y):
    return (-2*math.cos(x)-.8*math.cos(y)-.3*math.cos(2*x+y)-.23,
            2*math.sin(x)+.6*math.sin(2*x+y),
            2*math.cos(x)+1.2*math.cos(2*x+y))


def gap_field(x,y,kind):
    if kind=='normal':return 0.,0.
    if kind=='uniform':return .4,0.
    if kind=='varying':return .4+.07*math.cos(x)+.04*math.cos(y),-.07*math.sin(x)
    raise ValueError('Declared periodic gap field required')


def softplus(x):
    return max(x,0.)+math.log1p(math.exp(-abs(x)))


def condensation(x,y,q,beta,gap):
    """Fixed-gap grand-potential difference: displaced bands, no derivatives."""
    plus=band(x+q/2,y)[0];minus=band(x-q/2,y)[0]
    mean=(plus+minus)/2;split=(plus-minus)/2
    energy=math.hypot(mean,gap);normal=abs(mean)
    def omega(e):
        return mean-e-(softplus(-beta*(e+split))+softplus(-beta*(e-split)))/beta
    return omega(energy)-omega(normal)


def evaluate(nodes,beta,kind,phase_steps=()):
    if type(nodes) is not int or nodes<2 or not math.isfinite(beta) or beta<=0:
        raise ValueError('Periodic quadrature and positive inverse temperature required')
    gap_field(0.,0.,kind)
    if any(not math.isfinite(q) or q<=0 for q in phase_steps):raise ValueError('Positive phase steps required')
    weight=1./nodes**2;velocity=[];gradient=[];potentials={q:[] for q in (0.,*phase_steps)} if phase_steps else {}
    def states():
        for i in range(nodes):
            x=2*math.pi*i/nodes
            for j in range(nodes):
                y=2*math.pi*j/nodes;xi,v,h=band(x,y);gap,dgap=gap_field(x,y,kind)
                energy=math.hypot(xi,gap);t=math.tanh(beta*energy/2)
                # Independent reference uses cosh, not linear_response.sech2.
                s=1/math.cosh(beta*energy/2)**2
                velocity.append(weight*v*v*gap*gap/(energy*energy)*(t/energy-beta*s/2))
                gradient.append(weight*v*xi*gap/(energy*energy)*(beta*s/2-t/energy)*dgap)
                for q,terms in potentials.items():terms.append(weight*condensation(x,y,q,beta,gap))
                yield xi,gap,weight,v/2,h/8
    current=2*stiffness(states(),beta);reference=math.fsum(velocity);extra=math.fsum(gradient)
    phases={str(q):8*(math.fsum(potentials[q])-math.fsum(potentials[0.]))/(q*q) for q in phase_steps}
    return dict(nodes=nodes,beta=beta,gap_kind=kind,twice_hartree_slope=current,
                conventional_form=reference,gap_gradient_term=extra,
                integrated_identity_error=current-reference-extra,phase_stiffness=phases)


def campaign_control():
    rows=[]
    for beta in (4.,8.,12.):
        for kind in ('normal','uniform','varying'):
            coarse=evaluate(256,beta,kind);fine=evaluate(512,beta,kind)
            error=abs(fine['twice_hartree_slope']-coarse['twice_hartree_slope'])
            if error>1e-9 or abs(fine['integrated_identity_error'])>1e-9:
                raise ValueError('Registered periodic quadrature/identity bound failed')
            if kind=='normal' and fine['twice_hartree_slope']!=0:
                raise ValueError('Normal-state cancellation failed')
            rows.append(dict(coarse=coarse,fine=fine,refinement_error=error))
    phase=[]
    for kind in ('uniform','varying'):
        row=evaluate(256,4.,kind,(.01,.005))
        a,b=(row['phase_stiffness'][str(q)] for q in (.01,.005));richardson=(4*b-a)/3
        error=abs(richardson-row['twice_hartree_slope'])
        if error>1e-7:raise ValueError('Independent grand-potential curvature bound failed')
        phase.append(dict(row=row,richardson=richardson,error=error))
    return dict(periodic_cases=rows,grand_potential_cases=phase,
                identity_absolute_tolerance=1e-9,phase_absolute_tolerance=1e-7,
                native_material_evaluated=False,physical_mass_or_vertex_qualified=False,
                whole_response_error_bounded=False)


if __name__=='__main__':
    root=Path.cwd();path=root/'lattice-current-result.json'
    if path.exists():raise ValueError('Fresh model-control output required')
    path.write_text(json.dumps(campaign_control(),indent=2,allow_nan=False)+'\n')
