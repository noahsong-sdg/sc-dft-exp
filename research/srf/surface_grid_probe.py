"""Fixed near-Tc mesh-placement control; run from the repository root."""
import argparse
import math
import hashlib
import json
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import HalfSpace,Transport,KAPPA
from bcs_reference import free_energy_field_ratio

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case',choices=['surface','frequency','temperature','root'],default='surface')
    case=parser.parse_args().case
    output=Path(__file__).with_name(f'{case}_grid_probe_004.json')
    if output.exists():raise SystemExit('Existing receipt retained.')
    started=time.monotonic()
    source=Path(__file__).with_name('onset_near_tc_depth_003.json' if case=='surface' else 'surface_grid_probe_004.json')
    retained=json.loads(source.read_text())
    if case=='surface':
        args=retained['arguments']
        if (args['cells'],args['reduced_temperature'],args['length'],args['angles'],args['frequencies'])!=(128,.98,1120.,8,16):
            raise ValueError('Seed receipt does not describe the fixed reference control.')
        profile=retained['onset']['best']['profile_low']
    else:
        if [retained[key] for key in ['cells','ratio','length','angles','frequencies','grading']]!=[128,.98,1120,8,16,6]:
            raise ValueError('Seed receipt does not describe the surface-grid control.')
        profile=retained['trace'][-1]
    ratio=.99 if case=='temperature' else .98
    scale=math.sqrt((1-ratio)/.02) if case=='temperature' else 1.
    length=1120/scale
    frequencies=32 if case=='frequency' else 16
    result=dict(seed_receipt=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                case=case,ratio=ratio,cells=128,grading=6,length=length,angles=8,frequencies=frequencies,
                waves=[wave*scale for wave in ([.08] if case=='root' else [.04,.06,.08])],trace=[],sources={name:hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                for name in ['surface_grid_probe.py','stability.py','response.f90']})
    def timeout(signum,frame):raise TimeoutError('55-second surface-grid control limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(55)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-surface-grid-') as tmp:
            library=Path(tmp)/'response.so'
            libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                            str(Path(__file__).with_name('response.f90')),'-o',str(library),*libraries],
                           check=True,capture_output=True,text=True,timeout=15)
            transport=Transport(library,8,frequencies)
            old=HalfSpace(transport,128,1120,.98,KAPPA*(120/32)**2*2.7,3 if case=='surface' else 6)
            model=HalfSpace(transport,128,length,ratio,old.kappa,6)
            gap=np.interp(model.x,old.x/scale,profile['gap'])*model.bulk/old.bulk
            q=np.interp(model.x,old.x/scale,profile['q'])*scale
            seed=np.r_[gap[:-1],q[1:-1]]
            result['first_cell']=float(model.x[1])
            result['old_first_cell']=float(old.x[1])
            result['bc_ratio']=free_energy_field_ratio(ratio,model.bulk)
            for qs in [value*scale for value in ([.13125,.131875] if case=='root' else [.13,.1325])]:
                solved=model.solve(qs,seed);seed=solved['state']
                # Persist the converged state before the more expensive mode checks.
                row=dict(qs=qs,field=solved['field'],residual=solved['history'][-1],
                         history=solved['history'],gap=solved['gap'].tolist(),q=solved['q'].tolist(),modes=[])
                result['trace'].append(row)
                for wave in result['waves']:
                    matrix=model.stability(solved,wave)
                    row['modes'].append(dict(wave=wave,sign=transport.signature(matrix)[0],
                        singular=float(np.linalg.svd(matrix,compute_uv=False)[-1])))
    except Exception as error:
        result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:
        signal.alarm(0)
    result['wall_seconds']=time.monotonic()-started
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='trace'}),flush=True)
    print(json.dumps([{k:v for k,v in row.items() if k not in ['gap','q']} for row in result['trace']]),flush=True)
    if 'failure' in result:raise SystemExit(1)

if __name__=='__main__':main()
