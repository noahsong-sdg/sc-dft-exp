import json,time,sys,signal,hashlib
from pathlib import Path
OUTPUT=Path(__file__).with_name("near_tc_warm_probe_003.json")
if OUTPUT.exists():raise SystemExit("Existing receipt retained.")
import numpy as np
sys.path.insert(0,'research/srf')
from stability import HalfSpace,Transport,KAPPA
started=time.monotonic();source=Path('research/srf/onset_near_tc_depth_003.json')
r=json.loads(source.read_text());p=r['onset']['best']['profile_low']
transport=Transport('/tmp/sc-dft-response.so',8,16)
old=HalfSpace(transport,128,1120,.98,KAPPA*(120/32)**2*2.7,3)
model=HalfSpace(transport,256,1120,.98,old.kappa,3)
gap=np.interp(model.x,old.x,p['gap']);q=np.interp(model.x,old.x,p['q'])
seed=np.r_[gap[:-1],q[1:-1]]
result=dict(seed_receipt=str(source),seed_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
            cells=256,angles=8,frequencies=16,ratio=.98,length=1120,wave=.06,trace=[])
def timeout(signum,frame):raise TimeoutError('80-second local probe limit reached.')
signal.signal(signal.SIGALRM,timeout);signal.alarm(80)
try:
 for qs in [.13,.1325]:
  profile=model.solve(qs,seed);seed=profile['state'];matrix=model.stability(profile,.06)
  result['trace'].append(dict(qs=qs,field=profile['field'],sign=transport.signature(matrix)[0],
                             residual=profile['history'][-1],history=profile['history']))
except Exception as error:result['failure']=str(error)
signal.alarm(0);result['wall_seconds']=time.monotonic()-started
OUTPUT.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2),flush=True)
