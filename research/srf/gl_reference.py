"""Independent GL free-energy reference, Transtrum et al. PRB83 094505 Eqs2,B1.

Lengths lambda, momentum xi_GL*Q_physical, field Bc(T). Linear finite elements
with lumped local potentials; eliminate the normal perturbation at zero mode.
"""
import json
import math
from pathlib import Path
import signal
import time
import numpy as np
from stability import newton


class GL:
    def __init__(self,cells,kappa=26.578125):
        self.n=cells;self.s=cells+1;self.kappa=kappa
        self.x=8*np.expm1(5*np.linspace(0,1,self.s))/math.expm1(5)
        self.h=np.diff(self.x)
        self.weight=np.r_[self.h[0],self.h[:-1]+self.h[1:],self.h[-1]]/2
        self.stiffness=self.gradient(np.ones(cells))

    def gradient(self,coefficient):
        matrix=np.zeros((self.s,self.s))
        for i,value in enumerate(coefficient/self.h):
            matrix[i,i]+=value;matrix[i+1,i+1]+=value
            matrix[i,i+1]-=value;matrix[i+1,i]-=value
        return matrix

    def solve(self,qs,seed=None):
        n,s=self.n,self.s;w=self.weight;K=self.stiffness
        columns=np.r_[np.arange(n),s+np.arange(1,n)]
        def evaluate(state):
            f=np.r_[state[:n],1.];q=np.r_[qs,state[n:],0.]
            rf=np.einsum('ij,j->i',K,f)/self.kappa**2+w*(f**3-f+f*q*q)
            rq=np.einsum('ij,j->i',K,q)+w*f*f*q
            cross=np.diag(2*w*f*q)
            jac=np.block([[K/self.kappa**2+np.diag(w*(3*f*f-1+q*q)),cross],
                          [cross,K+np.diag(w*f*f)]])
            return np.r_[rf,rq][columns],jac[np.ix_(columns,columns)],dict(f=f,q=q,field=math.sqrt(2)*abs(rq[0]))
        if seed is None:
            q=qs*np.exp(-self.x);seed=np.r_[np.sqrt(1-q[:n]**2),q[1:n]]
        state,profile,history=newton(evaluate,seed,tolerance=1e-11)
        profile.update(state=state,qs=qs,residual=history[-1])
        return profile

    def eigenvalue(self,profile,wave):
        n=self.n;w=self.weight;f=profile['f'];q=profile['q']
        mid=(f[:-1]+f[1:])/2
        first=self.stiffness/self.kappa**2+np.diag(w*(3*f*f-1+q*q+(wave/self.kappa)**2))
        second=self.gradient(mid*mid/(mid*mid+wave*wave))+np.diag(w*f*f)
        cross=np.diag(2*w*f*q)
        matrix=np.block([[first[:n,:n],cross[:n,:n]],[cross[:n,:n],second[:n,:n]]])
        mass=np.sqrt(np.r_[w[:n],w[:n]])
        return float(np.linalg.eigvalsh(matrix/mass[:,None]/mass[None,:])[0])


def calculate(cells):
    model=GL(cells);cache={}
    def solve(qs):
        if qs not in cache:
            nearest=min(cache,key=lambda q:abs(q-qs)) if cache else None
            cache[qs]=model.solve(qs,None if nearest is None else cache[nearest]['state'])
        return cache[qs]
    roots=[]
    for wave in [6.,8.,10.,12.,14.]:
        low,high=.6,.75
        if model.eigenvalue(solve(low),wave)<=0 or model.eigenvalue(solve(high),wave)>=0:
            raise RuntimeError('GL reference did not bracket the first crossing.')
        for _ in range(6):
            mid=(low+high)/2
            if model.eigenvalue(solve(mid),wave)>0:low=mid
            else:high=mid
        roots.append(dict(wave=wave,qs=[low,high],field=[solve(low)['field'],solve(high)['field']]))
    return dict(cells=cells,kappa=model.kappa,roots=roots,best=min(roots,key=lambda r:sum(r['qs'])))


def main():
    output=Path(__file__).with_name('gl_reference_004.json')
    if output.exists():raise SystemExit('Existing receipt retained.')
    started=time.monotonic();result=dict(results=[])
    def timeout(signum,frame):raise TimeoutError('15-second independent GL limit reached.')
    signal.signal(signal.SIGALRM,timeout);signal.alarm(15)
    try:
        for cells in [96,192]:result['results'].append(calculate(cells))
    except Exception as error:result['failure']=str(error)
    finally:signal.alarm(0)
    result['wall_seconds']=time.monotonic()-started
    output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
    if 'failure' in result:raise SystemExit(1)

if __name__=='__main__':main()
