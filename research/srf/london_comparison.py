"""Bulk-calibrated London baseline, not a causal isolation of nonlocality.

Kubo 2021 arXiv:2006.12003 Eqs.21-23. Calibrating its bulk limits with
selected numerical crossings is exploratory, not physical validation.
"""
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from stability import bulk_gap, matsubara_rule


def screening(thickness, coating_lambda, substrate_lambda):
    """Return coating-current gain c1 and field attenuation c2."""
    u=np.asarray(thickness)/coating_lambda
    r=substrate_lambda/coating_lambda
    c2=np.cosh(u)+r*np.sinh(u)
    return c2/(np.sinh(u)+r*np.cosh(u)),c2


def penetration_depth(clean_lambda,gamma,ratio):
    """Homogeneous zero-flow Born stiffness, spherical s-wave Fermi surface.

    At zero flow the angular mean of the first-order self-energy vanishes;
    <vy^2>=1/3 leaves sum w Delta^2/[E^2(E+Gamma)]. No extra dirty
    penetration-depth rescaling is applied to the production calculation.
    """
    n,w=matsubara_rule(8);factor=2*ratio*np.exp(.5772156649015329)
    omega=factor*(n+.5);weight=factor*w;delta=bulk_gap(ratio)
    energy=np.hypot(omega,delta)
    stiffness=float(np.dot(weight,delta**2/(energy**2*(energy+gamma))))
    return float(clean_lambda/np.sqrt(stiffness)),stiffness


def main():
    root=Path(__file__).parent;output=root/'london_comparison.json'
    if output.exists():raise FileExistsError(output)
    began=time.monotonic()
    source='born_coating_depth64_corrected.json'
    material=json.loads((root/source).read_text())['settings']['parent_settings']['material']
    nb_lambda,_=penetration_depth(material['lambda_nb_nm'],0.,.2)
    # Nb is a reused selected numerical reference, not a precise paper value.
    nb_limit=274.929461
    rows=[]
    for rate in (1,2):
        lam,stiffness=penetration_depth(89.,rate*material['gamma'],1.85/18)
        for d in (150.,186.71099075780822,250.,300.,350.):
            c1,c2=screening(d,lam,nb_lambda)
            row=dict(thickness_nm=d,gamma_factor=rate,lambda_nm=lam,stiffness=stiffness,
                     coating_gain=float(c1),attenuation=float(c2),
                     substrate_cap_mt=float(c2*nb_limit),
                     interface_at_539596_mt=float(539.596211/c2))
            if rate==2:
                row['coating_cap_mt']=[float(c1*b) for b in (475.,480.)]
                row['predicted_limit_mt']=[min(row['substrate_cap_mt'],b) for b in row['coating_cap_mt']]
            rows.append(row)
    lam,_=penetration_depth(89.,2*material['gamma'],1.85/18)
    ds=np.linspace(1.,600.,5991);c1,c2=screening(ds,lam,nb_lambda)
    opts=[]
    for cap in (475.,480.):
        fields=np.minimum(c1*cap,c2*nb_limit);i=int(np.argmax(fields))
        opts.append(dict(coating_cap_mt=cap,thickness_nm=float(ds[i]),field_mt=float(fields[i])))
    inputs=[source,'critical_bulk475_joint.json','critical_bulk480_joint.json',
            'REFERENCE_CONTROLS.md','first_loss_stack5448.json','first_loss_stack5451.json']
    out=dict(question='Does the expensive candidate depart substantially from a bulk-calibrated London baseline?',
        scope='Approximate screening model; not a matched nonlocal/local ablation or a validated Bsh map.',
        reference='https://arxiv.org/html/2006.12003v1#S4.SS2',
        bulk_calibration=dict(coating_selected_mode_mt=[475.,480.],substrate_reference_mt=nb_limit,
            caveat='Selected numerical candidates, not global/continuum bounds; interval propagation is not an error bar.'),
        substrate_lambda_nm=nb_lambda,rows=rows,optimum_candidates=opts,
        nonlocal_stack_selected_crossing_mt=[544.8,545.1],
        prediction='Test 300 and 350 nm at 539.596211 mT: calibrated London predicts coating-limited failure.',
        source_sha256={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in ['london_comparison.py','stability.py',*inputs]},
        protocol_python=Path(__file__).read_text(),wall_seconds=time.monotonic()-began)
    output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(optimum_candidates=opts,rows=[r for r in rows if r['gamma_factor']==2]),indent=2))


if __name__=='__main__':main()
