"""Coupled cell-centered magnetic background; independent specular layers.

Common coordinates/potential use Nb xi0. The ideal barrier has no pair
transport; its electromagnetic field and potential are continuous. The far
Nb boundary is a finite-domain approximation, not an infinite-medium proof.
"""
import numpy as np
from cell_film import geometry
from born_cell import BornConvergenceError


class Background:
    """One bulk material or independently specular layers sharing Maxwell flux.

    Each layer supplies (transport, local widths, xi/xi_reference, source C).
    C multiplies its current in the common-coordinate Maxwell equation.
    """
    def __init__(self,layers):
        self.layers=[];widths=[];coefficients=[];scales=[];start=0
        for transport,local_widths,scale,coefficient in layers:
            local_widths=np.asarray(local_widths,dtype=float)
            if (len(local_widths)<2 or not np.isfinite([scale,coefficient]).all()
                or scale<=0 or coefficient<=0):
                raise ValueError('Positive layer scales/sources and at least two cells required.')
            stop=start+len(local_widths)
            self.layers.append((start,stop,scale,transport))
            widths.append(local_widths*scale)
            coefficients.extend([coefficient]*len(local_widths));scales.extend([scale]*len(local_widths))
            start=stop
        if not widths:raise ValueError('At least one superconducting layer required.')
        self.h=np.concatenate(widths);self.n=start
        _,_,self.gradient,self.divergence=geometry(self.h)
        self.c=np.asarray(coefficients);self.scales=np.asarray(scales)

    def assemble(self,state,surface_q):
        n=self.n;gap=state[:n];potential=state[n:]
        rg=np.empty(n);current=np.empty(n);jg=np.zeros((n,2*n));jy=np.zeros_like(jg)
        responses=[]
        for start,stop,scale,transport in self.layers:
            size=stop-start;r=transport(gap[start:stop],scale*potential[start:stop],0.)
            responses.append(r);rg[start:stop]=r['gap'];current[start:stop]=r['current']
            local=np.r_[np.arange(size),np.arange(2*size-1,3*size-1)]
            columns=np.r_[np.arange(start,stop),n+np.arange(start,stop)]
            factors=np.r_[np.ones(size),np.full(size,scale)]
            jg[np.ix_(np.arange(start,stop),columns)]=r['gap_tangent'][:,local]*factors
            jy[np.ix_(np.arange(start,stop),columns)]=r['jy'][:,local]*factors
        magnetic=np.r_[2*(potential[0]-surface_q)/self.h[0],
            np.einsum('ij,j->i',self.gradient,potential),-2*potential[-1]/self.h[-1]]
        mapping=np.zeros((n+1,n));mapping[0,0]=2/self.h[0]
        mapping[1:-1]=self.gradient;mapping[-1,-1]=-2/self.h[-1]
        maxwell=np.einsum('ij,j->i',self.divergence,magnetic)+self.c*current
        jac=np.c_[np.zeros((n,n)),np.einsum('ij,jk->ik',self.divergence,mapping)]+self.c[:,None]*jy
        return np.r_[rg,maxwell],np.vstack([jg,jac]),dict(gap=gap.copy(),potential=potential.copy(),
            magnetic=magnetic,responses=responses,surface_q=surface_q)

    def solve(self,surface_q,seed,tolerance=2e-8,progress=None):
        state=np.array(seed,dtype=float);history=[];values=self.assemble(state,surface_q)
        for _ in range(18):
            residual,jac,profile=values;norm=float(max(abs(residual)));history.append(norm)
            if progress is not None:progress(state.copy(),tuple(history))
            if norm<tolerance:
                profile.update(state=state,history=history,jacobian=jac.copy());return profile
            step=np.linalg.solve(jac,-residual)
            for power in range(12):
                trial=state+step*2.**(-power)
                if min(trial[:self.n])<=0:continue
                try:
                    tested=self.assemble(trial,surface_q)
                except BornConvergenceError:
                    continue
                if max(abs(tested[0]))<norm:state=trial;values=tested;break
            else:raise RuntimeError('Coupled cell Newton line search failed: '+str(history))
        raise RuntimeError('Coupled cell Newton failed: '+str(history))

    def branch_tangent(self,profile):
        forcing=np.zeros(2*self.n);forcing[self.n]=2/self.h[0]**2
        tangent=np.linalg.solve(profile['jacobian'],-forcing)
        return tangent,2*(tangent[self.n]-1)/self.h[0]

    def work_weights(self):
        beta=np.pi/(2*np.sqrt(6)*self.c[-1])
        gap_weights=self.c/self.c[-1]*self.h/self.scales
        return np.r_[gap_weights,beta*self.h]

    def zero_wave(self,profile):
        # Fixed outer field, far potential fixed; differentiate the background
        # assembly and remove only its outer Dirichlet magnetic contribution.
        jac=profile['jacobian'].copy()
        jac[self.n,self.n]+=2/self.h[0]**2
        jac[self.n:]*=-1
        return jac


class Stack(Background):
    def __init__(self,coating,substrate,coat_widths,nb_widths,xi_ratio,
                 coat_coefficient,nb_coefficient):
        self.nc=len(coat_widths)
        super().__init__([(coating,coat_widths,xi_ratio,coat_coefficient),
                          (substrate,nb_widths,1.,nb_coefficient)])


def finite_wave_matrix(response,widths,wave,coefficient):
    """All homogeneous real-gap/Maxwell rows, no forced-cell normalization."""
    h,distance,gradient,divergence=geometry(widths);n=len(h)
    magnetic=np.zeros((n+1,3*n-1))
    magnetic[1:-1,n:2*n-1]=-wave*np.diag(1/distance)
    magnetic[1:-1,2*n-1:]=gradient
    return np.vstack([response['gap_tangent'],
        -wave*magnetic[1:-1]-coefficient*response['jx'][1:-1],
        -np.einsum('ij,jk->ik',divergence,magnetic)-coefficient*response['jy']])


def spectrum(matrix,row_weights):
    """Row-normalized pencil; report asymmetry/complexity instead of hiding it.

    Positive weights express a proposed work-conjugate convention. A symmetry
    failure disqualifies its energy interpretation; no symmetrization is used.
    """
    weighted=np.asarray(row_weights)[:,None]*matrix
    scale=max(float(np.max(abs(weighted))),np.finfo(float).tiny)
    asymmetry=float(np.max(abs(weighted-weighted.T)))/scale
    eigenvalues,eigenvectors=np.linalg.eig(weighted)
    order=np.argsort(eigenvalues.real)
    return dict(eigenvalues=eigenvalues[order],vectors=eigenvectors[:,order],asymmetry=asymmetry)
