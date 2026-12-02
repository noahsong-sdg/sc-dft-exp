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


def main(refined=False):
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
    upper=json.loads((root/'cell_stack_comparison.json').read_text())['cases'][-1] if refined else None
    if refined:
        result['source_sha256']['cell_stack_comparison.json']=hashlib.sha256((root/'cell_stack_comparison.json').read_bytes()).hexdigest()
    def save():
        result['wall_seconds']=time.monotonic()-started
        result['peak_rss_platform_units']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        (root/('cell_stack_refined.json' if refined else 'cell_stack_pilot.json')).write_text(json.dumps(result,indent=2)+'\n')
    def eigen_record(matrix,weights,phase=None):
        s=spectrum(matrix,weights);ev=s['eigenvalues'];v=s['vectors'][:,0]
        record=dict(lowest_real=float(ev[0].real),lowest_imag=float(ev[0].imag),
            negative_count=int(sum(ev.real<0)),max_imag=float(max(abs(ev.imag))),asymmetry=s['asymmetry'],
            lowest_values=[[float(e.real),float(e.imag)] for e in ev[:6]],mode=v.real.tolist(),
            eigen_residual=float(max(abs(weights*np.einsum('ij,j->i',matrix,v)-ev[0]*v))))
        if phase is not None:record['phase_on_mode']=np.einsum('ij,j->i',phase,v).real.tolist()
        return record
    surface_q=upper['surface_q'] if refined else old['film']['q'][0]/xi
    selected=(1,.015625) if refined else None
    grids=[(20,40,12,24)] if refined else [(12,24,8,16),(20,40,12,24)]
    for nc,ns,polar,azimuths in grids:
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
        if refined:
            source_edges=[np.r_[0,np.cumsum(v)] for v in upper['widths']]
            source_centers=[(v[:-1]+v[1:])/2 for v in source_edges]
            count=len(upper['widths'][0]);cuts=[slice(0,count),slice(count,None)]
            parts=[]
            for key in ['gap','potential']:
                for i in range(2):
                    local_centers=centers[i]/(xi if i==0 else 1.)
                    parts.append(np.interp(local_centers,source_centers[i],np.asarray(upper[key])[cuts[i]]))
            seed=np.concatenate(parts)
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


def nb_reference_units(field_tesla,bc0_tesla=.2,ratio=.2):
    """Keep the figure's Bc(T) denominator distinct from the headline's Bc(0).

    This is a unit conversion, never a reference-accuracy or stability verdict.
    Two independently formulated equilibrium thermodynamic calculations agree.
    """
    from bcs_reference import free_energy_field_ratio,matsubara_field_ratio
    bulk=bulk_gap(ratio)
    thermal=free_energy_field_ratio(ratio,bulk)
    frequency=matsubara_field_ratio(ratio,bulk)
    return dict(temperature_ratio=ratio,bc0_tesla=bc0_tesla,
        bc_temperature_over_bc0=thermal,independent_matsubara_ratio=frequency,
        field_over_bc0=field_tesla/bc0_tesla,
        field_over_bc_temperature=field_tesla/(bc0_tesla*thermal),
        figure_reference='https://arxiv.org/html/2606.10420v3/fig2a.png',
        reference_scope='Figure scale only (~1.44 Bc(T)); no digitized value or error bound.')


def nb_controls():
    """Separate angle, spacing, remote boundary and frequency effects at fixed Qs.

    No parameter fitting to the external field; every seed is reconverged.
    A fixed-load field and its slope do not establish a maximum or global Bsh.
    """
    from cell_stack import Background
    root=Path(__file__).parent;started=time.monotonic()
    baseline=json.loads((root/'cell_nb_reference.json').read_text())['cases'][-1]
    qs=baseline['surface_q'];bulk=bulk_gap(.2);c=np.sqrt(6)/(np.pi*KAPPA**2)
    edges=8*np.expm1(2*np.linspace(0,1,25))/np.expm1(2)
    centers=(edges[:-1]+edges[1:])/2
    cases=[('angles',edges,16,32,8),
           ('spacing',8*np.expm1(2*np.linspace(0,1,49))/np.expm1(2),8,16,8),
           ('remote',np.r_[edges,8+edges[1:]],8,16,8),
           ('frequency',edges,8,16,32)]
    output=dict(question='Which numerical control explains the clean-Nb reference discrepancy?',
        scope='Independent fixed-Qs controls, not global Bsh or certified error bounds.',
        source_sha256={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
            ['born_cell.py','cell_stack.py','cell_stack_pilot.py','cell_nb_reference.json']},
        baseline_normalization=nb_reference_units(baseline['field_tesla']),
        settings=dict(ratio=.2,kappa=KAPPA,bc0_tesla=.2,workers=1,blas_threads=1,
            estimated_wall_seconds=600,surface_q=qs),cases=[])
    def save():
        output['wall_seconds']=time.monotonic()-started
        output['peak_rss_platform_units']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        (root/'cell_nb_controls.json').write_text(json.dumps(output,indent=2)+'\n')
    for name,x,polar,azimuths,first in cases:
        h=np.diff(x);xc=(x[:-1]+x[1:])/2;rule=matsubara_rule(first)
        case=dict(control=name,edges=x.tolist(),polar=polar,azimuths=azimuths,
            matsubara_nodes=rule[0].tolist(),matsubara_weights=rule[1].tolist(),evaluations=[])
        output['cases'].append(case)
        def call(gap,q,wave):
            tick=time.monotonic();r=evaluate(gap,q,h,.2,0.,rule,bulk,wave,polar,azimuths)
            case['evaluations'].append(time.monotonic()-tick);save();return r
        model=Background([(call,h,1.,c)])
        seed=np.r_[np.interp(xc,centers,baseline['gap'],right=bulk),
            np.interp(xc,centers,baseline['potential'],right=0.)]
        tick=time.monotonic()
        try:
            profile=model.solve(qs,seed);_,slope=model.branch_tangent(profile)
            eig=spectrum(model.zero_wave(profile),model.work_weights())
            scale=np.pi*KAPPA/np.sqrt(6)*.2
            case.update(field_tesla=abs(profile['magnetic'][0])*scale,
                normalization=nb_reference_units(abs(profile['magnetic'][0])*scale),
                field_slope_tesla=-slope*scale,history=profile['history'],
                gap=profile['gap'].tolist(),potential=profile['potential'].tolist(),
                lowest_real=float(eig['eigenvalues'][0].real),asymmetry=eig['asymmetry'],
                max_imag=float(max(abs(eig['eigenvalues'].imag))))
        except (RuntimeError,np.linalg.LinAlgError) as exc:case['failure']=str(exc)
        case['wall_seconds']=time.monotonic()-tick;save()
        print(name,{k:v for k,v in case.items() if k in
            ['field_tesla','field_slope_tesla','lowest_real','wall_seconds','failure']},flush=True)


def wave_crossings(cases):
    """First observed + to - crossing per wave on one fixed discretization.

    Interpolate only within a wave: eigenvalue magnitudes across different
    wave coordinates do not rank their critical fields. No global bound.
    """
    def resolution(case):return case['widths'],case['polar'],case['azimuths']
    if cases and any(resolution(case)!=resolution(cases[0]) for case in cases[1:]):
        raise ValueError('Wave crossings require matched discretization.')
    waves=sorted({m['wave'] for case in cases for m in case['modes']})
    found=[]
    for wave in waves:
        samples=sorted((case['surface_q'],case['field_tesla'],m['lowest_real'])
            for case in cases for m in case['modes'] if m['wave']==wave)
        for low,high in zip(samples,samples[1:]):
            if low[2]>0>=high[2]:
                q=low[0]-low[2]*(high[0]-low[0])/(high[2]-low[2])
                found.append(dict(wave=wave,lower_q=low[0],upper_q=high[0],
                    lower_field_tesla=low[1],upper_field_tesla=high[1],next_probe_q=q))
                break
    return sorted(found,key=lambda item:item['next_probe_q'])


def coating_search(controls=False,resume=False,bulk_only=False,minimum=False):
    """Search coating waves in the actual stack and bulk before threshold tuning.

    A finite sampled wave band is never certified as a global minimum.
    Every cached background is freshly reconverged before response evaluation.
    """
    from cell_stack import Background
    root=Path(__file__).parent;started=time.monotonic()
    names=['born_coating_depth64_corrected.json','cell_stack_pilot.json',
           'cell_stack_comparison.json','cell_stack_critical.json']
    inputs={name:json.loads((root/name).read_text()) for name in names}
    m=inputs[names[0]]['settings']['parent_settings']['material']
    xi=m['xi0_model_nm']/m['xi_nb_nm'];cn=np.sqrt(6)/(np.pi*KAPPA**2)
    cc=cn*(m['bc_tesla']/m['bc_nb_tesla'])/(m['lambda_clean_nm']/m['lambda_nb_nm'])
    local_c=cc*xi**3;ratios=[1.85/18,.2];bulks=[bulk_gap(t) for t in ratios]
    rule=matsubara_rule(8);wave_band=[.03125,.0625,.125,.25,.5,1.,2.]
    output=dict(question='Does an earlier coating wave invalidate the substrate-limited candidate, and where is the bulk coating minimum?',
        scope='Finite sampled wave range and exploratory crossings; not global Bsh or enhancement.',
        settings=dict(material=m,wave_band=wave_band,matsubara_nodes=rule[0].tolist(),
            matsubara_weights=rule[1].tolist(),workers=1,blas_threads=1,estimated_wall_seconds=1500),
        source_sha256={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
            names+['born_cell.py','cell_stack.py','cell_stack_pilot.py']},cases=[])
    prior=None
    if bulk_only:
        for name in ['cell_coating_band.json','cell_coating_upper.json']:
            inputs[name]=json.loads((root/name).read_text())
            output['source_sha256'][name]=hashlib.sha256((root/name).read_bytes()).hexdigest()
    if resume:
        path=root/'cell_coating_search_initial.json'
        previous=json.loads(path.read_text())
        for name in names+['cell_stack.py']:
            if previous['source_sha256'][name]!=output['source_sha256'][name]:
                raise ValueError('Interrupted coating modes have different scientific inputs.')
        prior=previous['cases'][0]
        output['source_sha256'][path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
    if minimum:
        path=root/'cell_coating_search.json'
        inputs[path.name]=json.loads(path.read_text())
        output['source_sha256'][path.name]=hashlib.sha256(path.read_bytes()).hexdigest()
    if controls:
        output['source_sha256']['cell_coating_search.json']=hashlib.sha256((root/'cell_coating_search.json').read_bytes()).hexdigest()
    def save():
        output['wall_seconds']=time.monotonic()-started
        output['peak_rss_platform_units']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        (root/('cell_coating_minimum.json' if minimum else 'cell_coating_controls.json' if controls else 'cell_coating_search.json')).write_text(json.dumps(output,indent=2)+'\n')
    def run(system,cached,qs,waves,cells=None,polar=8,azimuths=16):
        if system=='stack':
            h=[np.diff(cached['common_edges_coating'])/xi,np.diff(cached['nb_edges'])]
            indices=[0,1];scales=[xi,1.];coefficients=[cc,cn]
            seed=np.r_[cached['gap'],cached['potential']]
            field_scale=np.pi*KAPPA/np.sqrt(6)*m['bc_nb_tesla']
        else:
            old_h=np.asarray(cached['widths'][0]);old_edges=np.r_[0,np.cumsum(old_h)]
            edges=old_edges if cells is None else old_edges[-1]*np.expm1(4*np.linspace(0,1,cells+1))/np.expm1(4)
            h=[np.diff(edges)];centers=(edges[:-1]+edges[1:])/2
            old_centers=(old_edges[:-1]+old_edges[1:])/2
            seed=np.r_[np.interp(centers,old_centers,cached['gap']),
                np.interp(centers,old_centers,cached['potential'])*qs/cached['surface_q']]
            indices=[0];scales=[1.];coefficients=[local_c]
            field_scale=np.pi*(KAPPA*(m['lambda_clean_nm']/m['lambda_nb_nm'])/xi)/np.sqrt(6)*m['bc_tesla']
        case=dict(system=system,surface_q=qs,polar=polar,azimuths=azimuths,
            widths=[v.tolist() for v in h],evaluations=[],modes=[])
        output['cases'].append(case);save()
        def callback(layer):
            index=indices[layer]
            def call(gap,q,wave):
                tick=time.monotonic();r=evaluate(gap,q,h[layer],ratios[index],m['gamma'] if index==0 else 0.,
                    rule,bulks[index],wave,polar,azimuths)
                case['evaluations'].append(dict(layer=layer,wave=wave,wall_seconds=time.monotonic()-tick))
                save();print(system,qs,case['evaluations'][-1],flush=True);return r
            return call
        callbacks=[callback(i) for i in range(len(h))]
        model=Background([(f,w,s,c) for f,w,s,c in zip(callbacks,h,scales,coefficients)])
        try:
            profile=model.solve(qs,seed)
            case.update(history=profile['history'],gap=profile['gap'].tolist(),potential=profile['potential'].tolist(),
                field_tesla=abs(profile['magnetic'][0])*field_scale)
            save();print('BACKGROUND',system,qs,case['field_tesla'],flush=True)
            n=len(h[0]);factor=np.pi/(2*np.sqrt(6)*local_c)
            weights=np.r_[h[0],np.full(n-1,factor),h[0]*factor]
            completed={}
            reusable=prior if system=='stack' else cached
            requested_reuse=(system=='stack' and prior is not None)
            can_reuse=(reusable is not None and reusable.get('surface_q')==qs
                and reusable.get('polar')==polar and reusable.get('azimuths')==azimuths
                and reusable.get('widths')==case['widths'])
            if can_reuse:
                can_reuse=np.allclose(reusable['gap'],case['gap'],atol=2e-10,rtol=0)
                can_reuse=can_reuse and np.allclose(reusable['potential'],case['potential'],atol=2e-10,rtol=0)
            if requested_reuse and not can_reuse:
                raise ValueError('Interrupted coating modes belong to a different background.')
            if can_reuse:
                completed={mode['wave']:mode for mode in reusable['modes']}
                case['inherited_mode_waves']=[w for w in waves if w in completed]
            for wave in waves:
                if wave in completed:
                    case['modes'].append(completed[wave]);save();continue
                r=callbacks[0](profile['gap'][:n],scales[0]*profile['potential'][:n],wave)
                matrix=finite_wave_matrix(r,h[0],wave,local_c)
                eig=spectrum(matrix,weights);ev=eig['eigenvalues'];v=eig['vectors'][:,0]
                ward=np.diff(r['jx'],axis=0)/h[0][:,None]-wave*r['jy']-2*np.sqrt(6)/np.pi*profile['gap'][:n,None]*r['phase']
                case['modes'].append(dict(wave=wave,lowest_real=float(ev[0].real),
                    negative_count=int(sum(ev.real<0)),max_imag=float(max(abs(ev.imag))),asymmetry=eig['asymmetry'],
                    ward_defect=float(np.max(abs(ward))),mode=v.real.tolist(),
                    eigen_residual=float(max(abs(weights*np.einsum('ij,j->i',matrix,v)-ev[0]*v)))))
                save();print('MODE',system,qs,wave,case['modes'][-1]['lowest_real'],flush=True)
        except (RuntimeError,np.linalg.LinAlgError) as exc:
            case['failure']=str(exc);save();print('FAILED',system,qs,str(exc),flush=True)
        return case
    if bulk_only:
        stable=next(case for case in inputs['cell_coating_band.json']['cases']
            if case['system']=='bulk' and case['surface_q']==1.35)
        upper=dict(inputs['cell_coating_upper.json']['cases'][0],polar=8,azimuths=16)
        center=next(mode['wave'] for mode in upper['modes'] if mode['lowest_real']<0)
        waves=[center/np.sqrt(2),center,center*np.sqrt(2)]
        if minimum:
            parent=inputs['cell_coating_search.json']
            stable=min((c for c in parent['cases'] if c['surface_q']>1.4),key=lambda c:c['surface_q'])
            upper=max(parent['cases'],key=lambda c:c['surface_q'])
            center=parent['sampled_wave_crossings'][0]['wave'];waves=[.625,center,.8]
            output['settings']['wave_band']=waves
            output['scope']='Locally refined critical-wave competition; no global wave or error bound.'
        hi=run('bulk',upper,upper['surface_q'],waves)
        lo=run('bulk',stable,stable['surface_q'],waves)
        if 'failure' in hi or 'failure' in lo:return
        for _ in range(2):
            crossings=wave_crossings(output['cases'])
            if not crossings:break
            q=crossings[0]['next_probe_q']
            nearest=min(output['cases'],key=lambda case:abs(case['surface_q']-q))
            trial=run('bulk',nearest,q,waves)
            if 'failure' in trial:return
        output['sampled_wave_crossings']=wave_crossings(output['cases'])
        if minimum and len(output['sampled_wave_crossings'])==3:
            crossings=sorted(output['sampled_wave_crossings'],key=lambda c:c['wave'])
            polynomial=np.polyfit([c['wave'] for c in crossings],[c['next_probe_q'] for c in crossings],2)
            vertex=-polynomial[1]/(2*polynomial[0])
            if polynomial[0]>0 and waves[0]<vertex<waves[-1]:
                q=float(np.polyval(polynomial,vertex))
                output['parabolic_wave_proposal']=dict(wave=float(vertex),surface_q=q,coefficients=polynomial.tolist(),
                    scope='Interpolation of per-wave root proposals; requires actual response, not an accepted minimum.')
                nearest=min(output['cases'],key=lambda case:abs(case['surface_q']-q))
                trial=run('bulk',nearest,q,[float(vertex)])
                if 'failure' in trial:return
                direction=1 if trial['modes'][0]['lowest_real']>0 else -1
                other=run('bulk',trial,q+direction*.0005,[float(vertex)])
                if 'failure' in other:return
                output['sampled_wave_crossings']=wave_crossings(output['cases'])
        save();return
    if controls:
        parent=json.loads((root/'cell_coating_search.json').read_text())
        crossing=parent['sampled_wave_crossings'][0]
        # A verified negative bulk endpoint below the positive stack state is
        # more decisive for the proposed advantage than tuning a near-zero mode.
        candidate=max(parent['cases'],key=lambda case:case['surface_q'])
        waves=[crossing['wave']]
        output['question']='Does the bulk coating remain unstable below the tested multilayer field after separate depth and angle refinement?'
        output['settings']['control_scope']='One already-negative critical-wave endpoint; not a relocated fine-grid minimum.'
        run('bulk',candidate,candidate['surface_q'],waves,cells=48)
        run('bulk',candidate,candidate['surface_q'],waves,polar=12,azimuths=24)
        return
    stack=inputs['cell_stack_pilot.json']['cases'][-1]
    film=run('stack',stack,stack['surface_q'],wave_band,polar=12,azimuths=24)
    if 'failure' in film:return
    upper=next(c for c in inputs['cell_stack_critical.json']['cases'] if c['system']=='coating')
    hi=run('bulk',upper,upper['surface_q'],wave_band)
    if 'failure' in hi:return
    output['crossing_status']='Broad coating band complete; use --coating-bulk for matched per-wave critical-field brackets.'
    save()


def energy_reference():
    """Thermodynamic normalization and independent continuum-wave controls."""
    from fourier_born_reference import free_energy,response,specular_free_energy
    from born_cell import frequency
    from cell_stack import Background
    root=Path(__file__).parent;started=time.monotonic()
    beta=np.pi/(2*np.sqrt(6))
    material=json.loads((root/'cell_coating_band.json').read_text())['settings']['material']
    output=dict(scope='Born thermodynamic derivatives, continuum quadratic form and ideal-interface units; not global Bsh.',
        settings=dict(workers=1,blas_threads=1,estimated_wall_seconds=120),
        source_sha256={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in
            ['born_cell.py','cell_stack.py','fourier_born_reference.py','cell_stack_pilot.py','cell_coating_band.json']},
        thermodynamic=[],local_states=[],spatial=[])
    def save():
        output['wall_seconds']=time.monotonic()-started
        output['peak_rss_platform_units']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        (root/'cell_energy_reference.json').write_text(json.dumps(output,indent=2)+'\n')
    def derivatives(fun,x,step):
        x=np.asarray(x,dtype=float);value=fun(x);eye=np.eye(len(x))*step
        grad=np.zeros(len(x));hessian=np.zeros((len(x),len(x)))
        for i,ei in enumerate(eye):
            plus,minus=fun(x+ei),fun(x-ei)
            grad[i]=(plus-minus)/(2*step);hessian[i,i]=(plus-2*value+minus)/step**2
            for j,ej in enumerate(eye[:i]):
                hessian[i,j]=hessian[j,i]=(fun(x+ei+ej)-fun(x+ei-ej)-fun(x-ei+ej)+fun(x-ei-ej))/(4*step**2)
        return value,grad,hessian
    omega=np.array([.17,.51,1.4,4.,12.]);weights=np.array([.34,.34,.8,2.,7.])
    for gamma,q in [(0.,.4),(material['gamma'],1.23),(30.,2.)]:
        x=np.array([.83,q]);fun=lambda x:free_energy(*x,gamma,omega,weights,1.)
        r=response(*x,gamma,omega,weights,1.,0.,0.,96,8)
        target=np.array([[r[0,0],r[0,2]],[-beta*r[3,0],-beta*r[3,2]]])
        records=[]
        for step in [1e-3,5e-4]:
            value,gradient,hessian=derivatives(fun,x,step)
            records.append(dict(step=step,energy=value,gradient=gradient.tolist(),hessian=hessian.tolist(),
                max_curvature_difference=float(np.max(abs(hessian-target)))))
        extrapolated=(4*np.array(records[1]['hessian'])-np.array(records[0]['hessian']))/3
        output['thermodynamic'].append(dict(extrapolated_curvature=extrapolated.tolist(),
            max_extrapolated_difference=float(np.max(abs(extrapolated-target))),gamma=gamma,gap=x[0],q=q,omega=omega.tolist(),weights=weights.tolist(),
            response_curvature=target.tolist(),differences=records));save()
    # Equilibrium direct energy, not integration of a spatial response/current.
    nodes,wt=matsubara_rule(8);ratio=1.85/18;factor=2*ratio*np.exp(.5772156649015329)
    om=factor*(nodes+.5);wt=factor*wt;gamma=material['gamma'];bulk=bulk_gap(ratio)
    zero=free_energy(bulk,0.,gamma,om,wt,bulk)
    for q in [1.20,1.28]:
        gap=.83;fun=lambda x:free_energy(*x,gamma,om,wt,bulk)
        for _ in range(8):
            value,gradient,hessian=derivatives(fun,[gap,q],5e-4)
            if abs(gradient[0])<2e-9:break
            gap-=gradient[0]/hessian[0,0]
            if gap<=0:raise RuntimeError('Nonpositive independent equilibrium gap.')
        else:raise RuntimeError('Independent energy equilibrium did not converge.')
        relaxed=hessian[1,1]-hessian[0,1]**2/hessian[0,0]
        output['local_states'].append(dict(q=q,gap=gap,energy=value,gap_gradient=gradient[0],
            current=-gradient[1]/beta,relaxed_current_curvature=relaxed,
            field_over_bc0=float(np.sqrt(4*(value-zero))),
            interpretation='Local high-kappa screening field; not finite-kappa Bsh.'));save()
    # In common coordinates the material gap-work density equals Bc0_i^2.
    scale=material['xi0_model_nm']/material['xi_nb_nm']
    source_ratio=(material['bc_tesla']/material['bc_nb_tesla'])/(material['lambda_clean_nm']/material['lambda_nb_nm'])
    output['interface_units']=dict(coating_xi_ratio=scale,coating_source_ratio=source_ratio,
        gap_work_density_ratio=source_ratio/scale,bc0_squared_ratio=(material['bc_tesla']/material['bc_nb_tesla'])**2,
        relative_difference=float(source_ratio/scale/(material['bc_tesla']/material['bc_nb_tesla'])**2-1))
    # Nonuniform, two-material Gibbs energy: independent trace, fresh Born
    # self-energies and explicit field-work boundary, not a residual integral.
    hs=[np.array([.15,.35]),np.array([.2,.8])];scales=[scale,1.]
    rates=[gamma,0.];ratios=[ratio,.2];bulks=[bulk,bulk_gap(.2)]
    coefficients=[source_ratio,1.];cn=np.sqrt(6)/(np.pi*KAPPA**2)
    test_rule=(np.arange(8),np.ones(8))
    def transport(index):
        return lambda g,q,k:evaluate(g,q,hs[index],ratios[index],rates[index],test_rule,bulks[index],k,4,8)
    model=Background([(transport(i),hs[i],scales[i],cn*coefficients[i]) for i in range(2)])
    profile=model.solve(.2,np.r_[np.repeat(bulks,2),[.15,.1,.05,.01]])
    frozen=[]
    for i in range(2):
        factor_i=2*ratios[i]*np.exp(.5772156649015329)
        frozen.append([frequency(profile['gap'][2*i:2*i+2],scales[i]*profile['potential'][2*i:2*i+2],
            hs[i],factor_i*(node+.5),rates[i],0.,4,8)['sigma'] for node in range(8)])
    def gibbs(state,freeze=False):
        energy=0.;gap=state[:4];potential=state[4:]
        for i in range(2):
            g=gap[2*i:2*i+2];q=scales[i]*potential[2*i:2*i+2]
            factor_i=2*ratios[i]*np.exp(.5772156649015329)
            for node in range(8):
                om_i=factor_i*(node+.5)
                sigma=frozen[i][node] if freeze else frequency(g,q,hs[i],om_i,rates[i],0.,4,8)['sigma']
                energy+=coefficients[i]*factor_i*specular_free_energy(g,q,hs[i],om_i,rates[i],sigma,bulks[i],4,8)
        distance=(model.h[:-1]+model.h[1:])/2
        energy+=beta/(2*cn)*(np.sum(np.diff(potential)**2/distance)+2*potential[-1]**2/model.h[-1])
        energy+=beta/cn*profile['magnetic'][0]*potential[0]
        return energy
    target=model.work_weights()[:,None]*model.zero_wave(profile)
    checks=[]
    for step in [5e-4,2.5e-4]:
        value,gradient,hessian=derivatives(gibbs,profile['state'],step)
        checks.append(dict(step=step,energy=value,max_gradient=float(max(abs(gradient))),
            hessian=hessian.tolist(),max_curvature_difference=float(np.max(abs(hessian-target)))))
    _,_,frozen_hessian=derivatives(lambda x:gibbs(x,True),profile['state'],2.5e-4)
    output['coupled_gibbs']=dict(coating_widths=hs[0].tolist(),nb_widths=hs[1].tolist(),
        ratios=ratios,rates=rates,matsubara_nodes=8,polar=4,azimuths=8,
        surface_q=.2,outer_field=profile['magnetic'][0],gap=profile['gap'].tolist(),potential=profile['potential'].tolist(),
        response_curvature=target.tolist(),differences=checks,
        frozen_self_energy_curvature_difference=float(np.max(abs(frozen_hessian-target))))
    save()
    # Cosine U,V and sine normal phase-link modes in a specular homogeneous slab.
    px=.8;wave=.5;length=np.pi/px;coefficient=.01
    for gamma,q in [(0.,.4),(material['gamma'],1.23)]:
        r=response(.83,q,gamma,[.31],[1.],1.,px,wave,96,64)
        signs=np.diag([1.,-1.,1.])
        target=np.einsum('ij,jk,kl->il',signs,np.vstack([r[0],-beta*r[2],-beta*r[3]]),signs)
        for n in [8,16,32]:
            h=np.full(n,length/n);distance=h[:-1];x=(np.arange(n)+.5)*length/n
            basis=np.zeros((3*n-1,3));basis[:n,0]=basis[2*n-1:,2]=np.cos(px*x)
            basis[n:2*n-1,1]=distance*np.sin(px*np.arange(1,n)*length/n)
            tick=time.monotonic();raw=frequency(np.full(n,.83),np.full(n,q),h,.31,gamma,wave,12,24)
            rr=dict(gap_tangent=-raw['response'][0].real,jx=raw['jx'],jy=raw['jy'])
            rr['gap_tangent'][:,:n]+=np.eye(n)/np.hypot(.31,1.)
            matrix=finite_wave_matrix(rr,h,wave,coefficient)
            row=np.r_[h,np.full(n-1,beta/coefficient),h*beta/coefficient]
            # Independent magnetic energy: (beta/2C) integral |curl Q|^2.
            face=np.zeros((n-1,3*n-1));face[:,n:2*n-1]=-wave*np.diag(1/distance)
            for i in range(n-1):face[i,2*n-1+i:2*n+1+i]=[-1/distance[i],1/distance[i]]
            flux=np.einsum('ij,jk->ik',face,basis)
            magnetic=beta/coefficient*np.einsum('ia,i,ib->ab',flux,distance,flux)/(length/2)
            measured=np.einsum('ia,i,ij,jb->ab',basis,row,matrix,basis)/(length/2)-magnetic
            curl=np.array([0.,wave,px]);continuum_magnetic=beta/coefficient*np.outer(curl,curl)
            output['spatial'].append(dict(gamma=gamma,q=q,cells=n,polar=12,azimuths=24,
                omega=.31,normal_wave=px,parallel_wave=wave,length=length,
                continuum_matter=target.tolist(),cell_matter=measured.tolist(),
                max_matter_difference=float(np.max(abs(measured-target))),
                max_magnetic_difference=float(np.max(abs(magnetic-continuum_magnetic))),
                max_asymmetry=float(np.max(abs(measured-measured.T))),wall_seconds=time.monotonic()-tick))
            save();print('ENERGY',gamma,n,output['spatial'][-1]['max_matter_difference'],flush=True)
    save()


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--coating-minimum',action='store_true',help='Refine the existing bulk critical-wave neighborhood and test an interior continuous-wave proposal.')
    parser.add_argument('--energy-reference',action='store_true',help='Check Born thermodynamics, homogeneous continuum energy and interface work units.')
    parser.add_argument('--coating-bulk',action='store_true',help='Bracket critical fields per coating wave using the completed broad band and known negative upper state.')
    parser.add_argument('--coating-resume',action='store_true',help='Reuse the interrupted film modes after fresh background verification; continue the same coating search.')
    parser.add_argument('--coating-controls',action='store_true',help='Refine depth and angles separately at the already-negative critical-wave endpoint below the stack test field.')
    parser.add_argument('--coating-search',action='store_true',help='Search coating waves in the refined stack and bulk without ranking positive eigenvalues across waves.')
    parser.add_argument('--stack-refined',action='store_true',help='Refine the actual coupled negative endpoint rather than the old positive load.')
    parser.add_argument('--nb-controls',action='store_true',help='Separate clean-Nb angle, spacing, remote-domain and frequency controls.')
    parser.add_argument('--comparison',action='store_true',help='Run coupled and both bulk momentum probes.')
    parser.add_argument('--coating-q',type=float,help='Probe bulk coating at one stated surface momentum.')
    parser.add_argument('--nb-reference',action='store_true',help='Locate the clean-Nb zero-wave field maximum against the published reference.')
    parser.add_argument('--critical',action='store_true',help='Narrow the sampled coupled crossing and test bulk coating at q=1.35.')
    parser.add_argument('--stack-q',type=float,default=10.65,help='Coupled upper-load probe in Nb momentum units.')
    args=parser.parse_args()
    if args.coating_minimum:coating_search(bulk_only=True,minimum=True)
    elif args.energy_reference:energy_reference()
    elif args.coating_bulk:coating_search(bulk_only=True)
    elif args.coating_resume:coating_search(resume=True)
    elif args.coating_controls:coating_search(True)
    elif args.coating_search:coating_search()
    elif args.stack_refined:main(True)
    elif args.nb_controls:nb_controls()
    elif args.comparison or args.critical or args.nb_reference or args.coating_q is not None:
        comparison(args.stack_q,args.critical,args.nb_reference,args.coating_q)
    else:main()
