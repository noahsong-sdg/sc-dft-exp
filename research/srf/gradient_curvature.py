"""Independent homogeneous curvature check for the quadratic response screen.

Relax the gap on each homogeneous finite-Gamma branch before comparing the
material energy Schur complement. No Maxwell/film Bsh or global stability
criterion is inferred from this local Fourier diagnostic.
"""
import argparse,hashlib,json
from pathlib import Path
import resource,time
import numpy as np
from bulk_threshold_benchmark import analytic_state
from fourier_born_reference import response
from gradient_screen import expansion,predict
from stability import bulk_gap,matsubara_rule


def curvature(result):
    h=np.array([1.,-np.pi/(2*np.sqrt(6)),-np.pi/(2*np.sqrt(6))])[:,None]*result[[0,2,3]]
    if np.max(abs(h-h.T))>1e-8 or h[0,0]<=0:
        raise ValueError('Symmetric material Hessian and positive gap block required')
    return float(h[2,2]-h[2,0]*h[0,2]/h[0,0])


def homogeneous_state(q,gamma,omega,weight,bulk):
    # This screen spans q=1.6..1.8, beyond the depairing-only helper's range.
    # Its low-gap trial can leave the physical Born self-energy branch.
    low,high=.6*bulk,bulk
    def evaluate(delta):
        f,_,current=analytic_state(delta,q,gamma,omega,weight)
        return float(np.dot(weight,delta/np.hypot(omega,bulk)-f)),current
    if not evaluate(low)[0]<0<evaluate(high)[0]:
        raise ValueError('Screen superconducting gap branch not bracketed')
    for _ in range(40):
        delta=(low+high)/2;residual,current=evaluate(delta)
        if residual>0:high=delta
        else:low=delta
    return dict(q=q,gap=delta,residual=residual,current=current)


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--refined',action='store_true');parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    root=Path(__file__).parent;path=args.output
    if path.exists():raise FileExistsError(path)
    started=time.monotonic();ratio=1.85/18;gamma=6.190642638333088
    polar,azimuths=(96,64) if args.refined else (64,32)
    rule=matsubara_rule(16,16384,8) if args.refined else matsubara_rule(8);factor=2*ratio*np.exp(.5772156649015329);omega=factor*(rule[0]+.5);weight=factor*rule[1];bulk=bulk_gap(ratio)
    files=['gradient_curvature.py','gradient_screen.py','fourier_born_reference.py','bulk_threshold_benchmark.py','stability.py','gradient_screen.json']
    out=dict(scope=__doc__,gamma=gamma,ratio=ratio,polar=polar,azimuths=azimuths,refined=args.refined,protocol_python=Path(__file__).read_text(),source_sha256={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in files},frequency_nodes=rule[0].tolist(),frequency_weights=rule[1].tolist(),selection='q=1.60:0.05:1.80 brackets sampled mode-region momenta 1.621..1.798; waves are the two saved coating waves, not fitted zeroes.',cases=[],status='running')
    def save():
        out.update(wall_seconds=time.monotonic()-started,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss);path.write_text(json.dumps(out,indent=2)+'\n')
    try:
        for q in [1.6,1.65,1.7,1.75,1.8]:
            state=homogeneous_state(q,gamma,omega,weight,bulk)
            cache={}
            def call(p):
                key=tuple(p)
                if key not in cache:cache[key]=response(state['gap'],q,gamma,omega,weight,bulk,*p,polar,azimuths)
                return cache[key]
            for wave in [.6488131428685605,1.]:
                coefficients=expansion(call,[0.,wave],1/128);coarse=expansion(call,[0.,wave],1/64)
                exact=call([0.,wave]);estimated=predict(coefficients)
                record=dict(state=state,wave=wave,exact=exact.tolist(),quadratic=estimated.tolist(),exact_curvature=curvature(exact),quadratic_curvature=curvature(estimated),step_change=curvature(predict(coarse))-curvature(estimated))
                record['sign_agrees']=bool(record['exact_curvature']*record['quadratic_curvature']>0)
                out['cases'].append(record);save();print('CURVATURE',q,wave,record['exact_curvature'],record['quadratic_curvature'],record['sign_agrees'],flush=True)
        out['status']='complete'
    except Exception as error:out.update(status='unresolved',failure=repr(error));save();raise
    save()


if __name__=='__main__':main()
