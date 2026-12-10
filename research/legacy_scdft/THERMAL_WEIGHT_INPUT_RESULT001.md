# All saved2K thermal weights enclosed

Applied thermal_weight_enclosure to all134807 retained matched2K states,
beta78943.75620101669. Every stored-input mathematical thermal weight received
outward endpoints; no zero intervals. Maximum absolute width upper
6.938893903907228e-18, maximum relative width upper2.2202556226126356e-16.
These are interval WIDTHS, not measured native errors or total physical error.

3570 accepted input identities rechecked. Weight intervals are interleaved
low/high native little-endian binary64,2156912bytes, SHA256
db2536171101a9136db9977ade85da6300e9969a37dda74901fb575ac0e6a453.
Actual scan14.097497584298253s/37830656B (~36.08MiB); no new native kernels.
Guarded native total unchanged35917.76106216558s/cap36500. Tests, scans and
publication remain additional project cost. No source artifacts overwritten.

The native program does not yet emit its weights. This scan therefore does NOT
measure native-libm weight errors. It establishes inexpensive mathematical
reference intervals for a future native-weight comparison or explicitly bounded
weight-input path. A_ij also uses OUTPUT Z_i and INPUT w_j, so the scalar
same-state normalizer cannot be substituted indiscriminately. Kernel evaluation,
D/CD/H/raw/M formation, complete orientations, root transport and physical
current/grid/reference/cold-start gates remain open. Goal incomplete.

Source08d0b0ccb7ca8e763cc0c75c919044675ea757e3; local913testsPASS185.281s,
652Pythoncompiled/moment/diffPASS, no separate typecheck. Exact sourceCI
46321017772 is pending at publication; do not treat this as a green-source
native-study admission or adopt material response. Derived binary intervals
remain local with hash/recipe public; original source-input rights unresolved.

Reproduce from repository root using the following Python recipe. Output and
fresh raw root must be absent; use fresh names for replay, preserving this
published result. This requires the locally retained accepted input chain and
is not a public cold-start claim.

```python
import array,json,resource,sys,time
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'research'))
from compact_tile_material import accepted
from block_factor_readback import vector
from inverse_material_run import identity,check_pins
from thermal_weight_enclosure import weight_interval
from block_frobenius_enclosure import outward
R=Path.cwd()/'research';start=time.perf_counter();out=R/'thermal_weight_input001_result.json'
assert not out.exists()
m,r,pins=accepted(R/'native_cross_pilot001_manifest.json',R/'native_cross_pilot001_result.json','material','native-cross-pilot-readback.json')
assert m['counts']==[66867,67940] and m['temperature_kelvin']==2 and r['inputs_unchanged'] is True
statepath=Path(m['statepath']);assert pins[str(statepath)]==identity(statepath)
n=sum(m['counts']);state=vector(statepath,5*n)
root=R/'raw/thermal-weight-enclosure-001';assert not root.exists();root.mkdir()
bounds=array.array('d');maximum_width=F(0);maximum_relative=F(0);widest=0;zeros=0
for j in range(n):
 lo,hi=weight_interval(state[n+j],state[2*n+j],m['beta']);bounds.extend((lo,hi))
 width=F(hi)-F(lo)
 if width>maximum_width:maximum_width=width;widest=j+1
 if hi>0:maximum_relative=max(maximum_relative,width/F(hi))
 else:zeros+=1
with (root/'weight-intervals.bin').open('xb') as stream:bounds.tofile(stream)
check_pins(dict(files=list(pins.values())))
result=dict(temperature_kelvin=2,states=n,beta=m['beta'],all_thermal_weights_enclosed=n,
 target='exact thermal quadrature weights of stored xi/dk/beta; not native libm weights',
 maximum_interval_width_upper=outward(maximum_width,True),widest_state_one_based=widest,
 maximum_relative_interval_width_upper=outward(maximum_relative,True),zero_weight_intervals=zeros,
 input_state=identity(statepath),output=identity(root/'weight-intervals.bin'),
 source=identity(R/'thermal_weight_enclosure.py'),checked_input_identities=len(pins),
 format='native-endian binary64 interleaved lower/upper, original state order; arm64 little-endian',
 native_weight_error_measured=False,kernel_error_enclosed=False,physical_response_verified=False,
 wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
 new_native_kernel_calls=0,guarded_native_total_unchanged=True)
out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result,indent=2))
```
