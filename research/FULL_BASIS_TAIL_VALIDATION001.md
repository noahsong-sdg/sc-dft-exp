# Persisted all-column tail replay and prefix112 proof001

Repeat the public exact all-column radius-transport recipe in a separate
process and require every noncost field identical, including all40exact control
checks. This is a persisted repeat of the same algorithm, not a separately
implemented full contraction. Recompute the stronger112direction family floor
from the first8 well-bounded new directions on each side and the previously
qualified96prefix. Q is upper triangular, so that112span equals the original
first56directions on each side. Its principal Gram inherits the qualified a.
Derive the last4direction threshold for full116 exclusion, without substituting
the extremely loose saved-G upper for actual projected energy. Full116 remains
inconclusive; neither a large upper nor a Frobenius floor proves operator-norm
failure. Forecast<35s/<128MiB additional saved work; no nativecalls/cap changes.
Publish/download-byte-verify exact recipe before execution.

```python
import json,sys,time,resource
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');start=time.perf_counter()
primary=json.loads((R/'full_basis_tail001_result.json').read_text());recipe=(R/'FULL_BASIS_TAIL_ADMISSION001.md').read_text().split('```python\n')[1].split('```')[0]
# Repeat every column and its radius transport; retain the original output.
code=recipe.split('out.write_text(')[0].replace('assert not out.exists()','assert out.exists()')
namespace={};exec(compile(code,'public-tail-bound-persisted-replay','exec'),namespace)
replayed=namespace['result']
for key,value in primary.items():
 if key!='cost':assert replayed[key]==value,key
x=json.loads((R/'full_basis_gate001_result.json').read_text());a=F(x['common_transformed_Gram_lower']);raw=F(x['complete_raw_L_square_interval'][0]);prefix=F(x['prefix96_projected_energy_upper'])
first16=sum((F(value) for block in primary['blocks'] for value in block['tail_direction_energy_uppers'][:8]),F(0));floor112=max(F(0),raw-(prefix+first16)/a);threshold4=a*(raw-1)-prefix-first16
from inverse_material_run import identity
from block_frobenius_enclosure import outward
result=dict(parent=identity(R/'full_basis_tail001_result.json'),same_full_algorithm_persisted_replay=True,all_noncost_fields_match=True,complete_column_rechecks=134807,exact_original_G_controls_repeated=40,additional16_direction_energy_upper=outward(first16,True),prefix112_family_squared_Frobenius_lower=outward(floor112,False),prefix112_Frobenius_certificate_excluded=floor112>=1,remaining_uncertain_directions=4,strict_last4_energy_upper_threshold_for_full116_exclusion=outward(threshold4,False),full116_Frobenius_certificate_excluded=False,operator_norm_failure_proved=False,physical_response_verified=False,new_native_calls=0,cost=dict(wall_s=time.perf_counter()-start,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,additional_unguarded_saved_analysis=True))
p=R/'full_basis_tail001_validation.json';assert not p.exists();p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
```
