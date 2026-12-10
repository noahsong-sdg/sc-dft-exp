# Corrected pilot defect result001

First64LEFTinput columns of E=I-Bnew*(I-A*D) are enclosed across both output
blocks (134807states). Their squared-norm sum gives restricted Frobenius upper
0.10630665663911741; maximum individual column norm upper0.03455144508533463.
This supplies an operator-norm upper ONLY for E restricted to those64inputs,
not full q0, a contraction/root certificate or physical accuracy. Unseen columns
can dominate; no sample extrapolation is adopted.

## Execution path and mathematical target

Use explicit chosen Bnew=T B0 from JOINT_COLUMN_ALGEBRA001.md, not a guessed
inverse identity or historical C-formation identity. With V=W0 Q^T D0,
P=V A, H_s=C_s D0_s A_s and N_s=I+W_s C_s D0_s U_s,

    L_s=W_s H_s+N_s P
    Z_s=L_s D-W_s Cembed_s D0-N_s V
    E_s=A_s D+U_s Z_s.

Here D is the independently enclosed mathematical derivative from
occupation_derivative_input001_result.json; D0 remains the EXACT chosen stored
preconditioner diagonal. All134807D0 entries in the resolvent diagonal exactly
match the compact-state D0, and the derivative report binds that same state.
For first64LEFTinputs A_LEFT=H_LEFT=G_LEFT=0. Therefore the Cembed subtraction
is present only on LEFToutputs, but N_s V is subtracted on BOTH output blocks.
Omitting the same-side term or confusing D with D0 changes the target operator.

V and Cembed D0 are exact rational products of stored factors; Q is read only
for selected rows without loading another full basis. Exact interval products
transport N/P/H/D, then the existing projected_square oracle evaluates
raw*D²+2 Z^T(G*D)+Z^T Gram Z. Each block retains signed interval cancellation.
Only the combined per-column lower endpoint is intersected with nonnegativity.
The identity is independently checked by the earlier exact unequal-block/rank2
fixture with arbitrary noninverse W and D!=D0, not inferred from a small residual.

Signed squared sums: LEFT[-9.773945833617858e-15,9.773945879263767e-15],
RIGHT[0.01130091968700726,0.01130110524577743]. The tiny negative LEFTlower is
interval dependency, not an actual negative norm; neither signed block was
silently dropped. This explicitly fixes the old nearest-conditional/cross-only
proof gap for the selected columns through fresh P and both all-rounding Ns.
Historical reports remain unchanged; this is a new mathematical target/proof.

## Evidence, verification and cost

3634merged accepted parent pins checked before/after. All six component reports
and their input/source identities checked; counts/coverage/thermal error and
A-formation error lists agree. All-rounding N keeps its strict-sequence model;
exact stored kernel/Z/xi/gap/beta remain targets. No kernel construction error
or physical input/functional uncertainty is supplied by these intervals.

9focused tests PASS (6signednorm,3derivative);64persisted signed column sums and
exact squared Frobenius endpoint check PASS. Python/Fortran source diff from
2cbec9c is empty; its971test fullgate173.508s/684compile/moment applies. Source
CI46335211219SUCCESS; saved derivative-result CI still running during analysis.
No new executable library/solver source introduced. git diff --check PASS.

Saved-data analysis30.88622700003907s, peak70713344B (~67.44MiB), zero new native
calls. Checks/publication/model work extra. Guarded native35992.47109883124s/
cap36500 unchanged;507.528901sheadroom. No owned heavy study/watcher, cap increase,
Brave/Docker/OrbStack action or complete-pass admission.

Next gate: review a complete joint producer retaining the first64kernelcontrols
and emitting complete H/G/freshrawP/column squares in ONEkernel sweep. Current
507.53snativeheadroom does not cover even the old801.99sCPU-only proxy; joint
summary overhead was measured at1.5034× on saved tiles, and build/readback/wall
uncertainty is additional. No full run fits the current demonstrated budget.
Any extension must be prospective, scientifically justified, bounded and public;
source/CI/control/readback qualification and complete cost accounting precede
launch. Full q0/K/eta, physical current/reference/4K/grids/1%/coldstart remain open.

## Exact saved-data recipe

```python
import json, resource, sys, time
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from block_frobenius_enclosure import add,multiply,interval,outward,projected_square,sqrt_upper
from column_curvature_bound import column_lipschitz_upper
start=time.perf_counter();out=R/'corrected_defect_column001_result.json';assert not out.exists()
names=['all_rounding_N001_result.json','fresh_projection_enclosure001_result.json','normalized_h001_result.json','normalized_g_raw001_result.json','joint_projection_enclosure001_result.json','occupation_derivative_input001_result.json']
ids=[identity(R/name) for name in names];data=[json.loads((R/name).read_text()) for name in names]
ns,p,h,g,raw,deriv=data
pins={}
for stem,label,readback in [('temperature_block_resolvent001','resolvent','block-resolvent-readback.json'),('joint_projection001','projection','joint-projection-readback.json'),('original_u_gram002','gram','original-u-gram-readback.json')]:
 m,r,pp=accepted(R/(stem+'_manifest.json'),R/(stem+'_result.json'),label,readback);pins.update(pp)
 if label=='resolvent': rm=m
 if label=='gram': grams=r['measured']['blocks']
for d in data:
 for key in ('inputs','sources','archived_source_evidence'):
  for item in d.get(key,[]):assert identity(Path(item['path']))==item
rank=58;width=64
assert p['rows']==h['rows']==raw['rows']==g['g_rows']==rank
assert p['columns']==h['columns']==raw['columns']==g['g_columns']==width
assert h['actual_native_weight_relative_error_upper']==g['actual_native_weight_relative_error_upper']==raw['actual_native_weight_relative_error_upper']
assert h['A_formation_errors_by_left_input']==g['A_formation_errors_by_left_input']==raw['A_formation_errors_by_left_input']
assert deriv['counts']==rm['counts']==[66867,67940]
assert identity(Path(deriv['payload']['path']))==deriv['payload']
D=[interval(pair) for pair in deriv['first64_LEFT_derivative_intervals']]
def mat(flat,rows,cols):
 assert len(flat)==rows*cols
 return [[interval(flat[j*rows+i]) for j in range(cols)] for i in range(rows)]
def mm(a,b):
 return [[sum_pair([multiply(x,b[k][j]) for k,x in enumerate(row)]) for j in range(len(b[0]))] for row in a]
def sum_pair(items):
 result=(F(0),F(0))
 for item in items:result=add(result,item)
 return result
P=mat(p['fresh_P_intervals_fortran_order'],rank,width);H=mat(h['h_intervals_fortran_order'],rank,width)
G=mat(g['g_intervals_fortran_order'],rank,width)
root=Path(rm['cwd']);squares=[]
from stream_inverse_action import column
n=sum(rm['counts']);compact=Path(rm['upath']).parent
qpath=compact/'compact-q.bin';w0path=compact/'compact-w.bin';statepath=compact/'compact-state.bin'
for path in (qpath,w0path,statepath,Path(rm['cpath']),Path(rm['diagonal_path'])):
 assert pins[str(path)]==identity(path)
state=vector(statepath,5*n);d0=vector(Path(rm['diagonal_path']),n)
assert list(d0)==list(state[4*n:5*n])
assert deriv['inputs'][0]==identity(statepath)
qd=[]
with qpath.open('rb') as stream:
 for k in range(rank):
  stream.seek(8*k*n);values=column(stream,width)
  qd.append([(F(values[j])*F(d0[j]),)*2 for j in range(width)])
w0=vector(w0path,rank*rank)
W0=[[(F(w0[j*rank+i]),)*2 for j in range(rank)] for i in range(rank)]
V=mm(W0,qd)
with Path(rm['cpath']).open('rb') as stream:cc=column(stream,rank*width)
CD=[[(F(cc[j*rank+i])*F(d0[j]),)*2 for j in range(width)] for i in range(rank)]

for side in range(2):
 N=mat(ns['blocks'][side]['N_intervals_fortran_order'],rank,rank);L=mm(N,P)
 if side==1:
  w=vector(root/'block-2-inverse.bin',rank*rank)
  W=[[(F(w[j*rank+i]),)*2 for j in range(rank)] for i in range(rank)]
  WH=mm(W,H);L=[[add(x,y) for x,y in zip(a,b)] for a,b in zip(L,WH)]
 # Z_s=L_s*D-W_s*Cembed_s*D0-N_s*V, retaining D!=D0.
 NV=mm(N,V)
 Z=[[add(multiply(L[i][j],D[j]),(-NV[i][j][1],-NV[i][j][0])) for j in range(width)] for i in range(rank)]
 if side==0:
  w=vector(root/'block-1-inverse.bin',rank*rank)
  W=[[(F(w[j*rank+i]),)*2 for j in range(rank)] for i in range(rank)]
  WCD=mm(W,CD)
  Z=[[add(a,(-b[1],-b[0])) for a,b in zip(za,wb)] for za,wb in zip(Z,WCD)]
 L=Z
 # Outward endpoint conversion before the existing independently tested norm oracle.
 L=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in L]
 gram=grams[side]['gram_intervals_fortran_order'];K=[[gram[j*rank+i] for j in range(rank)] for i in range(rank)]
 block=[]
 for j in range(width):
    # Raw D*A and projection U^T*(D*A), with the same mathematical D interval.
  gg=[]
  for i in range(rank):
   pair=multiply(G[i][j],D[j]) if side else (F(0),F(0))
   gg.append([[outward(pair[0],False),outward(pair[1],True)]])
  rr=multiply(interval(raw['column_square_intervals'][j]),multiply(D[j],D[j])) if side else (F(0),F(0))
  block.append(projected_square([outward(rr[0],False),outward(rr[1],True)],[[row[j]] for row in L],gg,K,[[1.,1.]]))
 squares.append(block)
combined=[]
for a,b in zip(*squares):
 lo,hi=add(interval(a),interval(b));assert hi>=0
 combined.append([outward(max(F(0),lo),False),outward(hi,True)])
check_pins(dict(files=list(pins.values())+ids))
report=dict(target='Complete-output corrected defect E=I-Bnew*(I-A*D), first64 LEFT input columns',
 input_columns=64,complete_output_states=sum(rm['counts']),block_square_intervals=squares,column_square_intervals=combined,
 restricted_defect_frobenius_upper=sqrt_upper(outward(sum(F(x[1]) for x in combined),True)),
 maximum_column_norm_upper=max(sqrt_upper(x[1]) for x in combined),
 formula='E_s=A_s*D+U_s*(L_s*D-W_s*Cembed_s*D0-N_s*V); V=W0*Q^T*D0',
 mathematical_D_interval_included=True,stored_D0_not_assumed_equal_D=True,
 nonnegative_lower_intersected_only_after_signed_sum=True,inputs=ids,checked_parent_pins=len(pins),
 full_input_coverage=False,full_space_norm_certified=False,nonlinear_operator_K_certified=False,
 kernel_construction_error_enclosed=False,conditioned_equilibrium_verified=False,physical_response_verified=False,
 wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,new_native_kernel_calls=0)
out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ('inputs','block_square_intervals','column_square_intervals','selected_input_curvature_upper')},indent=2))
```
