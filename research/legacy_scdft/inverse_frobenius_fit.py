"""Exact small-moment fit for B=I+Z K Z^T; not a material certificate.

Caller must establish H=Z^T Z, T=Z^T A D Z, C=(Z^T A D)(Z^T A D)^T
and R=||A D||F^2. Exact arithmetic here does not qualify supplied moments.
Material interval midpoints may select a candidate, but require a separate
outward evaluation of that fixed candidate with the full input enclosures.
"""
from fractions import Fraction as F


def transpose(a):
    return [list(row) for row in zip(*a)]


def product(a,b):
    return [[sum((x*y for x,y in zip(row,col)),F(0))
             for col in zip(*b)] for row in a]


def _matrix(a,n):
    if len(a)!=n or any(len(row)!=n for row in a):
        raise ValueError('Matching square moment matrices required')
    if any(isinstance(x,bool) or not isinstance(x,(int,float,F)) for row in a for x in row):
        raise ValueError('Finite real moment entries required')
    try:return [[F(x) for x in row] for row in a]
    except (ValueError,OverflowError) as error:
        raise ValueError('Finite real moment entries required') from error


def _solve_spd(a,b):
    """Exact elimination; positive pivots enforce the fit's uniqueness domain."""
    if a!=transpose(a):raise ValueError('Symmetric positive-definite moments required')
    a=[row[:] for row in a];b=[row[:] for row in b];n=len(a)
    for k in range(n):
        if a[k][k]<=0:raise ValueError('Positive-definite moment matrices required')
        for i in range(k+1,n):
            ratio=a[i][k]/a[k][k]
            for j in range(k+1,n):a[i][j]-=ratio*a[k][j]
            for j in range(n):b[i][j]-=ratio*b[k][j]
    x=[[F(0) for _ in range(n)] for _ in range(n)]
    for i in range(n-1,-1,-1):
        for j in range(n):
            x[i][j]=(b[i][j]-sum((a[i][k]*x[k][j] for k in range(i+1,n)),F(0)))/a[i][i]
    return x


def fit(raw_square,gram,projected_square,projected_action):
    """Unique Frobenius minimizer in the declared family for exact moments.

    W=Z^T(AD-I), S=WW^T=C-T-T^T+H, N=W(AD)^T Z=C-T^T.
    Minimize R+2 tr(K N)+tr(H K S K^T); H K S=-N^T.
    H and S must both be positive definite. No pseudoinverse or regularization
    is silently substituted when the chosen fit is nonunique.
    """
    n=len(gram)
    if not 1<=n<=32:raise ValueError('One to32 selected directions required')
    h,c,t=(_matrix(a,n) for a in (gram,projected_square,projected_action))
    if c!=transpose(c):raise ValueError('Symmetric projected square required')
    if isinstance(raw_square,bool) or not isinstance(raw_square,(int,float,F)):
        raise ValueError('Nonnegative finite raw square required')
    try:r=F(raw_square)
    except (ValueError,OverflowError) as error:
        raise ValueError('Nonnegative finite raw square required') from error
    if r<0:raise ValueError('Nonnegative finite raw square required')
    s=[[c[i][j]-t[i][j]-t[j][i]+h[i][j] for j in range(n)] for i in range(n)]
    normal=[[c[i][j]-t[i][j] for j in range(n)] for i in range(n)]
    x=_solve_spd(h,normal)
    k=[[-v for v in row] for row in transpose(_solve_spd(s,transpose(x)))]
    # At the normal-equation solution the quadratic term cancels one linear term.
    minimum=r+sum((k[i][j]*normal[i][j] for i in range(n) for j in range(n)),F(0))
    if minimum<0:raise ValueError('Moments imply an impossible negative squared defect')
    return dict(correction=k,minimum_squared_frobenius=minimum,
                row_residual_gram=s,normal_rhs=normal,
                input_moment_provenance_required=True,material_norm_certified=False)
