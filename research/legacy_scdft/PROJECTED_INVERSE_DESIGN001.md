# Explicit replacement inverse and missing acceptance work001

The old fixed inverse has norm-defect>1.9, so repeating its one-step Euclidean
certificate cannot work. The96-direction low-rank family also has a rigorous
Frobenius obstruction. The full116-direction basis has a qualified positive
Gram but no complete accurate projected operator. Neither more directions nor
the new bitwise pilot establishes an inverse. This design supplies the missing
algebra and data contract before a full pass is considered.

## Operator and candidate

Use the existing declared stored-kernel problem F(g)=g-A phi(g), J=I-AD,
L=AD. Let Z be the exact U*S block basis represented by qualified formed-entry
intervals, H=Z^T Z>0, V=Z^T A, and T=V D Z. Neither U=AQ nor reciprocity is
assumed. The two kernel orientations remain independent. Choose one exact
stored binary64 K and B=I+Z K Z^T. This is the previous alternative family,
now with explicit full-basis and nonlinear requirements; it does not evade the
proved obstruction for its96-direction prefix.

A possible candidate selection is K=(H-T)^-1-H^-1. In exact algebra it gives
Z^T(I-BJ)Z=0. It is a coarse Galerkin correction, not a full inverse. H-T must
be independently proved invertible; it can be nonsymmetric. Replacing H by I
is invalid for this basis. A numerical candidate chosen from interval
midpoints must be frozen as binary64 and independently bounded afterwards;
its rounded entries need not retain the exact Galerkin identity. The existing
Frobenius fit helper has a32-direction domain; do not pass116 into it or widen
its frozen protocol silently. No candidate has been selected for Nb here.

## Complete per-column bounds from the same outputs

For each input column j let a=A[:,j], v=Z^T a, z=Z^T e_j, d=D_j,
s=||a||2² and w=d*v-z. Then, without symmetry or orthogonality assumptions,

    ||B a||2² = s + 2*v^T K v + v^T K^T H K v,
    ||(I-BJ)[:,j]||2²
        = d²*s + 2*d*v^T K w + w^T K^T H K w.

Direct G gives v before D. The complete native column-square summaries give
s with normalization/ordered-sum error. Formed-basis intervals give z and H;
independent occupation-derivative intervals give d. Native point-factor
roundoff/formation and projection-reduction errors must enclose the SAME
exact Z=U*S, not silently treat stored point centers as exact. Consistent
interval evaluation of these identities retains all cross terms. A negative
upper squared norm is a contradiction; zero lower clipping is justified only
by the squared-norm invariant. Do not replace v by an old S^T G whose independent
uncertainty amplification has already been demonstrated.

Summing defect column uppers gives a sufficient q0<=||I-BJ||F. If it fails,
that upper alone proves nothing; first use the basis-family irreducible floor
to avoid futile fitting, then price a sharper norm with a complete remainder.
The global nonlinear bound uses the SAME corrected column uppers:

    K_B <= max_j ell_j * sqrt(upper ||B A[:,j]||2²).

This follows from diagonal derivative differences and a Frobenius bound on
BA diag(delta D), followed by the maximum weighted column bound times||e||2.
No extra ell-weighted kernel sweep is required. The simpler pricing fallback
K_B<=||B||2*C_A uses the separately complete saved-A curvature bound; it is an
explicit conservative inequality, not substitution of the old inverse's K.
In orthonormal basis coordinates, ||B||2=max(1,||I+H^1/2 K H^1/2||2) when
rank(Z)<n. A coarse sufficient bound is1+lambda_max(H)*||K||2. None of these
supplies the missing material K or B norm automatically.

## Remaining proof and cost boundaries

Independently enclose eta=||B F(g0)|| at the SAME state and inverse. The old
Bnew residual norm cannot be transferred. Include native residual evaluation
and candidate-application errors; satisfy self-map and strict-contraction
inequalities with the same norm/radius. The previous0.9588 planning ceiling
used a different inverse's stored residual as a proxy and is not a universal
threshold for every new B. The response radius remains a conditional accuracy
target, not an already proved neighborhood.

A future owner needs both complete orientations, every134807 input column,
point formation and Gram/derivative/thermal/state provenance, exact K identity,
strict interval arithmetic, independent original-column controls and persisted
recheck. Preserve64-wide native arithmetic boundaries via explicit block
composition; no undocumented116-wide call. No full pass, build, cap increase,
coefficient fit or candidate adoption is admitted by this document. First
measure a saved real-column interval prototype, including arithmetic width and
cost, against exact controls. It may fail to improve the norm. Physical current,
4K, grids, reference and public cold start remain separate required gates.

## Prospective exact algebra verification

Eight nonsymmetric3+4-state fixtures use nonorthogonal block bases and arbitrary
nonsymmetric K, plus the exact Galerkin candidate. Compare both formulas to
dense B,A,J at every column; reject the erroneous identity-Gram shortcut.
This verifies finite algebra only, not material estimates or a native build.
Forecast<2s/<40MiB extra saved analysis. Publish/download-byte-verify before run.

```python
import json,sys
from fractions import Fraction as F
from pathlib import Path
R=Path('/Users/noahs/Developer/sc-dft-exp/research');sys.path.insert(0,str(R))
from block_frobenius_algebra import mm,transpose,add,scale,eye,inverse,diagonal,squared_frobenius
checks=0;bad_gram_detected=0
for seed in range(1,9):
 n,left,rank=7,3,4
 A=[[F(((i+seed)*(j+3))%13-6,71) if (i<left)!=(j<left) else F(0) for j in range(n)] for i in range(n)]
 Z=[[F(0) for k in range(rank)] for i in range(n)]
 for i in range(n):
  offset=0 if i<left else 2;local=i if i<left else i-left
  Z[i][offset]=F(local+1,3);Z[i][offset+1]=F((local+seed)%3-1,5)
 H=mm(transpose(Z),Z);inverse(H)
 D=[F(i+seed+1,i+seed+5) for i in range(n)];L=mm(A,diagonal(D));V=mm(transpose(Z),A);T=mm(mm(transpose(Z),L),Z)
 K=[[F((i*5+j+seed)%9-4,23) for j in range(rank)] for i in range(rank)]
 for candidate in (K,add(inverse(add(H,scale(T,-1))),scale(inverse(H),-1))):
  B=add(eye(n),mm(mm(Z,candidate),transpose(Z)));BA=mm(B,A);E=add(eye(n),scale(mm(B,add(eye(n),scale(L,-1))),-1))
  for j in range(n):
   a=[row[j] for row in A];v=[[row[j]] for row in V];z=[[row[j]] for row in transpose(Z)];w=add(scale(v,D[j]),scale(z,-1));s=sum(x*x for x in a)
   ba=s+2*mm(mm(transpose(v),candidate),v)[0][0]+mm(mm(mm(mm(transpose(v),transpose(candidate)),H),candidate),v)[0][0]
   defect=D[j]**2*s+2*D[j]*mm(mm(transpose(v),candidate),w)[0][0]+mm(mm(mm(mm(transpose(w),transpose(candidate)),H),candidate),w)[0][0]
   assert ba==sum(row[j]**2 for row in BA) and defect==sum(row[j]**2 for row in E);checks+=2
  if candidate!=K:assert mm(mm(transpose(Z),E),Z)==[[F(0) for _ in range(rank)] for _ in range(rank)]
 wrong=add(inverse(add(eye(rank),scale(T,-1))),scale(eye(rank),-1));Bwrong=add(eye(n),mm(mm(Z,wrong),transpose(Z)));Ewrong=add(eye(n),scale(mm(Bwrong,add(eye(n),scale(L,-1))),-1));assert any(x for row in mm(mm(transpose(Z),Ewrong),Z) for x in row);bad_gram_detected+=1
out=R/'projected_inverse_design001_validation.json';assert not out.exists();x=dict(exact_nonsymmetric_unequal_side_fixtures=8,per_column_norm_identities=checks,nonorthogonal_Galerkin_identities=8,incorrect_identity_Gram_rejected=bad_gram_detected,material_inverse_qualified=False,full_space_norm_certified=False,new_native_kernel_calls=0);out.write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(x))
```
