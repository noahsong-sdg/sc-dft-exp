"""Complete only the missing128-frequency substrate signature."""
import hashlib
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import numpy as np
from stability import Stack, Transport


def main():
    root=Path(__file__).parent;output=root/'substrate_026.json'
    if output.exists():raise SystemExit('Existing receipt retained.')
    source=root/'cutoff_control_010.json';parent=json.loads(source.read_text())
    old=next(row for row in parent['trace'] if row['case']=='stack')
    if (old['angles'],old['frequencies'],old['qs'])!=(24,128,7.5375) or old['history'][-1]>=1e-8:
        raise ValueError('Expected converged128-frequency stack state.')
    sources={name:hashlib.sha256((root/name).read_bytes()).hexdigest() for name in ['substrate_026.py','stack_modes_025.py','stability.py','response.f90']}
    for name in ['stability.py','response.f90']:
        if parent['sources'][name]!=sources[name]:raise ValueError('Changed retained operator.')
    profile=dict(qs=old['qs'],state=np.array(old['state']),film={k:np.array(v) for k,v in old['film'].items()},
        substrate={k:np.array(v) for k,v in old['substrate'].items()})
    result=dict(seed=source.name,seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),sources=sources,
        qs=old['qs'],field=old['field'],angles=24,frequencies=128,cells=[36,72],trace=[])
    started=time.monotonic()
    def save():
        result['wall_seconds']=time.monotonic()-started
        temporary=output.with_suffix('.tmp')
        temporary.write_text(json.dumps(result,indent=2)+'\n');temporary.replace(output)
    try:
        with tempfile.TemporaryDirectory(prefix='srf-stack-modes-') as tmp:
            library=Path(tmp)/'response.so';libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
            subprocess.run(['gfortran','-O3','-Wall','-Wextra','-Werror','-shared','-fPIC','-J',tmp,
                str(root/'response.f90'),'-o',str(library),*libraries],check=True,timeout=15)
            model=Stack(Transport(library,24,128),3,36,72,film_grading=3,substrate_grading=3)
            if len(profile['state'])!=model.ng+model.np-1:raise ValueError('Unexpected retained state size.')
            save()
            for block,wave in [('substrate',.25)]:
                start=time.monotonic()
                matrix=model.matrices(profile,0)[0] if block=='coupled' else model.substrate.stability(profile['substrate'],wave)
                sign,log=model.transport.signature(matrix)
                row=dict(block=block,wave=wave,sign=sign,logabs=log,wall_seconds=time.monotonic()-start)
                result['trace'].append(row);save();print(json.dumps(row),flush=True)
    except Exception as error:result['failure']=dict(type=type(error).__name__,message=str(error))
    finally:save()
    if 'failure' in result:raise SystemExit(1)


def bounded_main():
    output=Path(__file__).with_name('substrate_026.json')
    if output.exists():raise SystemExit('Existing receipt retained.')
    from stack_modes_025 import run_with_deadline
    started=time.monotonic()
    status=run_with_deadline([sys.executable,str(Path(__file__).resolve()),'--worker'],95)
    if status==124:
        result=json.loads(output.read_text()) if output.exists() else {}
        result['wall_seconds']=time.monotonic()-started
        result['failure']=dict(type='ProcessDeadlineExceeded',message='95-second owned-worker deadline reached.')
        temporary=output.with_suffix('.tmp')
        temporary.write_text(json.dumps(result,indent=2)+'\n');temporary.replace(output)
    raise SystemExit(status)


if __name__=='__main__':
    if sys.argv[1:]==['--worker']:main()
    else:bounded_main()
