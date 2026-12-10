# Joint corrected-column algebra001

## Owning fixed preconditioner

Traced compact_defect_state.actions: stored compact Q/U/W and stored diagonal
D0 define B0=I+U W0 Q^T D0. This is an explicit finite matrix, not an assumption
that the stored W0 exactly inverts a small system or U=AQ. block_resolvent.f90
then applies block T_s=I+U_s W_s C_s D0_s, using frozen stored C and W_s.
Define Bnew=T B0 exactly with those stored factors. Approximate formation of C
is allowed in defining this chosen preconditioner; it must NOT be mistaken for
an exact representation of an older projection. Actual numerical application
errors still require enclosure when bounding eta, q0 or K.

The earlier corrected-defect formula depends on how historical C was formed.
Using fresh contractions with the explicit B0/T definition avoids adopting that
formation identity: it measures the operator we actually need. It also makes
D0, defining the fixed preconditioner, distinct from mathematical D=phi'(g0),
which enters J=I-A D. Confusing them would omit the derivative evaluation error.
This is an analysis route, not a replacement production implementation.

## Exact identities

Let V=W0 Q^T D0, P=V A (fresh contraction), and for each output block s let

    H_s=C_s D0_s A_s,:
    N_s=I+W_s C_s D0_s U_s
    L_s=W_s H_s+N_s P.

Since T_s U_s=U_s N_s, the exact preconditioned columns are

    (Bnew A)_s,: = A_s,: + U_s L_s.

Let Cembed_s D0 denote C_s D0_s embedded into the corresponding input block,
with exact zeros in other input columns. The corrected defect has block rows

    (I-Bnew J)_s,: = A_s,: D + U_s Z_s,
    Z_s=L_s D-W_s Cembed_s D0-N_s V.

This follows directly from I-Bnew+Bnew A D. It needs no inverse identity and no
reuse of old P as H or fresh P. D0 and D need not be equal. Both sides of A must
have complete output coverage for every adopted input column.

For a particular column j, raw_sj=||A_s,j||2²,
G_s,j=U_s^T A_s,j and Gram_s=U_s^T U_s give

    ||(Bnew A)_s,j||2²
      = raw_sj + 2 L_s,j^T G_s,j + L_s,j^T Gram_s L_s,j.

Sum the two output-block squared intervals to enclose the full column norm.
The analogous defect column uses D_j A_s,j and Z_s,j. Summing those corrected
defect column squares gives a Frobenius sufficient q0 bound; the projected
improvement may be applied only with its separately qualified projections.
Apply column_curvature_bound to the complete BnewA column-square uppers and
all ell_j to obtain a nonlinear K bound. Signed terms must retain interval
arithmetic; cancellation or negative lower endpoints cannot justify dropping
input uncertainty. No full-space Nb bound is established here.

## Exact independent fixture and implementation split

joint_column_algebra001_result.json records exact Fraction arithmetic checks
against directly formed dense BnewA and I-BnewJ, plus10 signed column-norm
identities. Unequal block sizes2/3, rank2, asymmetric cross A, signed factors,
D0!=D and deliberately arbitrary noninverse W factors test the relevant
boundaries. This supports the algebra; it is not material provenance, a floating
summation enclosure or proof of physical normalization. Measured fixture cost
0.0014784159138798714s/17629184B; serialization/publication extra,0native kernels.

Next reviewable implementation slice: stream raw per-column A squares, G,
H_s and fresh Q^T D0 A from the SAME kernel tiles; apply frozen W0 afterwards
with explicit roundoff bounds to form P. Preserve first64 kernel controls in
full mode. Qualify actual native weights/kernel/normalization and true-D errors,
strict arithmetic and interval transport before any native material admission.
Existing H/G cover only the pilot subset; old complete P is not automatically
fresh mathematical P. Only needed scalar arrays and rank-by-state contractions
are retained, never the dense full operator. Price the added contraction first.
No native budget extension, full pass, root or physical prediction admitted.

## Exact fixture recipe

```python
import json,time,resource
from fractions import Fraction as F
from pathlib import Path
start=time.perf_counter()
def mat(rows):return [[F(x) for x in row] for row in rows]
def tr(a):return list(map(list,zip(*a)))
def mul(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def add(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(a,c):return [[x*c for x in row] for row in a]
def eye(n):return mat([[int(i==j) for j in range(n)] for i in range(n)])
def diag(v):return [[x if i==j else F(0) for j in range(len(v))] for i,x in enumerate(v)]
u=mat([[1,2],[-2,1],[3,-1],[1,1],[-1,4]])
q=mat([[2,-1],[1,3],[-1,2],[4,1],[2,2]])
c=mat([[1,-2,3,1,2],[2,1,-1,4,-3]])
a=mat([[0,0,2,-1,3],[0,0,1,4,-2],[3,2,0,0,0],[-1,1,0,0,0],[2,-3,0,0,0]])
d0=[F(x,11) for x in (1,2,3,4,5)];d=[F(x,13) for x in (5,4,3,2,1)]
w0=scale(mat([[2,1],[-1,3]]),F(1,7))
ws=[scale(mat([[2,-1],[3,1]]),F(1,5)),scale(mat([[1,2],[-2,3]]),F(1,9))]
v=mul(mul(w0,tr(q)),diag(d0));p=mul(v,a)
b0=add(eye(5),mul(u,v));t=eye(5);counts=(2,3);first=0
for count,w in zip(counts,ws):
 us=u[first:first+count];cs=[row[first:first+count] for row in c]
 block=mul(mul(mul(us,w),cs),diag(d0[first:first+count]))
 for i in range(count):
  for j in range(count):t[first+i][first+j]+=block[i][j]
 first+=count
b=mul(t,b0);ba=mul(b,a);enew=add(eye(5),scale(mul(b,add(eye(5),scale(mul(a,diag(d)),-1))),-1))
first=0;columns_checked=0
for count,w in zip(counts,ws):
 us=u[first:first+count];cs=[row[first:first+count] for row in c];ds=diag(d0[first:first+count])
 h=mul(mul(cs,ds),a[first:first+count]);n=add(eye(2),mul(mul(mul(w,cs),ds),us))
 l=add(mul(w,h),mul(n,p));pred=add(a[first:first+count],mul(us,l))
 assert pred==ba[first:first+count]
 # I-B contributes a local block C term and a global V term.
 cembed=[[F(0)]*5 for _ in range(2)]
 for i in range(2):
  for j in range(count):cembed[i][first+j]=cs[i][j]*d0[first+j]
 low=add(mul(l,diag(d)),scale(add(mul(w,cembed),mul(n,v)),-1))
 defect=add(mul(a[first:first+count],diag(d)),mul(us,low))
 assert defect==enew[first:first+count]
 gram=mul(tr(us),us);g=mul(tr(us),a[first:first+count])
 for j in range(5):
  raw=sum(row[j]**2 for row in a[first:first+count]);lj=[row[j] for row in l]
  signed=raw+2*sum(lj[k]*g[k][j] for k in range(2))+sum(lj[k]*gram[k][z]*lj[z] for k in range(2) for z in range(2))
  assert signed==sum(row[j]**2 for row in ba[first:first+count]);columns_checked+=1
 first+=count
report=dict(scope='Exact rational asymmetric two-block fixture only; no Nb operator certificate',
 blocks=2,states=5,rank=2,block_column_norm_identities=columns_checked,
 direct_BnewA_identity_pass=True,direct_corrected_defect_identity_pass=True,
 D0_differs_from_D=True,no_inverse_or_U_equals_AQ_assumed=True,
 full_space_material_norm_certified=False,physical_response_verified=False,
 wall_s=time.perf_counter()-start,process_peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,new_native_kernel_calls=0)
out=Path('/Users/noahs/Developer/sc-dft-exp/research/joint_column_algebra001_result.json');assert not out.exists()
out.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
```
