"""Saved-data pilot recipe: explicit executable and successful source-CI run arguments.

Caller verifies CI/compile provenance before execution; no kernels or guard.
"""
import json, resource, sys, time
from fractions import Fraction as F
from pathlib import Path
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R))
from interval_tile_transport import product,projected_squares
from compact_tile_material import accepted
from inverse_material_run import identity,check_pins
from block_factor_readback import vector
from block_frobenius_enclosure import add,multiply,interval,outward,projected_square,sqrt_upper
start=time.perf_counter();out=R/'interval_transport_defect_pilot001_result.json';assert not out.exists()
names=['all_rounding_N001_result.json','fresh_projection_enclosure001_result.json','normalized_h001_result.json','normalized_g_raw001_result.json','joint_projection_enclosure001_result.json','occupation_derivative_input001_result.json']
exe=Path(sys.argv[1]).resolve();source_ci_run=sys.argv[2];assert source_ci_run.isdigit()
source_names=['interval_tile_product.c','interval_tile_transport.py','interval_transport_pilot_recipe001.py']
ids=[identity(R/'corrected_defect_column001_result.json'),identity(exe),*[identity(R/name) for name in source_names],*[identity(R/name) for name in names]];data=[json.loads((R/name).read_text()) for name in names]
ns,p,h,g,raw,deriv=data
pins={}
for stem,label,readback in [('temperature_block_resolvent001','resolvent','block-resolvent-readback.json'),('joint_projection001','projection','joint-projection-readback.json'),('original_u_gram002','gram','original-u-gram-readback.json')]:
 m,r,pp=accepted(R/(stem+'_manifest.json'),R/(stem+'_result.json'),label,readback)
 for path,item in pp.items():
  assert path not in pins or pins[path]==item
  pins[path]=item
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
native_products=[]
def mm(a,b):
 aa=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in a]
 bb=[[[outward(lo,False),outward(hi,True)] for lo,hi in row] for row in b]
 result=product(exe,aa,bb,timeout_s=30)
 probes={(0,0),(len(a)//2,len(b[0])//2),(len(a)-1,len(b[0])-1)}
 for i,j in probes:
  exact=sum_pair([multiply(interval(aa[i][k]),interval(bb[k][j])) for k in range(len(b))])
  assert F(result[i][j][0])<=exact[0]<=exact[1]<=F(result[i][j][1])
 native_products.append(dict(shape=[len(a),len(b),len(b[0])],exact_endpoint_controls=len(probes)))
 return [[interval(pair) for pair in row] for row in result]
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
 raw_columns=[];gd=[[] for _ in range(rank)]
 for j in range(width):
  for i in range(rank):
   pair=multiply(G[i][j],D[j]) if side else (F(0),F(0))
   gd[i].append([outward(pair[0],False),outward(pair[1],True)])
  rr=multiply(interval(raw['column_square_intervals'][j]),multiply(D[j],D[j])) if side else (F(0),F(0))
  raw_columns.append([outward(rr[0],False),outward(rr[1],True)])
 block=projected_squares(exe,raw_columns,L,gd,K,timeout_s=30)
 for j in (0,31,63):
  oracle=projected_square(raw_columns[j],[[row[j]] for row in L],[[row[j]] for row in gd],K,[[1.,1.]])
  assert max(oracle[0],block[j][0])<=min(oracle[1],block[j][1])
 squares.append(block)
combined=[]
for a,b in zip(*squares):
 lo,hi=add(interval(a),interval(b));assert hi>=0
 combined.append([outward(max(F(0),lo),False),outward(hi,True)])
check_pins(dict(files=list(pins.values())+ids))
reference=json.loads((R/'corrected_defect_column001_result.json').read_text())
assert reference['input_columns']==width and reference['complete_output_states']==n
assert all(max(a[0],b[0])<=min(a[1],b[1]) for a,b in zip(combined,reference['column_square_intervals']))
report=dict(source_ci_run=source_ci_run,native_products=native_products,
 exact_existing_pilot_intervals_overlap_all_columns=True,
 existing_pilot_frobenius_upper=reference['restricted_defect_frobenius_upper'],
 target='Complete-output corrected defect E=I-Bnew*(I-A*D), first64 LEFT input columns',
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
