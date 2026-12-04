"""Matched screening experiment: local nonlinear coating, unchanged nonlocal Nb.

The local law is the existing conserving Born kernel on isolated homogeneous
cells. Its exact gap/current tangent enters the existing coupled Maxwell
solver. No finite-wave coating stability law is supplied or inferred.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from born_cell import evaluate
from exploratory_map import FieldBackground,qualified_seed
from london_comparison import penetration_depth,screening
from stability import KAPPA,bulk_gap,matsubara_rule


def local_coating(gap,q,ratio,gamma,rule,bulk,wave=0.,polar=16,azimuths=32):
    if wave!=0:
        raise ValueError('Homogeneous local coating supplies background response only')
    gap=np.asarray(gap,dtype=float);q=np.asarray(q,dtype=float)
    if gap.ndim!=1 or not len(gap) or q.shape!=gap.shape:
        raise ValueError('Matched nonempty gap and momentum arrays required')
    n=len(gap)
    out=dict(gap=np.empty(n),current=np.empty(n),gap_tangent=np.zeros((n,3*n-1)),
             jy=np.zeros((n,3*n-1)),born_residual=0.)
    for i,(delta,momentum) in enumerate(zip(gap,q)):
        r=evaluate([delta],[momentum],[1.],ratio,gamma,rule,bulk,
                   polar=polar,azimuths=azimuths)
        columns=[i,2*n-1+i]
        out['gap'][i]=r['gap'][0];out['current'][i]=r['current'][0]
        out['gap_tangent'][i,columns]=r['gap_tangent'][0]
        out['jy'][i,columns]=r['jy'][0]
        out['born_residual']=max(out['born_residual'],r['born_residual'])
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case',choices=['250','300','560'],required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    if args.output.exists():raise FileExistsError(args.output)
    root=Path(__file__).parent
    source={'250':'exploratory_fine.json','300':'contrast_d300.json',
            '560':'contrast_d300_560.json'}[args.case]
    parent=json.loads((root/source).read_text());seed=qualified_seed(parent)
    material_file='born_coating_depth64_corrected.json'
    material=json.loads((root/material_file).read_text())['settings']['parent_settings']['material']
    gamma=2*material['gamma'];xi=material['xi0_model_nm']/material['xi_nb_nm']
    if (abs(seed['gamma']-gamma)>1e-12 or parent['settings']['polar']!=16
            or parent['settings']['azimuths']!=32):
        raise ValueError('Reference must share the scattering and angular settings')
    cn=np.sqrt(6)/(np.pi*KAPPA**2)
    cc=cn*(material['bc_tesla']/material['bc_nb_tesla'])/(material['lambda_clean_nm']/material['lambda_nb_nm'])
    scale=np.pi*KAPPA/np.sqrt(6)*material['bc_nb_tesla']
    h=[np.array(v) for v in seed['widths']];nc=len(h[0]);field=seed['field_tesla']
    rule=matsubara_rule(8);ratios=[1.85/18,.2];bulks=[bulk_gap(r) for r in ratios]
    files=['nonlinear_screening.py','born_cell.py','cell_stack.py','cell_film.py',
           'stability.py','exploratory_map.py','london_comparison.py',source,material_file]
    out=dict(scope='Fresh self-consistent nonlinear-local coating coupled to unchanged nonlocal Nb; background comparison only, not Bsh or causal isolation of substrate nonlocality.',
        settings=dict(case=args.case,field_tesla=field,gamma=gamma,temperature_kelvin=1.85,
            cells=[len(v) for v in h],polar=16,azimuths=32,workers=1,blas_threads=1,
            frequency_indices=rule[0].tolist(),frequency_weights=rule[1].tolist()),
        source_sha256={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in files},
        protocol_python=Path(__file__).read_text(),status='running',evaluations=[])
    started=time.monotonic()
    def save():
        out['wall_seconds']=time.monotonic()-started
        args.output.write_text(json.dumps(out,indent=2)+'\n')
    def coating(gap,q,k):
        tick=time.monotonic();r=local_coating(gap,q,ratios[0],gamma,rule,bulks[0],k)
        out['evaluations'].append(dict(layer='local coating',seconds=time.monotonic()-tick,
                                       born_residual=float(r['born_residual'])))
        save();print('COATING',out['evaluations'][-1],flush=True);return r
    def substrate(gap,q,k):
        tick=time.monotonic();r=evaluate(gap,q,h[1],ratios[1],0.,rule,bulks[1],k,16,32)
        out['evaluations'].append(dict(layer='nonlocal Nb',seconds=time.monotonic()-tick))
        save();print('NB',out['evaluations'][-1],flush=True);return r
    model=FieldBackground([(coating,h[0],xi,cc),(substrate,h[1],1.,cn)])
    save()
    try:
        p=model.solve(-field/scale,np.r_[seed['gap'],seed['potential']])
        actual=abs(p['magnetic'][0])*scale;interface=abs(p['magnetic'][nc])*scale
        if abs(actual-field)>1e-10:raise RuntimeError('Requested field not imposed')
        # The seed and solved profiles share the identical mesh and material units.
        reference=np.array(seed['gap']);reference_q=np.array(seed['potential'])
        lam,_=penetration_depth(material['lambda_clean_nm'],gamma,ratios[0])
        nb_lam,_=penetration_depth(material['lambda_nb_nm'],0.,ratios[1])
        thickness=sum(h[0])*material['xi0_model_nm'];_,attenuation=screening(thickness,lam,nb_lam)
        london=field/attenuation
        out.update(status='complete',background_qualified=True,history=p['history'],
            widths=[v.tolist() for v in h],gap=p['gap'].tolist(),potential=p['potential'].tolist(),
            surface_q=float(p['surface_q']),field_tesla=float(actual),interface_field_tesla=float(interface),
            comparison=dict(thickness_nm=float(thickness),full_interface_field_tesla=seed['interface_field_tesla'],
                london_interface_field_tesla=float(london),
                nonlinear_interface_error_mt=float(1000*(interface-seed['interface_field_tesla'])),
                london_interface_error_mt=float(1000*(london-seed['interface_field_tesla'])),
                max_gap_change=float(max(abs(p['gap']-reference))),
                max_coating_gap_change=float(max(abs(p['gap'][:nc]-reference[:nc]))),
                max_nb_gap_change=float(max(abs(p['gap'][nc:]-reference[nc:]))),
                surface_q_relative_change=float(p['surface_q']/seed['surface_q']-1),
                max_potential_change=float(max(abs(p['potential']-reference_q)))))
    except Exception as error:
        out.update(status='unresolved',failure=repr(error));save();raise
    save();print('RESULT',out['comparison'],flush=True)


if __name__=='__main__':main()
