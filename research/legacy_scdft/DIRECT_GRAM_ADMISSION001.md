# Prospective full direct transformed Gram001

Question: can direct outward formation certify all58directions per side, where
original-Gram interval contraction was inconclusive at±1e18? Exact selected
norm audits and distinct full replays show actual late norms near1. Qualify
Gram before any additional moments/inverse; a positive Gram alone will not
solve conditioning or establish the scientific response. No guaranteed success.

Sourceb7298cd exactCI46429703286SUCCESS1092tests/all5newran/moment; local1092PASS,
737compile/moment/diff. Bind original U, actual stored58transform, earlier10exact
norms, full parent/source/executable closure before/after. One side at a time,
128state tiles,58rows inside existing64native limit. Direct integer entry
formation/outward rounding; native interval covariance includes formation error.
All134807states,1054tiles,61132first-state exact original-factor controls.
Persist125100896Bstate-major formed intervals (<256MiBfile), complete progress
and both58Gram matrices. All10exactknown norms must lie on Gram diagonals.
Positive Gershgorin lower is a sufficient certificate only; inconclusive/negative
bounds remain outcomes, never proof of rank loss or a reason to retry.

Forecast from measured5directions22.52s:58/5scale261.3s; allow covariance/control
and bookkeeping overhead, total<360s/<128MiB, hard420s. Current572.404901sheadroom
supports full420reservation without cap increase. Scientific value: either
certify a useful candidate or identify the actual remaining Gram obstruction
before a more expensive conditioning pass. No cheaper sampled norm proves
full rank; reusing old intervals cannot recover lost correlations. No electronic,
phonon or pairing kernels, inverse fit, retry or further reservation admitted.

One guard/quiet watcher,120continuous normal-pressure seconds/20minlaunchceiling,
3GiB individual/group/workspace,1.5GiB disk reserve,256MiBfile,16MiBconsole,
one-thread controls, separate scopedcaffeinate-i-w-knownPID. Leave Brave,
Docker/OrbStack/unrelated processes untouched. Public admission/manifest and all
copied recipe bytes verified before execution. Charge whole346thterminalreceipt,
reconcile345prior receipts and PIDs, publish accounting BEFORE scientific readback.

Acceptance: persisted full covariance replay from saved intervals, with distinct
struct reader and LAST-state exact original-factor controls eachtile (producer
uses FIRST), all counts/progress/pins/nativeprotocol/receipt matched. Recompute
both fullGram bounds and all10knownnorm controls. This replays covariance fully
and exact source entries at declared controls; it does NOT independently repeat
every transformed entry. Producer's tested exact integer algorithm supplies
remaining formation arithmetic. Report that scope, all costs and outcomes.
Guard/CI/tests/staging/quiet/readback/model/publication costs are separate.

Exact Python3.13 recipes, no-O, fresh roots, no restart:

## run

```python
from array import array
from fractions import Fraction as F
from pathlib import Path
import json,sys,time
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from direct_basis_formation import transformed_tile
from joint_projected_tile import tile_covariance
from projected_gram_enclosure import projected_gram
from block_frobenius_enclosure import outward
began=time.perf_counter();mp=R/'direct_gram001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);pins=check_pins(m)
assert identity(__file__)==m['runner'] and not (root/'formed-columns.bin').exists()
screen=json.loads(Path(m['screen']).read_text());counts=m['counts'];n=sum(counts);rank=m['rank'];assert rank==58 and counts==[66867,67940]
known=json.loads((R/'direct_basis001_result.json').read_text());blocks=[];controls=0;seen=0
with Path(m['upath']).open('rb') as u,(root/'formed-columns.bin').open('xb') as out,(root/'progress.jsonl').open('x') as progress:
 for side,count in enumerate(counts):
  first=0 if side==0 else counts[0];s=next(c for c in screen['blocks'][side]['candidates'] if c['width']==58)['transform_rows'];total=[[(F(0),F(0)) for j in range(rank)] for i in range(rank)]
  for pos in range(first,first+count,128):
   width=min(128,first+count-pos);columns=[]
   for k in range(rank):u.seek(8*(k*n+pos));v=array('d');v.fromfile(u,width);columns.append(v)
   y=transformed_tile(columns,s)
   # Independent original-factor exact controls on the first state of EVERY tile.
   for i in range(rank):
    exact=sum((F(columns[k][0])*F(s[k][i]) for k in range(rank)),F(0));assert F(y[i][0][0])<=exact<=F(y[i][0][1]);controls+=1
   cov=tile_covariance(m['executable'],y,timeout_s=10)
   for i in range(rank):
    for j in range(rank):
     lo,hi=total[i][j];a,b=cov[i][j];total[i][j]=(lo+F(a),hi+F(b))
   array('d',[x for j in range(width) for row in y for x in row[j]]).tofile(out)
   seen+=width;progress.write(json.dumps(dict(side=side,first=pos,last=pos+width,completed=seen,wall_s=time.perf_counter()-began))+'\n');progress.flush()
  gram=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in total]
  bounded=projected_gram(gram,[[float(i==j) for j in range(rank)] for i in range(rank)])
  for record in known['rows'][side]['directions']:
   q=record['exact_square'];exact=F(int(q['numerator']),int(q['denominator']));i=record['direction']-1;lo,hi=bounded['gram_intervals'][i][i];assert F(lo)<=exact<=F(hi)
  blocks.append(dict(side=side+1,states=count,**bounded))
assert seen==n and (root/'formed-columns.bin').stat().st_size==16*n*rank and check_pins(m)==pins
result=dict(blocks=blocks,completed_states=seen,exact_original_factor_entry_controls=controls,all_selected_exact_norm_controls=True,formed=identity(root/'formed-columns.bin'),manifest=identity(mp),full_input_coverage=True,conditioned_equilibrium_verified=False,physical_response_verified=False,engine_wall_s=time.perf_counter()-began)
(root/'direct-gram-result.json').write_text(json.dumps(result,indent=2)+'\n');print('DIRECT_GRAM_COMPLETE',seen,controls)
```

## launch

```python
import json,os,subprocess,time,urllib.request,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');P=R.parent;sys.path.insert(0,str(R))
from scoped_guard_launch import launch
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=P,text=True).strip()
assert subprocess.check_output(['git','ls-remote','origin','refs/heads/main'],cwd=P,text=True).split()[0]==head
for n in ('DIRECT_GRAM_ADMISSION001.md','direct_gram001_manifest.json'):
 assert urllib.request.urlopen(f'https://raw.githubusercontent.com/noahsong-sdg/sc-dft-exp/{head}/research/{n}',timeout=30).read()==(R/n).read_bytes()
m=json.loads((R/'direct_gram001_manifest.json').read_text());root=Path(m['cwd'])
assert Path(__file__).read_bytes()==(root/'launch-prospective.py').read_bytes()
assert not (root/'campaign_launch_watch.json').exists() and not (root/'results').exists()
guard,idle=launch(['/opt/homebrew/opt/python@3.13/bin/python3.13',str(R/'macos_native_guard_v2.py'),'gram','420',str(root),*m['command']],root)
pids=dict(launcher=os.getpid(),guard=guard.pid,caffeinate=idle.pid)
print('PUBLIC_BYTES_VERIFIED '+head+' '+json.dumps(pids),flush=True)
while guard.poll() is None:
 try:w=json.loads((root/'campaign_launch_watch.json').read_text())
 except (FileNotFoundError,json.JSONDecodeError):w={}
 if 'pid' in w:assert w['pid']==guard.pid
 if w.get('phase')=='running' and 'child' not in pids:
  rows=subprocess.check_output(['/bin/ps','-axo','pid=,ppid=,pgid='],text=True)
  for row in rows.splitlines():
   pid,parent,group=map(int,row.split())
   if parent==guard.pid and group==pid:
    pids['child']=pid;print('OBSERVED_CHILD '+json.dumps(pids),flush=True)
 (root/'observed-processes.json').write_text(json.dumps(pids,indent=2)+'\n')
 time.sleep(.03 if w.get('phase')=='running' or w.get('normal_seconds',0)>=105 else 1)
idle.wait(timeout=5)
(root/'observed-processes.json').write_text(json.dumps(pids,indent=2)+'\n')
if guard.returncode:raise RuntimeError('Guard exit '+str(guard.returncode))
if idle.returncode:raise RuntimeError('Scoped caffeinate exit '+str(idle.returncode))
```

## account

```python
import datetime,json,math,subprocess,sys
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
m=json.loads((R/'direct_gram001_manifest.json').read_text());root=Path(m['cwd']);rp=root/'results/gram/receipt.json'
assert Path(__file__).read_bytes()==(root/'account-prospective.py').read_bytes()
r=json.loads(rp.read_text());w=json.loads((root/'campaign_launch_watch.json').read_text());pids=json.loads((root/'observed-processes.json').read_text())
assert w['phase'] in ('completed','failed') and w['pid']==pids['guard']
assert {'launcher','caffeinate','guard'}<=set(pids) and len(set(pids.values()))==len(pids)
processes=subprocess.run(['ps','-p',','.join(map(str,pids.values())),'-o','pid=,comm='],capture_output=True,text=True)
assert not processes.stdout.strip(),'Owned process remains; inspect without restarting'
assert r['command']==m['command'] and r['cwd']==m['cwd'] and r['guard_source_sha256']==m['guard_source_sha256']
assert r['continuous_deadline_s']==420 and r['status'] in ('PASS','FAIL') and math.isfinite(r['wall_s']) and r['wall_s']>=0
old=json.loads((R/'expanded_moment_full001_budget_audit.json').read_text());ids={e['receipt']['path']:e['receipt'] for e in old['records']}
last=json.loads((R/'expanded_moment_full001_terminal_accounting.json').read_text());ids[last['receipt']['path']]=last['receipt'];
previous=json.loads((R/'velocity_2k001_terminal_accounting.json').read_text());ids[previous['receipt']['path']]=previous['receipt'];previous2=json.loads((R/'stencil_2k001_terminal_accounting.json').read_text());ids[previous2['receipt']['path']]=previous2['receipt'];assert len(ids)==345
for path,pin in ids.items():assert identity(path)==pin
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==346 and set(map(str,paths))==set(ids)|{str(rp)}
historical={e['receipt']['path'] for e in old['records'] if e['campaign']=='historical'}
after=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert math.isclose(after,m['new_native_total_before_s']+r['wall_s'],rel_tol=0,abs_tol=1e-8) and after<=42000
out=dict(observed_at_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),manifest=identity(R/'direct_gram001_manifest.json'),receipt=identity(rp),watch=w,observed_processes=pids,status=r['status'],exit=r['exit'],error=r['error'],guard_wall_s=r['wall_s'],new_guarded_before_s=m['new_native_total_before_s'],new_guarded_after_s=after,all_terminal_receipt_count=346,historical_guarded_s=old['totals_s']['historical'],combined_guarded_after_s=old['totals_s']['historical']+after,new_guarded_cap_s=42000,remaining_new_guarded_s=42000-after,scientific_acceptance=False)
p=R/'direct_gram001_terminal_accounting.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
```

## accept

```python
from array import array
from fractions import Fraction as F
from pathlib import Path
import json,sys,time,resource,struct
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity,check_pins
from joint_projected_tile import tile_covariance
from projected_gram_enclosure import projected_gram
from block_frobenius_enclosure import outward
start=time.perf_counter();mp=R/'direct_gram001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);pins=check_pins(m)
assert Path(__file__).read_bytes()==(root/'accept-prospective.py').read_bytes()
a=json.loads((R/'direct_gram001_terminal_accounting.json').read_text());receipt=json.loads((root/'results/gram/receipt.json').read_text());assert a['receipt']==identity(root/'results/gram/receipt.json') and receipt['status']=='PASS' and receipt['exit']==0 and receipt['error'] is None
assert receipt['command']==m['command'] and receipt['cwd']==m['cwd'] and receipt['continuous_deadline_s']==420
raw=json.loads((root/'direct-gram-result.json').read_text());assert raw['manifest']==identity(mp) and raw['formed']==identity(root/'formed-columns.bin')
assert raw['completed_states']==134807 and raw['exact_original_factor_entry_controls']==61132 and raw['full_input_coverage'] and raw['all_selected_exact_norm_controls']
assert (root/'results/gram/console.log').read_text().splitlines()==['DIRECT_GRAM_COMPLETE 134807 61132']
counts=m['counts'];rank=58;n=sum(counts);progress=[json.loads(line) for line in (root/'progress.jsonl').read_text().splitlines()];expected=[];seen=0;controls=0;replayed=[]
screen=json.loads(Path(m['screen']).read_text());known=json.loads((R/'direct_basis001_result.json').read_text());formed=root/'formed-columns.bin';assert formed.stat().st_size==16*n*rank
with formed.open('rb') as f,Path(m['upath']).open('rb') as u:
 for side,count in enumerate(counts):
  first=0 if side==0 else counts[0];s=next(c for c in screen['blocks'][side]['candidates'] if c['width']==58)['transform_rows'];total=[[(F(0),F(0)) for _ in range(rank)] for _ in range(rank)]
  for pos in range(first,first+count,128):
   width=min(128,first+count-pos);payload=f.read(16*rank*width);assert len(payload)==16*rank*width
   y=[[list(struct.unpack_from('<dd',payload,16*(j*rank+i))) for j in range(width)] for i in range(rank)]
   # Different exact source control: LAST state of each tile, all directions.
   inputs=[]
   for k in range(rank):u.seek(8*(k*n+pos+width-1));inputs.append(F(struct.unpack('<d',u.read(8))[0]))
   for i in range(rank):
    exact=sum((inputs[k]*F(s[k][i]) for k in range(rank)),F(0));assert F(y[i][-1][0])<=exact<=F(y[i][-1][1]);controls+=1
   cov=tile_covariance(m['executable'],y,timeout_s=10)
   for i in range(rank):
    for j in range(rank):
     lo,hi=total[i][j];a0,b=cov[i][j];total[i][j]=(lo+F(a0),hi+F(b))
   seen+=width;expected.append((side,pos,pos+width,seen))
  gram=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in total]
  bounded=projected_gram(gram,[[float(i==j) for j in range(rank)] for i in range(rank)])
  assert dict(side=side+1,states=count,**bounded)==raw['blocks'][side]
  lower=[];upper=[]
  for i,row in enumerate(bounded['gram_intervals']):
   radius=sum((max(abs(F(lo)),abs(F(hi))) for j,(lo,hi) in enumerate(row) if j!=i),F(0));lower.append(F(row[i][0])-radius);upper.append(F(row[i][1])+radius)
  assert bounded['positive_lower_bound']==(min(lower)>0)
  for record in known['rows'][side]['directions']:
   q=record['exact_square'];exact=F(int(q['numerator']),int(q['denominator']));i=record['direction']-1;lo,hi=bounded['gram_intervals'][i][i];assert F(lo)<=exact<=F(hi)
  replayed.append(dict(side=side+1,states=count,gram_lower=bounded['gram_eigenvalue_lower'],gram_upper=bounded['gram_eigenvalue_upper'],independent_persisted_matrix_gershgorin_lower=outward(min(lower),False),independent_persisted_matrix_gershgorin_upper=outward(max(upper),True),positive=bounded['positive_lower_bound']))
 assert not f.read(1)
assert [(r['side'],r['first'],r['last'],r['completed']) for r in progress]==expected and controls==61132 and check_pins(m)==pins
out=dict(manifest=identity(mp),receipt=receipt,raw=raw,persisted_full_covariance_replay_matches=True,independent_last_state_exact_entry_controls=controls,selected_exact_norm_controls=10,complete_source_reformation_independently_repeated=False,formed=identity(formed),replayed=replayed,source_ci=m['source_ci'],checked_input_identities=len(pins),conditioned_equilibrium_verified=False,physical_response_verified=False,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
p=R/'direct_gram001_result.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(replayed=replayed,cost=out['cost'],pins=len(pins)),indent=2))
```
