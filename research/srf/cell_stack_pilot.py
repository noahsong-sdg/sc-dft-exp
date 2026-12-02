"""Coupled old-candidate pilot, with complete eigenmodes and phase checks.

One scientific worker; run with OPENBLAS_NUM_THREADS=VECLIB_MAXIMUM_THREADS=1.
This protocol tests the replacement's scientific feasibility, not global Bsh.
"""
import hashlib
import json
from pathlib import Path
import resource
import time
import numpy as np
from born_cell import evaluate
from cell_stack import Stack,finite_wave_matrix,spectrum
from stability import KAPPA,bulk_gap,matsubara_rule


def main():
    root=Path(__file__).parent;started=time.monotonic()
    saved=json.loads((root/'born_coating_depth64_corrected.json').read_text())
    material=saved['settings']['parent_settings']['material'];old=saved['background']['profile']
    xi=material['xi0_model_nm']/material['xi_nb_nm'];length=saved['candidate']['thickness_xi_nb']
    cn=np.sqrt(6)/(np.pi*KAPPA*KAPPA)
    cc=cn*(material['bc_tesla']/material['bc_nb_tesla'])/(material['lambda_clean_nm']/material['lambda_nb_nm'])
    rule=matsubara_rule(8);ratios=(1.85/18,.2);bulks=[bulk_gap(t) for t in ratios]
    def edges(n,length,grading,both=False):
        u=np.linspace(0,1,n+1)
        if both:
            left=np.expm1(grading*2*np.minimum(u,1-u))/(2*np.expm1(grading))
            return length*np.where(u<=.5,left,1-left)
        return length*np.expm1(grading*u)/np.expm1(grading)
    result=dict(question='Does a coupled, conserving cell formulation support the old candidate and a genuine first-loss mode?',
        scope='Finite-domain exploratory eigenvalue comparison; not global Bsh or certified enhancement.',
        estimated_wall_seconds=600,settings=dict(temperature_kelvin=1.85,material=material,
            thickness_nm=saved['candidate']['thickness_nm'],nb_length=8.,
            matsubara_nodes=rule[0].tolist(),matsubara_weights=rule[1].tolist(),workers=1,blas_threads=1),
        source_sha256={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
            ['born_cell.py','cell_stack.py','cell_stack_pilot.py','born_coating_depth64_corrected.json']},cases=[])
    def save():
        result['wall_seconds']=time.monotonic()-started
        result['peak_rss_platform_units']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        (root/'cell_stack_pilot.json').write_text(json.dumps(result,indent=2)+'\n')
    def eigen_record(matrix,weights,phase=None):
        s=spectrum(matrix,weights);ev=s['eigenvalues'];v=s['vectors'][:,0]
        record=dict(lowest_real=float(ev[0].real),lowest_imag=float(ev[0].imag),
            negative_count=int(sum(ev.real<0)),max_imag=float(max(abs(ev.imag))),asymmetry=s['asymmetry'],
            lowest_values=[[float(e.real),float(e.imag)] for e in ev[:6]],mode=v.real.tolist(),
            eigen_residual=float(max(abs(weights*np.einsum('ij,j->i',matrix,v)-ev[0]*v))))
        if phase is not None:record['phase_on_mode']=np.einsum('ij,j->i',phase,v).real.tolist()
        return record
    surface_q=old['film']['q'][0]/xi
    selected=None
    for nc,ns,polar,azimuths in [(12,24,8,16),(20,40,12,24)]:
        xc=edges(nc,length,4,True);xs=edges(ns,8.,2)
        widths=(np.diff(xc)/xi,np.diff(xs));centers=((xc[:-1]+xc[1:])/2,(xs[:-1]+xs[1:])/2)
        case=dict(coating_cells=nc,nb_cells=ns,polar=polar,azimuths=azimuths,surface_q=surface_q,
            common_edges_coating=xc.tolist(),nb_edges=xs.tolist(),evaluations=[],modes=[])
        result['cases'].append(case)
        def transport(layer):
            def call(gap,q,wave):
                tick=time.monotonic();r=evaluate(gap,q,widths[layer],ratios[layer],
                    material['gamma'] if layer==0 else 0.,rule,bulks[layer],wave,polar,azimuths)
                case['evaluations'].append(dict(layer=layer,wave=wave,wall_seconds=time.monotonic()-tick))
                print(nc,ns,case['evaluations'][-1],flush=True);save();return r
            return call
        callbacks=(transport(0),transport(1));model=Stack(*callbacks,*widths,xi,cc,cn)
        seed=np.r_[np.interp(centers[0],edges(64,length,4,True),old['film']['gap']),
            np.interp(centers[1],edges(64,8.,2),old['substrate']['gap']),
            np.interp(centers[0],edges(64,length,4,True),np.asarray(old['film']['q'])/xi),
            np.interp(centers[1],edges(64,8.,2),old['substrate']['q'])]
        try:
            profile=model.solve(surface_q,seed)
            tangent,slope=model.branch_tangent(profile)
            case.update(history=profile['history'],gap=profile['gap'].tolist(),potential=profile['potential'].tolist(),
                magnetic=profile['magnetic'].tolist(),field_tesla=abs(profile['magnetic'][0])*np.pi*KAPPA/np.sqrt(6)*.2,
                field_slope_tesla=-slope*np.pi*KAPPA/np.sqrt(6)*.2,
                zero_wave=eigen_record(model.zero_wave(profile),model.work_weights()))
            save();print('BACKGROUND',nc,ns,case['field_tesla'],'K0',case['zero_wave']['lowest_real'],flush=True)
            probes=[(0,.25),(0,saved['candidate']['wave_xi_coat']),(0,1.),(1,.015625),(1,.125),(1,.5)] if selected is None else [selected]
            for layer,wave in probes:
                start,stop=(0,nc) if layer==0 else (nc,nc+ns);scale=xi if layer==0 else 1.
                r=callbacks[layer](profile['gap'][start:stop],profile['potential'][start:stop]*scale,wave)
                coefficient=cc*xi**3 if layer==0 else cn;n=stop-start;h=widths[layer]
                matrix=finite_wave_matrix(r,h,wave,coefficient);factor=np.pi/(2*np.sqrt(6)*coefficient)
                weights=np.r_[h,np.full(n-1,factor),h*factor]
                record=eigen_record(matrix,weights,r['phase'])
                ward=np.diff(r['jx'],axis=0)/h[:,None]-wave*r['jy']-2*np.sqrt(6)/np.pi*profile['gap'][start:stop,None]*r['phase']
                record.update(layer=layer,wave=wave,ward_defect=float(np.max(abs(ward))))
                case['modes'].append(record);save();print('MODE',nc,ns,layer,wave,record['lowest_real'],record['asymmetry'],flush=True)
            selected=min(case['modes'],key=lambda item:item['lowest_real'])
            selected=(selected['layer'],selected['wave'])
        except (RuntimeError,np.linalg.LinAlgError) as exc:
            case['failure']=str(exc);save();raise
    save()




def comparison(stack_q=10.65,critical=False,reference=False,coating_q=None):
    """Compare actual coupled and both bulk modes; fixed coarse resolution.

    Upper/lower momentum probes are not field bounds past a turning point.
    No determinant parity, local depairing shortcut or global minimum claim.
    """
    from cell_stack import Background
    root=Path(__file__).parent;started=time.monotonic()
    saved=json.loads((root/'born_coating_depth64_corrected.json').read_text())
    previous=json.loads((root/'cell_stack_pilot.json').read_text())['cases'][0]
    baseline=json.loads((root/'cell_stack_comparison.json').read_text()) if critical or reference or coating_q is not None else None
    m=saved['settings']['parent_settings']['material'];xi=m['xi0_model_nm']/m['xi_nb_nm']
    cn=np.sqrt(6)/(np.pi*KAPPA*KAPPA);lr=m['lambda_clean_nm']/m['lambda_nb_nm']
    cc=cn*(m['bc_tesla']/m['bc_nb_tesla'])/lr;rule=matsubara_rule(8)
    ratio=[1.85/18,.2];bulk=[bulk_gap(t) for t in ratio]
    output=dict(question='Locate a genuine sampled instability and compare with both bulk controls.',
        scope='Exploratory finite-domain, coarse angular/depth study; no certified Bsh or global wave minimum.',
        estimated_wall_seconds=900,settings=dict(material=m,matsubara_nodes=rule[0].tolist(),
            matsubara_weights=rule[1].tolist(),angles=8,azimuths=16,workers=1,blas_threads=1),
        source_sha256={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
            ['born_cell.py','cell_stack.py','cell_stack_pilot.py','cell_stack_pilot.json']
            + (['cell_stack_comparison.json'] if baseline is not None else [])
            + (['cell_stack_critical.json'] if coating_q is not None else [])},cases=[])
    def save():
        output['wall_seconds']=time.monotonic()-started
        output['peak_rss_platform_units']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        (root/('cell_coating_upper.json' if coating_q is not None else 'cell_nb_reference.json' if reference else 'cell_stack_critical.json' if critical else 'cell_stack_comparison.json')).write_text(json.dumps(output,indent=2)+'\n')
    if critical:
        upper=next(c for c in baseline['cases'] if c['system']=='stack')
        lo=next(m['lowest_real'] for m in previous['modes'] if m['layer']==1 and m['wave']==.015625)
        hi=next(m['lowest_real'] for m in upper['modes'] if m['layer']==1 and m['wave']==.015625)
        stack_q=previous['surface_q']-lo*(upper['surface_q']-previous['surface_q'])/(hi-lo)
    configurations=[('coating',[1.35]),('stack',[stack_q])] if critical else [('nb',[1.4,1.65]),('coating',[.9,1.2]),('stack',[stack_q])]
    if reference:
        bracket=[c for c in baseline['cases'] if c['system']=='nb']
        qlo,qhi=[c['surface_q'] for c in bracket];slo,shi=[c['field_slope_tesla'] for c in bracket]
        configurations=[('nb',[qlo-slo*(qhi-qlo)/(shi-slo)])]
    if coating_q is not None:configurations=[('coating',[coating_q])]
    for system,qs_values in configurations:
        n=24
        if system=='stack':
            h=[np.diff(previous['common_edges_coating'])/xi,np.diff(previous['nb_edges'])]
            material_indices=[0,1];coefficients=[cc,cn];scales=[xi,1.]
            seed=np.r_[previous['gap'],previous['potential']];wave_probes=[(0,.5192312512586672),(1,.015625),(1,.125),(1,.5)]
            field_scale=np.pi*KAPPA/np.sqrt(6)*.2
        else:
            index=1 if system=='nb' else 0
            length=8. if index==1 else 8*m['lambda_target_nm']/m['xi0_model_nm']
            grading=2. if index==1 else 4.
            x=length*np.expm1(grading*np.linspace(0,1,n+1))/np.expm1(grading)
            h=[np.diff(x)];material_indices=[index];scales=[1.]
            coefficient=cn if index==1 else cc*xi**3;coefficients=[coefficient]
            centers=(x[:-1]+x[1:])/2
            screening=KAPPA if index==1 else m['lambda_target_nm']/m['xi0_model_nm']
            seed=np.r_[bulk[index]*(1-.1*np.exp(-2*centers/screening)),qs_values[0]*np.exp(-centers/screening)]
            wave_probes=[(0,k) for k in ([.015625,.125,.5] if index==1 else [.25,.5,1.])]
            kappa=KAPPA if index==1 else KAPPA*lr/xi
            field_scale=np.pi*kappa/np.sqrt(6)*(m['bc_nb_tesla'] if index==1 else m['bc_tesla'])
        last_q=previous['surface_q'] if system=='stack' else qs_values[0]
        if critical or reference or coating_q is not None:
            pool=baseline['cases'][:]
            if coating_q is not None:pool+=json.loads((root/'cell_stack_critical.json').read_text())['cases']
            cached=min((c for c in pool if c['system']==system),key=lambda c:abs(c['surface_q']-qs_values[0]))
            seed=np.r_[cached['gap'],cached['potential']];last_q=cached['surface_q']
            wave_probes=([(0,.25),(0,.5),(0,1.)] if coating_q is not None else [(0,.015625)] if reference else [(0,.5)] if system=='coating' else [(0,.5192312512586672),(1,.015625),(1,.00390625)])
        for qs in qs_values:
            case=dict(system=system,surface_q=qs,widths=[v.tolist() for v in h],evaluations=[],modes=[])
            output['cases'].append(case)
            def callback(layer):
                index=material_indices[layer]
                def call(gap,q,wave):
                    tick=time.monotonic();r=evaluate(gap,q,h[layer],ratio[index],m['gamma'] if index==0 else 0.,
                        rule,bulk[index],wave,8,16)
                    case['evaluations'].append(dict(layer=layer,wave=wave,wall_seconds=time.monotonic()-tick))
                    save();print(system,qs,case['evaluations'][-1],flush=True);return r
                return call
            callbacks=[callback(i) for i in range(len(h))]
            model=Background([(call,width,scale,c) for call,width,scale,c in zip(callbacks,h,scales,coefficients)])
            seed[model.n:]*=qs/last_q
            try:
                profile=model.solve(qs,seed);seed=profile['state'].copy();last_q=qs
                _,slope=model.branch_tangent(profile)
                s=spectrum(model.zero_wave(profile),model.work_weights())
                case.update(history=profile['history'],gap=profile['gap'].tolist(),potential=profile['potential'].tolist(),
                    field_tesla=abs(profile['magnetic'][0])*field_scale,field_slope_tesla=-slope*field_scale,
                    zero_wave=dict(lowest_real=float(s['eigenvalues'][0].real),max_imag=float(max(abs(s['eigenvalues'].imag))),
                        asymmetry=s['asymmetry'],negative_count=int(sum(s['eigenvalues'].real<0))))
                save();print('BACKGROUND',system,qs,case['field_tesla'],case['zero_wave'],flush=True)
                for layer,wave in wave_probes:
                    start,stop,scale,_=model.layers[layer];size=stop-start
                    r=callbacks[layer](profile['gap'][start:stop],scale*profile['potential'][start:stop],wave)
                    coefficient=coefficients[layer]*scales[layer]**3
                    matrix=finite_wave_matrix(r,h[layer],wave,coefficient)
                    factor=np.pi/(2*np.sqrt(6)*coefficient)
                    weights=np.r_[h[layer],np.full(size-1,factor),h[layer]*factor]
                    eig=spectrum(matrix,weights);ev=eig['eigenvalues'];v=eig['vectors'][:,0]
                    ward=np.diff(r['jx'],axis=0)/h[layer][:,None]-wave*r['jy']-2*np.sqrt(6)/np.pi*profile['gap'][start:stop,None]*r['phase']
                    record=dict(layer=layer,wave=wave,lowest_real=float(ev[0].real),max_imag=float(max(abs(ev.imag))),
                        negative_count=int(sum(ev.real<0)),asymmetry=eig['asymmetry'],ward_defect=float(np.max(abs(ward))),
                        phase_on_mode=np.einsum('ij,j->i',r['phase'],v).real.tolist(),mode=v.real.tolist(),
                        eigen_residual=float(max(abs(weights*np.einsum('ij,j->i',matrix,v)-ev[0]*v))))
                    case['modes'].append(record);save();print('MODE',system,qs,layer,wave,record['lowest_real'],flush=True)
                if reference and abs(case['field_slope_tesla'])>1e-6 and len(qs_values)<3:
                    slope=case['field_slope_tesla']
                    if slope>0:qlo,slo=qs,slope
                    else:qhi,shi=qs,slope
                    qs_values.append(qlo-slo*(qhi-qlo)/(shi-slo))
            except (RuntimeError,np.linalg.LinAlgError) as exc:
                case['failure']=str(exc);save();print('FAILED',system,qs,str(exc),flush=True);break
    save()


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--comparison',action='store_true',help='Run coupled and both bulk momentum probes.')
    parser.add_argument('--coating-q',type=float,help='Probe bulk coating at one stated surface momentum.')
    parser.add_argument('--nb-reference',action='store_true',help='Locate the clean-Nb zero-wave field maximum against the published reference.')
    parser.add_argument('--critical',action='store_true',help='Narrow the sampled coupled crossing and test bulk coating at q=1.35.')
    parser.add_argument('--stack-q',type=float,default=10.65,help='Coupled upper-load probe in Nb momentum units.')
    args=parser.parse_args()
    comparison(args.stack_q,args.critical,args.nb_reference,args.coating_q) if args.comparison or args.critical or args.nb_reference or args.coating_q is not None else main()
