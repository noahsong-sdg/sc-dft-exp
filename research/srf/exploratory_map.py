"""Three-thickness/two-rate fixed-field experiment, not a Bsh threshold map.

Run with single BLAS threads. Coarse signs screen candidates; finer sampled
bands and independent resolution checks remain necessary for interpretation.
"""
import argparse
import hashlib
import json
from pathlib import Path
import resource
import sys
import time
import numpy as np
from born_cell import evaluate
from cell_stack import Background,finite_wave_matrix,spectrum
from stability import KAPPA,bulk_gap,matsubara_rule

ROOT=Path(__file__).parent
THICKNESSES=(150.,186.71099075780822,250.)
FULL_WAVES=[(1,k) for k in (.00390625,.03125,.125,.5,1.,2.,4.)]+[(0,k) for k in (.03125,.0625,.125,.25,.5,.6488131428685605,1.,2.,4.)]
SCREEN_WAVES=[(1,.00390625),(0,.6488131428685605),(0,1.)]


def wave_probe(value):
    layer,wave=value.split(':');layer=int(layer);wave=float(wave)
    if layer not in (0,1) or not np.isfinite(wave) or wave<=0:
        raise ValueError('Probe requires layer 0/1 and a positive finite wave')
    return layer,wave


def qualified_seed(record):
    if 'cases' in record:
        if len(record['cases'])!=1:
            raise ValueError('Select a single equilibrium seed case')
        record=record['cases'][0]
    if (not record.get('background_qualified') or not record.get('history')
            or not np.isfinite(record['history'][-1]) or record['history'][-1]>=2e-8):
        raise ValueError('Qualified equilibrium seed required')
    return record


class FieldBackground(Background):
    """Eliminate Qs to impose the outer magnetic field in reference units."""
    def assemble(self,state,magnetic_field):
        qs=state[self.n]-magnetic_field*self.h[0]/2
        residual,jac,profile=super().assemble(state,qs)
        profile['potential_jacobian']=jac.copy()
        jac[self.n,self.n]+=2/self.h[0]**2
        return residual,jac,profile

    def zero_wave(self,profile):
        return super().zero_wave(dict(profile,jacobian=profile['potential_jacobian']))

    def branch_tangent(self,profile):
        return super().branch_tangent(dict(profile,jacobian=profile['potential_jacobian']))


def widths(nc,ns,thickness,material):
    u=np.linspace(0,1,nc+1);left=np.expm1(8*np.minimum(u,1-u))/(2*np.expm1(4))
    coat=thickness/material['xi0_model_nm']*np.where(u<=.5,left,1-left)
    nb=8*np.expm1(2*np.linspace(0,1,ns+1))/np.expm1(2)
    return [np.diff(coat),np.diff(nb)]


def interpolate(seed,h):
    parts=[];count=len(seed['widths'][0])
    for key in ('gap','potential'):
        for layer,cut in enumerate((slice(0,count),slice(count,None))):
            old=np.asarray(seed['widths'][layer]);new=np.asarray(h[layer])
            x=(np.cumsum(old)-old/2)/sum(old);y=(np.cumsum(new)-new/2)/sum(new)
            parts.append(np.interp(y,x,np.asarray(seed[key])[cut]))
    return np.concatenate(parts)


def eigen_record(matrix,weights):
    s=spectrum(matrix,weights);e=s['eigenvalues'];v=s['vectors'][:,0]
    out=dict(lowest_real=float(e[0].real),negative_count=int(sum(e.real<0)),max_imag=float(max(abs(e.imag))),asymmetry=s['asymmetry'],eigen_residual=float(max(abs(weights*np.einsum('ij,j->i',matrix,v)-e[0]*v))),mode=v.real.tolist())
    if not (np.all(np.isfinite(e)) and np.all(np.isfinite(v)) and all(np.isfinite(out[k]) for k in ('max_imag','asymmetry','eigen_residual'))):
        raise RuntimeError('Nonfinite spectrum or eigenmode diagnostics')
    if out['max_imag']>1e-9 or out['asymmetry']>1e-9 or out['eigen_residual']>1e-8:
        raise RuntimeError('Spectrum failed work-conjugacy/eigenmode checks')
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--points',nargs='+',default=['d250_g2','d250_g1','d150_g1','d187_g2','d150_g2'])
    parser.add_argument('--resolution',choices=['screen','fine','angular'],default='screen')
    parser.add_argument('--thicknesses',type=float,nargs='+',default=THICKNESSES)
    parser.add_argument('--seed',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--field-mt',type=float)
    parser.add_argument('--waves',type=wave_probe,nargs='+')
    args=parser.parse_args();started=time.monotonic()
    names=['born_cell.py','cell_stack.py','stability.py','exploratory_map.py','cell_conservative.json','born_coating_depth64_corrected.json']
    saved=json.loads((ROOT/'cell_conservative.json').read_text());baseline=saved['cases'][0]
    assert baseline['complete'] and len(baseline['modes'])==16
    material=json.loads((ROOT/names[-1]).read_text())['settings']['parent_settings']['material']
    nc,ns,polar,azimuths=(16,32,8,16) if args.resolution=='screen' else (24,48,16,32) if args.resolution=='fine' else (24,48,24,48)
    xi=material['xi0_model_nm']/material['xi_nb_nm'];cn=np.sqrt(6)/(np.pi*KAPPA**2)
    cc=cn*(material['bc_tesla']/material['bc_nb_tesla'])/(material['lambda_clean_nm']/material['lambda_nb_nm'])
    scale=np.pi*KAPPA/np.sqrt(6)*material['bc_nb_tesla'];target=baseline['field_tesla'] if args.field_mt is None else args.field_mt/1000;rule=matsubara_rule(8)
    if not np.isfinite(target) or target<=0:
        raise ValueError('Positive finite applied field required')
    ratios=[1.85/18,.2];bulks=[bulk_gap(t) for t in ratios]
    out=dict(question='Fixed-field thickness/disorder contrast at '+str(target*1000)+' mT',scope='Fixed-field finite-grid sampled sectors; not Bsh(d,ell), continuous-wave minima or material accuracy.',command=sys.argv,protocol_python=Path(__file__).read_text(),source_sha256={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in names},settings=dict(resolution=args.resolution,cells=[nc,ns],polar=polar,azimuths=azimuths,target_field_tesla=target,temperature_kelvin=1.85,workers=1,blas_threads=1,python=sys.version,numpy=np.__version__,case_budget_seconds=600 if args.resolution=='screen' else 3000 if args.resolution=='fine' else 1500,phase_cap_seconds=7200,matsubara_nodes=rule[0].tolist(),matsubara_weights=rule[1].tolist()),reused_baseline=dict(point='d187_g1',artifact='cell_conservative.json',field_tesla=baseline['field_tesla'],scope='Historical qualified baseline; not recomputed or promoted to the requested field.'),cases=[])
    path=args.output or ROOT/('exploratory_'+args.resolution+'.json')
    if path.exists():raise FileExistsError('Preserve the existing experiment artifact: '+str(path))
    def save():
        out.update(monotonic_seconds=time.monotonic()-started,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        path.write_text(json.dumps(out,indent=2)+'\n')
    if any(not np.isfinite(d) or d<=0 for d in args.thicknesses):
        raise ValueError('Positive finite coating thicknesses required')
    configurations={f'd{round(d)}_g{g}':(d,g) for d in args.thicknesses for g in (1,2)}
    if len(configurations)!=2*len(args.thicknesses):
        raise ValueError('Thickness labels must be distinct after rounding')
    if any(point not in configurations for point in args.points):
        raise ValueError('Requested point absent from thickness/rate configurations')
    supplied_seed=None
    if args.seed:
        supplied_seed=qualified_seed(json.loads(args.seed.read_text()))
        out['source_sha256'][str(args.seed)]=hashlib.sha256(args.seed.read_bytes()).hexdigest()
    out['settings']['thicknesses_nm']=list(args.thicknesses)
    for point in args.points:
        thickness,factor=configurations[point];case_started=time.monotonic();h=widths(nc,ns,thickness,material)
        seed=supplied_seed or baseline
        if args.resolution!='screen' and supplied_seed is None:
            screen=json.loads((ROOT/'exploratory_screen.json').read_text())
            seed=next(c for c in screen['cases'] if c['point']==point and c.get('background_qualified'))
            out['source_sha256']['exploratory_screen.json']=hashlib.sha256((ROOT/'exploratory_screen.json').read_bytes()).hexdigest()
        case=dict(point=point,thickness_nm=thickness,gamma_factor=factor,gamma=factor*material['gamma'],ell_over_xi=material['ell_over_xi']/factor,widths=[v.tolist() for v in h],evaluations=[],modes=[])
        out['cases'].append(case);save()
        def callback(i):
            def call(gap,q,k):
                if time.monotonic()-case_started>out['settings']['case_budget_seconds']:raise TimeoutError('Per-point compute budget reached')
                tick=time.monotonic();r=evaluate(gap,q,h[i],ratios[i],case['gamma'] if i==0 else 0.,rule,bulks[i],k,polar,azimuths)
                case['evaluations'].append(dict(layer=i,wave=k,seconds=time.monotonic()-tick,born_residual=r['born_residual']));save();print(point,'EVAL',case['evaluations'][-1],flush=True);return r
            return call
        calls=[callback(0),callback(1)];model=FieldBackground(list(zip(calls,h,[xi,1.],[cc,cn])))
        assemble=model.assemble
        def observed(state,field):
            values=assemble(state,field)
            case['last_evaluated_trial']=dict(state=state.tolist(),residual=float(max(abs(values[0]))),scope='Starting guess only; not necessarily an accepted Newton iterate or qualified solution.')
            save();return values
        model.assemble=observed
        try:
            p=model.solve(-target/scale,interpolate(seed,h));case.update(background_qualified=True,surface_q=p['surface_q'],gap=p['gap'].tolist(),potential=p['potential'].tolist(),history=p['history'],field_tesla=abs(p['magnetic'][0])*scale,interface_field_tesla=abs(p['magnetic'][nc])*scale)
            if abs(case['field_tesla']-target)>1e-10:raise RuntimeError('Fixed-field boundary mismatch')
            case['uniform']=eigen_record(model.zero_wave(p),model.work_weights());case['endpoints']=[];save();print(point,'BACKGROUND',case['field_tesla'],p['history'],flush=True)
            for i in range(2):
                coefficient=[cc*xi**3,cn][i];n=len(h[i]);beta=np.pi/(2*np.sqrt(6)*coefficient);weights=np.r_[h[i],np.full(n-1,beta),h[i]*beta]
                record=eigen_record(finite_wave_matrix(p['responses'][i],h[i],0.,coefficient),weights);record.update(layer=i,wave=0.);case['endpoints'].append(record)
            save()
            wave_list=args.waves if args.waves is not None else (FULL_WAVES if args.resolution=='fine' else SCREEN_WAVES)
            if min(v['lowest_real'] for v in [case['uniform'],*case['endpoints']])>0:
                for i,k in wave_list:
                    cut=slice(0,nc) if i==0 else slice(nc,None);coefficient=[cc*xi**3,cn][i];n=len(h[i]);beta=np.pi/(2*np.sqrt(6)*coefficient);weights=np.r_[h[i],np.full(n-1,beta),h[i]*beta]
                    r=calls[i](p['gap'][cut],p['potential'][cut]*[xi,1.][i],k)
                    record=eigen_record(finite_wave_matrix(r,h[i],k,coefficient),weights)
                    ward=np.diff(r['jx'],axis=0)/h[i][:,None]-k*r['jy']-2*np.sqrt(6)/np.pi*p['gap'][cut,None]*r['phase']
                    record.update(layer=i,wave=k,ward_defect=float(np.max(abs(ward))))
                    if record['ward_defect']>1e-8:raise RuntimeError('Ward identity check failed')
                    case['modes'].append(record);save();print(point,'MODE',i,k,record['lowest_real'],flush=True)
                    if record['lowest_real']<0:break
            case['status']='sampled_negative' if min(v['lowest_real'] for v in [case['uniform'],*case['endpoints'],*case['modes']])<0 else 'sampled_positive'
        except Exception as exc:
            case['status']='unresolved';case['failure']=repr(exc)
        case['monotonic_seconds']=time.monotonic()-case_started;save();print(point,'RESULT',case['status'],case['monotonic_seconds'],flush=True)
    save()


if __name__=='__main__':main()
