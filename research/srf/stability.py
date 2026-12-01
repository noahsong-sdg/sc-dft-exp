"""Clean planar response and nonlinear/stability assembly. NumPy, CPU only."""
import ctypes
from functools import lru_cache
import math
import numpy as np

PI = math.pi
GAMMA = .5772156649015329
KAPPA = .7*math.sqrt(14*1.2020569031595943*PI**2/(48*math.exp(2*GAMMA)))


@lru_cache(maxsize=16)
def bulk_gap(ratio):
    if not 0<ratio<1:raise ValueError('Bulk calibration requires 0<T/Tc<1.')
    omega=(2*np.arange(8192)+1)*ratio*math.exp(GAMMA)
    low,high=.01,1.1
    for _ in range(50):
        gap=(low+high)/2
        residual=math.log(ratio)+2*ratio*math.exp(GAMMA)*np.sum(1/omega-1/np.hypot(omega,gap))
        if residual>0:high=gap
        else:low=gap
    return (low+high)/2


def constrained_eigenmodes(matrix, mass, boundary_rows=(), duals=False):
    """Finite eigenpairs of J v = lambda M v with homogeneous constraints.

    Boundary rows of M must vanish. Eliminate the variables with the same
    indices as those rows, retaining the constraints exactly. No symmetrization
    or real-part truncation is performed. Eigenvalues describe this pencil,
    not a free-energy Hessian unless the caller independently establishes that.
    """
    matrix=np.asarray(matrix,dtype=float);mass=np.asarray(mass,dtype=float)
    if matrix.ndim!=2 or matrix.shape[0]!=matrix.shape[1] or mass.shape!=matrix.shape:
        raise ValueError('Matching square operator and mass matrices required.')
    if not np.isfinite(matrix).all() or not np.isfinite(mass).all():
        raise ValueError('Finite operator and mass required.')
    boundary=np.array(boundary_rows,dtype=int)
    if len(set(boundary))!=len(boundary) or np.any(boundary<0) or np.any(boundary>=len(matrix)):
        raise ValueError('Distinct boundary row indices required.')
    interior=np.array([i for i in range(len(matrix)) if i not in boundary],dtype=int)
    if not len(interior):raise ValueError('At least one unconstrained variable required.')
    if np.any(mass[boundary]):raise ValueError('Boundary constraints must have zero mass rows.')
    lift=np.zeros((len(matrix),len(interior)));lift[interior]=np.eye(len(interior))
    if len(boundary):
        lift[boundary]=-np.linalg.solve(matrix[np.ix_(boundary,boundary)],matrix[np.ix_(boundary,interior)])
    operator=np.einsum('ij,jk->ik',matrix[interior],lift)
    metric=np.einsum('ij,jk->ik',mass[interior],lift)
    values,reduced=np.linalg.eig(np.linalg.solve(metric,operator))
    order=np.lexsort((values.imag,values.real));values=values[order]
    reduced=reduced[:,order]
    vectors=np.einsum('ij,jk->ik',lift,reduced)
    normalization=np.linalg.norm(vectors,axis=0)
    vectors/=normalization
    reduced=reduced/normalization
    action=np.einsum('ij,jk->ik',matrix,vectors)
    measured=np.einsum('ij,jk->ik',mass,vectors)*values
    denominator=np.linalg.norm(matrix)+np.abs(values)*np.linalg.norm(mass)
    errors=np.linalg.norm(action-measured,axis=0)/np.maximum(denominator,np.finfo(float).tiny)
    result=dict(values=values,vectors=vectors,backward_errors=errors,
                smallest_singular=float(np.linalg.svd(matrix,compute_uv=False)[-1]),
                constraint_error=float(np.max(np.abs(action[boundary]))) if len(boundary) else 0.,
                mass_condition=float(np.linalg.cond(metric)))
    if duals:
        # Duals act on free coordinates: L^H R = I. They are not assumed
        # equal to the right vectors of this non-Hermitian pencil.
        left=np.linalg.solve(reduced,np.eye(len(reduced))).conj().T
        dual_vectors=np.zeros_like(vectors,dtype=complex);dual_vectors[interior]=left
        weights=np.einsum('ji,jk->ik',dual_vectors.conj(),vectors)
        result.update(dual_vectors=dual_vectors,
            basis_condition=float(np.linalg.cond(reduced)),
            biorthogonality_error=float(np.max(np.abs(weights-np.eye(len(values))))))
    return result


def biorthogonal_match(previous,current,index):
    """Symmetric dual/right weights, invariant to eigenvector scaling/phase.

    Scores are not probabilities or energy overlaps. Near ties indicate that
    individual modes are unresolved; callers must refine or track a cluster.
    """
    forward=np.einsum('i,ij->j',previous['dual_vectors'][:,index].conj(),current['vectors'])
    backward=np.einsum('ij,i->j',current['dual_vectors'].conj(),previous['vectors'][:,index])
    scores=np.sqrt(np.abs(forward*backward))
    return assess_mode_match(previous['values'],current['values'],index,scores)


def assess_mode_match(previous_values,current_values,index,scores):
    """Apply pilot match contrast and 1e-8 absolute/relative cluster limits.

    These are admission criteria, not rigorous uncertainty bounds. Degenerate
    eigenvalues leave individual labels undefined even for unchanged vectors.
    """
    previous_values=np.asarray(previous_values);current_values=np.asarray(current_values)
    scores=np.asarray(scores);order=np.argsort(scores)[::-1];best=int(order[0])
    contrast=float((scores[best]-scores[order[1]])/max(scores[best],np.finfo(float).tiny)) if len(order)>1 else 1.
    cluster=np.flatnonzero(np.abs(current_values-current_values[best])<=1e-8*(1+abs(current_values[best])))
    previous_cluster=np.flatnonzero(np.abs(previous_values-previous_values[index])<=1e-8*(1+abs(previous_values[index])))
    return dict(index=best,scores=scores,contrast=contrast,cluster=cluster.tolist(),
                previous_cluster=previous_cluster.tolist(),
                ambiguous=bool(contrast<1e-3 or len(cluster)>1 or len(previous_cluster)>1))



def adaptive_mode_step(start,index,target,evaluate,max_depth=4):
    """Match a parameter step directly and via its midpoint; halve on conflict.

    Agreement is a sampled consistency check, not a no-missed-roots theorem.
    Unresolved eigenvalue clusters terminate rather than invent a mode label.
    The evaluation callback owns caching and scientific resource admission.
    """
    if target==start['parameter']:raise ValueError('A nonzero parameter step is required.')
    attempts=[]
    def walk(before,label,end,depth):
        middle=(before['parameter']+end)/2
        after=evaluate(end);mid=evaluate(middle)
        direct=biorthogonal_match(before,after,label)
        first=biorthogonal_match(before,mid,label)
        second=biorthogonal_match(mid,after,first['index'])
        valid=not any(x['ambiguous'] for x in [direct,first,second]) and direct['index']==second['index']
        attempts.append(dict(start=before['parameter'],end=end,midpoint=middle,depth=depth,
            direct_index=direct['index'],via_index=second['index'],admitted=valid,
            contrasts=[direct['contrast'],first['contrast'],second['contrast']]))
        if valid:return [dict(frame=mid,index=first['index'],match=first),
                         dict(frame=after,index=second['index'],match=second)]
        if depth>=max_depth:raise RuntimeError('Unresolved mode/cluster at the adaptive step limit.')
        lower=walk(before,label,middle,depth+1)
        upper=walk(lower[-1]['frame'],lower[-1]['index'],end,depth+1)
        return lower+upper
    nodes=walk(start,index,target,0)
    return dict(nodes=nodes,attempts=attempts)


def matsubara_rule(first,cutoff=8192,order=6):
    """Positive Gaussian rules for dyadic blocks of the discrete Matsubara sum."""
    if first<1 or cutoff<first or order<1:raise ValueError('Positive prefix/order and cutoff >= prefix required.')
    indices=list(np.arange(first,dtype=float));weights=[1.]*first;start=first
    while start<cutoff:
        stop=min(2*start,cutoff);count=stop-start;x=np.linspace(-1,1,count)
        previous=np.zeros(count);vector=np.ones(count)/math.sqrt(count);beta=0.;diagonal=[];off=[]
        for j in range(min(order,count)):
            residual=x*vector-beta*previous;alpha=float(np.einsum('i,i->',vector,residual))
            residual-=alpha*vector;diagonal.append(alpha)
            if j<min(order,count)-1:
                beta=float(np.linalg.norm(residual));off.append(beta);previous,vector=vector,residual/beta
        nodes,vectors=np.linalg.eigh(np.diag(diagonal)+np.diag(off,1)+np.diag(off,-1))
        indices.extend((start+stop-1)/2+(count-1)/2*nodes);weights.extend(count*vectors[0]**2)
        start=stop
    return np.array(indices),np.array(weights)


class Transport:
    def __init__(self, library, angles=8, frequencies=32, azimuths=None, gamma=0.,frequency_rule=None):
        if not np.isfinite(gamma) or gamma<0:raise ValueError('Finite nonnegative Born rate required.')
        self.rule=None
        if frequency_rule is not None:
            nodes,weights=[np.ascontiguousarray(a,dtype=float) for a in frequency_rule]
            if gamma<=0 or nodes.ndim!=1 or weights.shape!=nodes.shape or not len(nodes) or not np.all(np.diff(nodes)>0) or np.min(nodes)<0 or np.min(weights)<=0 or not all(np.isfinite(a).all() for a in [nodes,weights]):
                raise ValueError('Born quadrature requires increasing nonnegative indices and positive finite weights.')
            self.rule=nodes,weights;frequencies=len(nodes)
        self.library=ctypes.CDLL(str(library))
        self.gamma=gamma
        self.call=self.library.response_born_quadrature if self.rule is not None else (self.library.response_born if gamma else self.library.response)
        integer,real,pointer=ctypes.c_int,ctypes.c_double,ctypes.POINTER(ctypes.c_double)
        self.call.argtypes=[integer]*4+[real,real,integer,real,real]+[pointer]*9+[ctypes.POINTER(integer)]
        if gamma:self.call.argtypes=self.call.argtypes[:9]+[real]+self.call.argtypes[9:]
        if self.rule is not None:self.call.argtypes=self.call.argtypes[:-1]+[pointer,pointer]+self.call.argtypes[-1:]
        self.call.restype=None
        self.angles=angles;self.frequencies=frequencies
        self.azimuths=angles if azimuths is None else azimuths

    def signature(self,matrix):
        data=np.array(matrix,order='F',dtype=float)
        sign=ctypes.c_int();status=ctypes.c_int();log=ctypes.c_double()
        self.library.signature(ctypes.c_int(len(data)),
            data.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            ctypes.byref(sign),ctypes.byref(log),ctypes.byref(status))
        if status.value<0:raise RuntimeError('Invalid LAPACK factorization argument.')
        return sign.value,log.value

    def evaluate(self,gap,q,length,ratio=.2,wave=0,film=False,coordinates=None):
        gap=np.ascontiguousarray(gap,dtype=float);q=np.ascontiguousarray(q,dtype=float)
        if gap.ndim!=1 or q.shape!=gap.shape or len(gap)<3:raise ValueError('Matching one-dimensional profiles required.')
        size=len(gap);residual=np.empty(size);current=np.empty(size)
        matrices=[np.empty((size,3*size),order='F') for _ in range(4)]
        x=np.linspace(0,length,size) if coordinates is None else np.ascontiguousarray(coordinates,dtype=float)
        if len(x)!=size or not np.all(np.diff(x)>0):raise ValueError('Increasing depth nodes required.')
        arrays=[gap,q,x,residual,current,*matrices]
        if self.rule is not None:
            factor=2*ratio*math.exp(GAMMA);arrays.extend([factor*(self.rule[0]+.5),factor*self.rule[1]])
        status=ctypes.c_int()
        pointers=[a.ctypes.data_as(ctypes.POINTER(ctypes.c_double)) for a in arrays]
        parameters=[size-1,self.angles,self.azimuths,self.frequencies,ratio,length,int(film),wave,bulk_gap(ratio)]
        if self.gamma:parameters.append(self.gamma)
        self.call(*parameters,*pointers,ctypes.byref(status))
        if status.value:raise RuntimeError(f'Transport failed with status {status.value} (Born rate {self.gamma}).')
        if not all(np.isfinite(a).all() for a in arrays):raise RuntimeError('Non-finite response.')
        return residual,current,*matrices


def difference(coordinates):
    size=len(coordinates)
    first=np.zeros((size,size));second=np.zeros_like(first)
    for i in range(size):
        indices=list(range(max(0,min(i-1,size-3)),max(0,min(i-1,size-3))+3))
        for j in indices:
            a,b=[other for other in indices if other!=j]
            denominator=(coordinates[j]-coordinates[a])*(coordinates[j]-coordinates[b])
            first[i,j]=(2*coordinates[i]-coordinates[a]-coordinates[b])/denominator
            second[i,j]=2/denominator
    return first,second


def newton(evaluate,state,tolerance=1e-8):
    history=[]
    evaluated=evaluate(state)
    for _ in range(18):
        residual,jacobian,details=evaluated
        norm=float(np.max(np.abs(residual)));history.append(norm)
        if norm<tolerance:return state,details,history
        step=np.linalg.solve(jacobian,-residual)
        for backtrack in range(14):
            trial=state+step/2**backtrack
            evaluated=evaluate(trial)
            if np.max(np.abs(evaluated[0]))<norm:break
        else:raise RuntimeError(f'Newton line search failed: {history}')
        state=trial
    raise RuntimeError(f'Newton failed: {history}')


class HalfSpace:
    def __init__(self,transport,cells=32,length=8,ratio=.2,kappa=KAPPA,grading=0):
        self.transport=transport;self.cells=cells;self.length=length;self.ratio=ratio;self.kappa=kappa
        self.size=cells+1
        u=np.linspace(0,1,self.size)
        self.x=length*np.expm1(grading*u)/math.expm1(grading) if grading else length*u
        self.first,self.second=difference(self.x)
        self.coefficient=math.sqrt(6)/(PI*kappa*kappa)
        self.bulk=bulk_gap(ratio)

    def solve(self,qs,seed=None):
        n=self.cells;s=self.size
        def evaluate(state):
            gap=np.r_[state[:n],self.bulk];q=np.r_[qs,state[n:],0.]
            rg,current,jg,_,jy,_=self.transport.evaluate(gap,q,self.length,self.ratio,coordinates=self.x)
            columns=np.r_[np.arange(n),2*s+np.arange(1,n)]
            residual=np.r_[rg[:n],(np.einsum('ij,j->i',self.second,q)+self.coefficient*current)[1:n]]
            jacobian=np.vstack([jg[:n,columns],
                (np.c_[np.zeros((s,2*s)),self.second]+self.coefficient*jy)[1:n,columns]])
            return residual,jacobian,dict(gap=gap,q=q,current=current)
        if seed is None:
            x=self.x
            q=qs*(np.exp(-x/self.kappa)-math.exp(-self.length/self.kappa))/(1-math.exp(-self.length/self.kappa))
            seed=np.r_[np.full(n,self.bulk),q[1:n]]
        state,details,history=newton(evaluate,seed)
        details.update(state=state,qs=qs,field=abs(PI*self.kappa/math.sqrt(6)*np.einsum('ij,j->i',self.first,details['q'])[0]),history=history)
        return details

    def matrices(self,profile,wave):
        return [self.stability(profile,wave)]

    def branch_tangent(self,profile):
        """Differentiate the fixed-Qs branch; no spectral sign is assumed."""
        n=self.cells;s=self.size
        _,_,jg,_,jy,_=self.transport.evaluate(profile['gap'],profile['q'],self.length,
                                             self.ratio,coordinates=self.x)
        maxwell=np.c_[np.zeros((s,2*s)),self.second]+self.coefficient*jy
        columns=np.r_[np.arange(n),2*s+np.arange(1,n)]
        jacobian=np.vstack([jg[:n,columns],maxwell[1:n,columns]])
        forcing=np.r_[jg[:n,2*s],maxwell[1:n,2*s]]
        tangent=np.linalg.solve(jacobian,-forcing)
        dg=np.r_[tangent[:n],0.];dq=np.r_[1.,tangent[n:],0.]
        surface=float(np.einsum('i,i->',self.first[0],dq))
        signed_field=float(np.einsum('i,i->',self.first[0],profile['q']))
        # At zero field report the positive-Qs one-sided field derivative.
        orientation=math.copysign(1.,signed_field) if signed_field else -1.
        slope=orientation*PI*self.kappa/math.sqrt(6)*surface
        return dict(gap=dg,q=dq,field_slope=slope,surface_derivative=surface,
                    interior_residual=float(np.max(np.abs(np.einsum('ij,j->i',jacobian,tangent)+forcing))))

    def eigenmodes(self,profile,wave,duals=False):
        """Constrained zero-mode continuation pencil, not a variational bound.

        Positive gap convention; Maxwell sign follows -d²/dx² at k=0.
        The positive scale pi²*kappa²/12 fixes a continuation convention.
        Only zero locations/multiplicity are invariant to that scale. Complex
        modes are returned explicitly and must be assessed before acceptance.
        """
        if wave<0:raise ValueError('Nonnegative in-plane wave number required.')
        n=self.cells
        matrix=self.stability(profile,wave)
        scale=PI**2*self.kappa**2/12
        if wave==0:
            mass=np.diag(np.r_[np.ones(n),-np.ones(n)/scale]);boundary=[n]
        else:
            mass=np.diag(np.r_[np.ones(n),np.ones(2*n)/scale]);boundary=[n,2*n]
        mass[boundary]=0
        return constrained_eigenmodes(matrix,mass,boundary,duals=duals)

    def stability(self,profile,wave):
        n=self.cells;s=self.size
        rg,current,jg,jx,jy,phase=self.transport.evaluate(profile['gap'],profile['q'],self.length,self.ratio,wave,coordinates=self.x)
        if wave==0:
            columns=np.r_[np.arange(n),2*s+np.arange(n)]
            maxwell=np.c_[np.zeros((s,2*s)),self.second]+self.coefficient*jy
            maxwell[0]=0;maxwell[0,2*s:]=self.first[0]
            return np.vstack([jg[:n,columns],maxwell[:n,columns]])
        hmatrix=np.c_[np.zeros((s,s)),-wave*np.eye(s),self.first]
        rx=-wave*hmatrix-self.coefficient*jx
        ry=np.c_[np.zeros((s,s)),wave*self.first,-self.second]-self.coefficient*jy
        # The surface normal-current row duplicates h(0)=0: use phase closure.
        rx[0]=phase[0]/wave;ry[0]=hmatrix[0]
        columns=np.r_[np.arange(n),s+np.arange(n),2*s+np.arange(n)]
        return np.vstack([jg[:n,columns],rx[:n,columns],ry[:n,columns]])


class Film(HalfSpace):
    def branch_tangent(self,profile):
        raise NotImplementedError('The film needs a separately qualified two-surface branch tangent.')

    def eigenmodes(self,profile,wave,duals=False):
        raise NotImplementedError('The film needs a separately qualified two-surface pencil.')

    def stability(self,profile,wave):
        s=self.size
        _,_,jg,jx,jy,phase=self.transport.evaluate(profile['gap'],profile['q'],self.length,self.ratio,wave,True,coordinates=self.x)
        if wave==0:raise ValueError('A stack needs the coupled k=0 boundary problem.')
        hmatrix=np.c_[np.zeros((s,s)),-wave*np.eye(s),self.first]
        rx=-wave*hmatrix-self.coefficient*jx
        ry=np.c_[np.zeros((s,s)),wave*self.first,-self.second]-self.coefficient*jy
        for boundary in [0,s-1]:
            rx[boundary]=phase[boundary]/wave;ry[boundary]=hmatrix[boundary]
        return np.vstack([jg,rx,ry])


class Stack:
    """Zero-thickness ideal barrier, fixed background winding sector.

    Both superconductors use spatial clean transport. For the 2D finite-k sector,
    Ampere's law plus zero normal current imposes delta Bz=0 at the insulator;
    independent phase variations are allowed. Only the k=0 operator shares A.
    """
    def __init__(self,transport,thickness,film_cells=12,substrate_cells=24,
                 lambda_ratio=120/32,critical_field_ratio=.54/.2,tc_ratio=18/9.25,
                 film_grading=0,substrate_grading=0,film_transport=None):
        self.transport=transport;self.nc=film_cells;self.ns=substrate_cells
        self.lambda_ratio=lambda_ratio;self.bc_ratio=critical_field_ratio
        self.xi_ratio=1/(lambda_ratio*critical_field_ratio)
        self.film=Film(transport if film_transport is None else film_transport,film_cells,thickness/self.xi_ratio,
                       .2/tc_ratio,KAPPA*lambda_ratio/self.xi_ratio)
        if film_grading:
            # Resolve both specular film surfaces, rather than just its outer face.
            u=np.linspace(0,1,film_cells+1)
            left=np.expm1(film_grading*2*np.minimum(u,1-u))/(2*math.expm1(film_grading))
            self.film.x=self.film.length*np.where(u<=.5,left,1-left)
            self.film.first,self.film.second=difference(self.film.x)
        self.substrate=HalfSpace(transport,substrate_cells,grading=substrate_grading)
        self.ng=film_cells+1+substrate_cells
        self.np=film_cells+substrate_cells

    def assemble(self,state,qs,fixed_field=False):
        nc,ns=self.nc,self.ns;sc,ss=nc+1,ns+1;ng=self.ng;np_=self.np
        gaps=state[:ng]
        potential=np.r_[state[ng:],0.] if fixed_field else np.r_[qs,state[ng:],0.]
        pc=potential[:sc];ps=potential[nc:]
        gc=gaps[:sc];gs=np.r_[gaps[sc:],self.substrate.bulk]
        rc,jc,jgc,_,jyc,_=self.film.transport.evaluate(gc,self.xi_ratio*pc,self.film.length,self.film.ratio,film=True,coordinates=self.film.x)
        rs,js,jgs,_,jys,_=self.transport.evaluate(gs,ps,self.substrate.length,coordinates=self.substrate.x)
        count=len(state);mc=np.zeros((3*sc,count));ms=np.zeros((3*ss,count))
        mc[:sc,:sc]=np.eye(sc);ms[:ns,sc:ng]=np.eye(ns)
        offset=0 if fixed_field else 1
        for i in range(offset,np_):
            column=ng+i-offset
            if i<=nc:mc[2*sc+i,column]=self.xi_ratio
            if i>=nc:ms[2*ss+i-nc,column]=1
        # Convert coating derivatives to the common xi_Nb coordinate.
        dc=self.film.first/self.xi_ratio;lc=self.film.second/self.xi_ratio**2
        ds=self.substrate.first;ls=self.substrate.second
        c=self.substrate.coefficient
        fc=c*self.bc_ratio/self.lambda_ratio
        rg=np.r_[rc,rs[:ns]]
        jacg=np.vstack([np.einsum('ij,jk->ik',jgc,mc),np.einsum('ij,jk->ik',jgs[:ns],ms)])
        qc=mc[2*sc:]/self.xi_ratio;qsmap=ms[2*ss:]
        mxc=np.einsum('ij,j->i',lc,pc)+fc*jc
        mxs=np.einsum('ij,j->i',ls,ps)+c*js
        jxc=np.einsum('ij,jk->ik',lc,qc)+fc*np.einsum('ij,jk->ik',jyc,mc)
        jxs=np.einsum('ij,jk->ik',ls,qsmap)+c*np.einsum('ij,jk->ik',jys,ms)
        interface=np.einsum('j,j->',dc[-1],pc)-np.einsum('j,j->',ds[0],ps)
        ji=np.einsum('j,jk->k',dc[-1],qc)-np.einsum('j,jk->k',ds[0],qsmap)
        rows=[rg,mxc[1:nc],np.atleast_1d(interface),mxs[1:ns]]
        blocks=[jacg,jxc[1:nc],ji[None,:],jxs[1:ns]]
        if fixed_field:
            rows.append(np.atleast_1d(np.einsum('j,j->',dc[0],pc)))
            blocks.append(np.einsum('j,jk->k',dc[0],qc)[None,:])
        details=dict(film=dict(gap=gc,q=self.xi_ratio*pc),substrate=dict(gap=gs,q=ps))
        details['field']=abs(PI*KAPPA/math.sqrt(6)*np.einsum('j,j->',dc[0],pc))
        return np.concatenate(rows),np.vstack(blocks),details

    def solve(self,qs,seed=None):
        if seed is None:
            n=self.np
            x=np.r_[self.film.x*self.xi_ratio,
                    self.film.length*self.xi_ratio+self.substrate.x[1:]]
            potential=qs*np.exp(-x/(KAPPA*self.lambda_ratio))
            seed=np.r_[np.full(self.nc+1,self.film.bulk),np.full(self.ns,self.substrate.bulk),potential[1:n]]
        state,details,history=newton(lambda y:self.assemble(y,qs),seed)
        details.update(state=state,qs=qs,history=history)
        return details

    def matrices(self,profile,wave):
        if wave==0:
            state=np.r_[profile['state'][:self.ng],profile['qs'],profile['state'][self.ng:]]
            return [self.assemble(state,profile['qs'],True)[1]]
        return [self.film.stability(profile['film'],wave*self.xi_ratio),
                self.substrate.stability(profile['substrate'],wave)]
