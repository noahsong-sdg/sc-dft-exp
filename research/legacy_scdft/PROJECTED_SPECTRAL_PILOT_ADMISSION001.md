# Saved projected spectral pilot001 — prospective admission and value decision

Exact helper source f1ee59fc283a9778e6f51cf58a41465a0f52a630 passed public CI46378457543:1044tests182.734s and moment replay. Local1044tests229.225s/outer229.49s/201310208B, seven focused0.047s,711Pythoncompile/moment/diff passed; separate typecheck not configured. Public helper source unchanged. Standalone IO wrapper passed four executed synthetic controls: exact diagonal32x32 result and rejection of duplicate outputs, changed input identity and incomplete parent coverage. It contains no new spectral algorithm. Exact recipes below.

Accepted projected pilot001 provides512selected inputs/32rows and64independent exact controls. Its conservative selected spectral upper0.42241791322743893 exceeds trace lower0.39683400695966653. ONE small saved-covariance enclosure tests whether exact correlated spectral arithmetic can show a useful selected gap before spending the remaining budget on a complete pass. No new kernels, native full sweep or physical adoption. This partial covariance cannot certify a complete norm.

Fresh staging session85458 terminal0:8.99s outer/8.929239499848336s internal,44777472B outer peak (~42.70MiB),42500096B internal peak.3776pins bind complete accepted parent closure, exact helper/guard/Python, wrapper and executed staging/fixture recipes. Public/root manifests identical.337terminal receipts rehashed/reconciled; new38898.21034712298s/cap41000, historical11357.646588291973s separate. Reserve90s only; worstnew38988.21034712298s leaves2011.7896528770216s and combined50345.85693541495s<57600. No cap increase. Staging/fixtures/localtests/CI/watch/readbacks/model/publication are extra costs, not zero.

Publish and verify exact public bytes before launch. ONE owned guard,120continuous normal-pressure seconds,20minute quiet ceiling,90s runtime deadline,3GiB group/individual/workspace,1.5GiB disk reserve,16MiB console/bounded files, single-thread BLAS/OpenMP, scoped caffeinate. Leave Brave/Docker/OrbStack/unrelated workloads alone. Track exact live session and PIDs through terminal; timeout does not permit restart. Preserve failure evidence; no automatic retry/extension/full pass. Charge complete terminal guard FIRST before saved analyses.

```sh
/usr/bin/caffeinate -dims /opt/homebrew/opt/python@3.13/bin/python3.13 /Users/noahs/Developer/sc-dft-exp/research/macos_native_guard_v2.py spectral 90 /Users/noahs/Developer/sc-dft-exp/research/raw/projected-spectral-pilot-001 /opt/homebrew/Cellar/python@3.13/3.13.12_1/Frameworks/Python.framework/Versions/3.13/bin/python3.13 /Users/noahs/Developer/sc-dft-exp/research/raw/projected-spectral-pilot-001/spectral-run.py /Users/noahs/Developer/sc-dft-exp/research/raw/projected-spectral-pilot-001/run-manifest.json
```

After terminal accounting, check exact receipt/watch/console/context, replay sharp bound from pinned accepted covariance, compare original Gershgorin and trace, persist false-terminal raw readback; separately rerun and check identities/fields before public true-terminal acceptance and standard parent validation. Report all extra costs. A sharp selected improvement is evidence for a later measured-value decision, not a full-pass admission or complete bound. Kernel construction, eta/root/current/other temperatures/1%/coldstart remain open; goal incomplete.

## Executed staging

```python
import json,math,resource,subprocess,sys,time
from pathlib import Path
P=Path('/Users/noahs/Developer/sc-dft-exp');R=P/'research';sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from fetch_public_response_inputs import digest
start=time.perf_counter();source='f1ee59fc283a9778e6f51cf58a41465a0f52a630';ci=json.loads(subprocess.check_output(['gh','run','view','46378457543','--json','headSha,status,conclusion,url'],text=True))
assert ci['headSha']==source and ci['status']=='completed' and ci['conclusion']=='success'
for name in ('symmetric_spectral_enclosure.py','test_symmetric_spectral_enclosure.py','block_frobenius_enclosure.py'):
 assert subprocess.check_output(['git','show',source+':research/'+name],cwd=P)==(R/name).read_bytes()
old=json.loads((R/'joint_projected_pilot001_budget_audit.json').read_text());prior={x['receipt']['path']:x['receipt'] for group in old['records'].values() for x in group}
pilot=json.loads((R/'joint_projected_pilot001_terminal_accounting.json').read_text());prior[pilot['receipt']['path']]=pilot['receipt']
paths=sorted((R/'raw').glob('*/results/*/receipt.json'));assert len(paths)==337 and set(map(str,paths))==set(prior)
for path in paths:assert identity(path)==prior[str(path)]
historical={x['receipt']['path'] for x in old['records']['historical']};before=math.fsum(json.loads(p.read_text())['wall_s'] for p in paths if str(p) not in historical)
assert before==38898.21034712298 and before+90<=41000 and before+90+old['totals_s']['historical']<57600
pm,pr,pins=accepted(R/'joint_projected_pilot001_manifest.json',R/'joint_projected_pilot001_result.json','pilot','joint-projected-pilot-readback.json')
assert pr['independent_persisted_recheck'] is True and pr['independent_persisted_column_checks']==512 and pr['independent_exact_entry_controls']==64
root=R/'raw/projected-spectral-pilot-001';assert not root.exists();root.mkdir()
(root/'spectral-run.py').write_bytes(Path('/tmp/sc-dft-spectral-pilot001-run.py').read_bytes());(root/'staging-recipe.py').write_bytes(Path(__file__).read_bytes());(root/'wrapper-fixture.py').write_bytes(Path('/tmp/sc-dft-spectral-pilot001-wrapper-fixture.py').read_bytes())
extras=[R/'symmetric_spectral_enclosure.py',R/'test_symmetric_spectral_enclosure.py',R/'SYMMETRIC_SPECTRAL_ENCLOSURE001.md',R/'symmetric_spectral_enclosure001_local_checks.json',R/'joint_projected_pilot001_terminal_accounting.json',R/'joint_projected_pilot001_budget_audit.json',R/'joint_projected_pilot001_validation.json',root/'spectral-run.py',root/'staging-recipe.py',root/'wrapper-fixture.py',Path(sys.executable).resolve()]
for p in extras:
 item=identity(p);assert item['path'] not in pins or pins[item['path']]==item;pins[item['path']]=item
m=dict(cwd=str(root),command=[str(Path(sys.executable).resolve()),str(root/'spectral-run.py'),str(root/'run-manifest.json')],files=list(pins.values()),parent_manifest=str(R/'joint_projected_pilot001_manifest.json'),parent_result=str(R/'joint_projected_pilot001_result.json'),parent_result_identity=identity(R/'joint_projected_pilot001_result.json'),guard_seconds=90,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,guard_source_sha256=digest(R/'macos_native_guard_v2.py'),new_native_total_before_s=before,new_native_cap_s=41000,historical_guarded_s=old['totals_s']['historical'],source_commit=source,source_ci=ci,source_gate=json.loads((R/'symmetric_spectral_enclosure001_local_checks.json').read_text()),scope='Saved selected32x32 covariance only; no kernels, complete norm or physical adoption')
m['source_gate']['public_source_ci']=ci
check_pins(m);m['staging_cost']=dict(wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True)
text=json.dumps(m,indent=2)+'\n';(root/'run-manifest.json').write_text(text);(R/'projected_spectral_pilot001_manifest.json').write_text(text)
print(json.dumps(dict(pins=len(pins),staging_cost=m['staging_cost'],command=m['command'],before_s=before,guard_s=90),indent=2))

```

## Guarded IO wrapper

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,require,identity
from fetch_public_response_inputs import digest
from symmetric_spectral_enclosure import spectral_upper
mp=Path(sys.argv[1]).absolute();m=json.loads(mp.read_text());root=Path(m['cwd']);start=time.perf_counter();before=digest(mp)
assert mp.read_bytes()==(root/'run-manifest.json').read_bytes()
assert m['command']==[str(Path(sys.executable).resolve()),str(root/'spectral-run.py'),str(root/'run-manifest.json')]
assert m['guard_seconds']==90 and m['launch_normal_seconds']==120 and m['group_rss_cap_bytes']==3221225472
assert m['source_ci']['status']=='completed' and m['source_ci']['conclusion']=='success' and m['source_ci']['headSha']==m['source_commit']
pins=check_pins(m);rp=Path(m['parent_result']);require(pins,(rp,root/'spectral-run.py',R/'symmetric_spectral_enclosure.py',R/'block_frobenius_enclosure.py',R/'macos_native_guard_v2.py',Path(sys.executable).resolve()))
r=json.loads(rp.read_text());v=r['measured'];assert r['terminal_guard_pass'] is True and r['independent_persisted_recheck'] is True
assert r['independent_persisted_column_checks']==512 and r['independent_exact_entry_controls']==64
assert v['selected_input_columns']==512 and v['projected_rows']==32 and len(v['covariance_intervals'])==32
assert v['full_input_coverage'] is False and r['full_space_norm_certified'] is False and r['physical_response_verified'] is False
assert m['parent_result_identity']==identity(rp) and m['guard_source_sha256']==digest(R/'macos_native_guard_v2.py')
out=root/'spectral-result.json';assert not out.exists()
sharp=spectral_upper(v['covariance_intervals'])
assert sharp['gershgorin_upper']==v['projected_norms']['projected_spectral_square_upper']
result=dict(spectral=sharp,selected_trace_lower=v['projected_norms']['projected_frobenius_square_lower'],parent_result=identity(rp),selected_columns=512,projected_rows=32,full_input_coverage=False,full_space_norm_certified=False,physical_response_verified=False,terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp))
check_pins(m);assert digest(mp)==before
result['run_cost']=dict(wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print('COMPLETE_SAVED_SPECTRAL_PILOT 512 32')

```

## Executed synthetic wrapper fixture

```python
import contextlib,io,json,runpy,sys,tempfile
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import identity
from fetch_public_response_inputs import digest
recipe=Path('/tmp/sc-dft-spectral-pilot001-run.py');checks=0
with tempfile.TemporaryDirectory() as directory:
 root=Path(directory);rp=root/'parent-result.json';script=root/'spectral-run.py';script.write_bytes(recipe.read_bytes());mp=root/'run-manifest.json'
 v=dict(selected_input_columns=512,projected_rows=32,covariance_intervals=[[[float(i==j),float(i==j)] for j in range(32)] for i in range(32)],full_input_coverage=False,projected_norms=dict(projected_spectral_square_upper=1.,projected_frobenius_square_lower=32.))
 r=dict(measured=v,terminal_guard_pass=True,independent_persisted_recheck=True,independent_persisted_column_checks=512,independent_exact_entry_controls=64,full_space_norm_certified=False,physical_response_verified=False);rp.write_text(json.dumps(r))
 files=[rp,script,R/'symmetric_spectral_enclosure.py',R/'block_frobenius_enclosure.py',R/'macos_native_guard_v2.py',Path(sys.executable).resolve()]
 m=dict(cwd=str(root),command=[str(Path(sys.executable).resolve()),str(script),str(mp)],guard_seconds=90,launch_normal_seconds=120,group_rss_cap_bytes=3221225472,source_ci=dict(status='completed',conclusion='success',headSha='fixture'),source_commit='fixture',files=[identity(p) for p in files],parent_result=str(rp),parent_result_identity=identity(rp),guard_source_sha256=digest(R/'macos_native_guard_v2.py'))
 def execute():
  mp.write_text(json.dumps(m));sys.argv=[str(script),str(mp)]
  with contextlib.redirect_stdout(io.StringIO()):runpy.run_path(str(script),run_name='__main__')
 execute();out=root/'spectral-result.json';saved=json.loads(out.read_text());assert saved['spectral']['eigenvalue_upper']==1. and saved['selected_trace_lower']==32. and saved['full_space_norm_certified'] is False;checks+=1
 try:execute();raise RuntimeError('Duplicate output not rejected')
 except AssertionError:checks+=1
 out.unlink();rp.write_text(rp.read_text()+' ')
 try:execute();raise RuntimeError('Changed input not rejected')
 except ValueError:checks+=1
 rp.write_text(json.dumps(r));m['files']=[identity(p) for p in files];m['parent_result_identity']=identity(rp);r['independent_persisted_column_checks']=511;rp.write_text(json.dumps(r));m['files']=[identity(p) for p in files];m['parent_result_identity']=identity(rp)
 try:execute();raise RuntimeError('Partial parent not rejected')
 except AssertionError:checks+=1
 assert not out.exists()
print('WRAPPER_FIXTURE_PASS',checks)

```

## Prospective saved readback

```python
import json,math,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from fetch_public_response_inputs import digest
from symmetric_spectral_enclosure import spectral_upper
start=time.perf_counter();mp=R/'projected_spectral_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);account=json.loads((R/'projected_spectral_pilot001_terminal_accounting.json').read_text());receipt=json.loads((root/'results/spectral/receipt.json').read_text())
assert account['status']=='PASS' and account['receipt']==identity(root/'results/spectral/receipt.json')
assert receipt['status']=='PASS' and receipt['exit']==0 and receipt['error'] is None and receipt['command']==m['command'] and receipt['cwd']==m['cwd']
assert receipt['guard_source_sha256']==m['guard_source_sha256'] and receipt['continuous_deadline_s']==90 and 0<receipt['wall_s']<90
assert all(math.isfinite(receipt[k]) and 0<=receipt[k]<=3221225472 for k in ('max_individual_descendant_rss_bytes','sampled_peak_group_rss_bytes'))
assert json.loads((root/'campaign_launch_watch.json').read_text())['phase']=='completed'
assert (root/'results/spectral/console.log').read_text().splitlines()==['COMPLETE_SAVED_SPECTRAL_PILOT 512 32']
assert mp.read_bytes()==(root/'run-manifest.json').read_bytes();check_pins(m)
pr=json.loads(Path(m['parent_result']).read_text());raw=json.loads((root/'spectral-result.json').read_text());sharp=spectral_upper(pr['measured']['covariance_intervals'])
assert raw['spectral']==sharp and raw['selected_trace_lower']==pr['measured']['projected_norms']['projected_frobenius_square_lower'] and raw['parent_result']==identity(Path(m['parent_result']))
assert raw['selected_columns']==512 and raw['projected_rows']==32 and raw['terminal_guard_pass'] is False and raw['inputs_unchanged'] is True and raw['manifest_sha256']==digest(mp)
assert raw['full_input_coverage'] is False and raw['full_space_norm_certified'] is False and raw['physical_response_verified'] is False
out=root/'spectral-readback.json';assert not out.exists();recipe=root/'readback-recipe.py';assert not recipe.exists();recipe.write_bytes(Path(__file__).read_bytes())
r=dict(measured=raw,terminal_guard_pass=False,inputs_unchanged=True,manifest_sha256=digest(mp),receipt=receipt,outputs={'spectral-result.json':identity(root/'spectral-result.json')},source_ci=m['source_ci'],source_commit=m['source_commit'],readback_recipe=identity(recipe),readback_cost=dict(wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True),full_input_coverage=False,full_space_norm_certified=False,physical_response_verified=False)
out.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))

```

## Prospective separate recheck

```python
import json,resource,sys,time
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from inverse_material_run import check_pins,identity
from fetch_public_response_inputs import digest
from symmetric_spectral_enclosure import spectral_upper
from compact_tile_material import accepted
start=time.perf_counter();mp=R/'projected_spectral_pilot001_manifest.json';m=json.loads(mp.read_text());root=Path(m['cwd']);check_pins(m);rp=root/'spectral-readback.json';raw_id=identity(rp);raw=json.loads(rp.read_text());pr=json.loads(Path(m['parent_result']).read_text());saved=json.loads((root/'spectral-result.json').read_text())
assert saved==raw['measured'] and saved['spectral']==spectral_upper(pr['measured']['covariance_intervals'])
assert raw['terminal_guard_pass'] is False and raw['source_ci']==m['source_ci'] and raw['source_commit']==m['source_commit']
assert raw['outputs']=={'spectral-result.json':identity(root/'spectral-result.json')} and raw['readback_recipe']==identity(Path(raw['readback_recipe']['path']))
assert saved['parent_result']==identity(Path(m['parent_result'])) and saved['selected_trace_lower']==pr['measured']['projected_norms']['projected_frobenius_square_lower']
assert identity(rp)==raw_id
out=R/'projected_spectral_pilot001_result.json';assert not out.exists();recipe=root/'acceptance-recipe.py';assert not recipe.exists();recipe.write_bytes(Path(__file__).read_bytes())
result=dict(raw,terminal_guard_pass=True,readback_sha256=digest(rp),independent_persisted_recheck=True,acceptance_recipe=identity(recipe),acceptance_cost=dict(wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_cost=True))
out.write_text(json.dumps(result,indent=2)+'\n');_,_,pins=accepted(mp,out,'spectral','spectral-readback.json')
print(json.dumps(dict(result=identity(out),accepted_pins=len(pins),spectral=saved['spectral'],trace_lower=saved['selected_trace_lower'],cost=result['acceptance_cost'],full_space_norm_certified=False),indent=2))

```
