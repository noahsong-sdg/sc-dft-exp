"""Specular cell-integrated Born transport; exact characteristics and tangent.

Gap, tangential momentum and self-energy are constant inside each cell.
Normal momentum is a phase link between cells (no artificial surface link).
Energies/lengths use Delta0/clean xi0. Angular averages include both vx signs.
This is a frequency kernel, not yet a magnetic-stability solver.
"""
import numpy as np


class BornConvergenceError(RuntimeError):
    """The inner self-consistent Born solve did not converge."""


def angles(polar, azimuths):
    mu, w = np.polynomial.legendre.leggauss(polar)
    # Reflection phi -> 2*pi-phi leaves vy (the only azimuthal input) equal.
    # Odd rules have one unpaired point at pi; preserve its original weight.
    count=(azimuths+1)//2;indices=np.arange(count)
    multiplicity=np.full(count,2.)
    if azimuths%2:multiplicity[-1]=1.
    mu=np.repeat((mu+1)/2,count)
    phi=np.tile(2*np.pi*(indices+.5)/azimuths,polar)
    vy=np.sqrt(1-mu*mu)*np.cos(phi)
    vy[np.tile(((4*indices+2)%(2*azimuths))==azimuths,polar)]=0
    weight=np.repeat(w/(4*azimuths),count)*np.tile(multiplicity,polar)
    return mu,vy,weight


def _map(v, d, z, energy, width, mu):
    t = np.tanh(energy*width/(np.pi*mu))
    return (v*(energy-z*t)+d*t)/(energy+z*t+d*v*t)


def _orbit(d, z, energy, widths, mu):
    count = len(widths); size = len(mu)
    product = np.broadcast_to(np.eye(2, dtype=complex), (size, 2, 2)).copy()
    for i in [*range(count), *range(count-1, -1, -1)]:
        t = np.tanh(energy[i]*widths[i]/(np.pi*mu))/energy[i]
        matrix = np.empty_like(product)
        matrix[:,0,0] = 1-z[i]*t; matrix[:,1,1] = 1+z[i]*t
        matrix[:,0,1] = matrix[:,1,0] = d[i]*t
        product = matrix @ product
        product /= np.max(abs(product), axis=(1,2))[:,None,None]
    eig, vec = np.linalg.eig(product)
    which = np.argmax(abs(eig), axis=1)
    value = vec[np.arange(size),0,which]/vec[np.arange(size),1,which]
    forward = np.empty((count+1,size),complex); reverse = np.empty_like(forward)
    forward[0] = value
    for i in range(count): forward[i+1] = _map(forward[i],d[i],z[i],energy[i],widths[i],mu)
    reverse[-1] = forward[-1]
    for i in range(count-1,-1,-1): reverse[i] = _map(reverse[i+1],d[i],z[i],energy[i],widths[i],mu)
    return forward, reverse


def _transfer(v,d,z,energy,width,mu,beta):
    r = energy/(np.pi*mu); e = np.exp(-2*r*width)
    ap = (v+(d-z*v)/energy)/2; am = (v-(d-z*v)/energy)/2
    bp = (1+(z+d*v)/energy)/2; bm = (1-(z+d*v)/energy)/2
    den = (bp+bm*e)**2
    i1 = -np.expm1((-2*r-1j*beta)*width)/(2*r+1j*beta)
    i2 = np.full_like(energy,width)
    np.divide(-np.expm1(-1j*beta*width),1j*beta,out=i2,where=beta!=0)
    i2 *= e
    i3 = e*np.exp(-1j*beta*width)*(-np.expm1((-2*r+1j*beta)*width))/(2*r-1j*beta)
    scale = np.pi*mu*den
    fa = (bp*bp*i1+2*bp*bm*i2+bm*bm*i3)/scale
    fb = -(ap*ap*i1+2*ap*am*i2+am*am*i3)/scale
    fz = -2*(ap*bp*i1+(ap*bm+am*bp)*i2+am*bm*i3)/scale
    return e*np.exp(-1j*beta*width)/den, fa+fb, 1j*(fb-fa), fz


def _tangent(forward,reverse,d,z,energy,widths,mu,vy,wave,charge):
    n = len(widths); columns = 5*n-1; size = len(mu)
    # charge=+1 for a; -1 for b. b travels opposite to its vx.
    transfers = []
    for direction, orbit in [(1,forward),(-1,reverse)]:
        block = []
        for i in range(n):
            v = orbit[i if direction==1 else i+1]
            t, f1, f2, f0 = _transfer(v,d[i],z[i],energy[i],widths[i],mu,charge*wave*vy/mu)
            src = np.zeros((size,columns),complex)
            src[:,i] = f0; src[:,n+i] = f1; src[:,2*n+i] = charge*f2
            src[:,4*n-1+i] = f0*1j*np.pi*vy/2
            block.append((t,src))
        transfers.append(block)
    def sweep(value, record):
        left = np.empty((2,n,size,columns),complex) if record else None
        right = np.empty_like(left) if record else None
        for side,direction in enumerate([1,-1]):
            orbit = forward if direction==1 else reverse
            for i in (range(n) if direction==1 else range(n-1,-1,-1)):
                if record: (left if direction==1 else right)[side,i] = value
                t,src = transfers[side][i]; value = t[:,None]*value+src
                if record: (right if direction==1 else left)[side,i] = value
                link = i if direction==1 else i-1
                if 0 <= link < n-1:
                    value[:,3*n+link] -= charge*direction*orbit[i+1 if direction==1 else i]
        return value,left,right
    source,_,_ = sweep(np.zeros((size,columns),complex),False)
    total = np.ones(size,complex)
    for side in transfers:
        for t,_ in side: total *= t
    _,left,right = sweep(source/(1-total[:,None]),True)
    return left,right


def _green(a,b,da,db):
    den = 1+a*b
    g = np.stack(((a+b)/den,1j*(a-b)/den,(1-a*b)/den),axis=1)
    dg = np.stack((((1-b*b)[:,None]*da+(1-a*a)[:,None]*db)/den[:,None]**2,
        1j*((1+b*b)[:,None]*da-(1+a*a)[:,None]*db)/den[:,None]**2,
        -2*(b[:,None]*da+a[:,None]*db)/den[:,None]**2),axis=1)
    return g,dg


def _bare_angles(gap,q,widths,omega,sigma,wave,mu,vy,weight):
    n = len(gap); columns = 5*n-1; size = len(mu)
    d = gap[:,None]+sigma[1,:,None]
    d = np.broadcast_to(d,(n,size))
    z = omega+sigma[0,:,None]+1j*np.pi*q[:,None]*vy/2
    energy = np.sqrt(d*d+z*z)
    forward,reverse = _orbit(d,z,energy,widths,mu)
    al,ar = _tangent(forward,reverse,d,z,energy,widths,mu,vy,wave,1)
    bl,br = _tangent(forward,reverse,d,z,energy,widths,mu,vy,wave,-1)
    mean = np.zeros((3,n),complex); kernel = np.zeros((3,n,columns),complex)
    jy = np.zeros((n,columns),complex); flux = np.zeros((n+1,columns),complex)
    current = np.zeros(n,complex)
    previous_right = None; jumps = np.zeros((n-1,columns),complex)
    for i,h in enumerate(widths):
        right_flux = np.zeros((columns,),complex)
        H = np.stack((d[i],np.zeros(size),z[i]),axis=1)
        dh = np.zeros((size,3,columns),complex)
        dh[:,2,i] = 1; dh[:,0,n+i] = 1; dh[:,1,2*n+i] = 1
        dh[:,2,4*n-1+i] = 1j*np.pi*vy/2
        for side,sign in [(0,1),(1,-1)]:
            # b's forward path belongs to vx<0.
            a = forward if sign==1 else reverse; b = reverse if sign==1 else forward
            gl,dl = _green(a[i],b[i],al[side,i],bl[1-side,i])
            gr,dr = _green(a[i+1],b[i+1],ar[side,i],br[1-side,i])
            parallel = H*np.sum(H*gl,axis=1)[:,None]/energy[i,:,None]**2
            t = energy[i]*h/(np.pi*mu)
            gm = parallel+(np.tanh(t)/(2*t))[:,None]*(gl+gr-2*parallel)
            rhs = 1j*np.pi*sign*mu[:,None,None]*(dr-dl)/h-2*np.cross(dh,gm[:,:,None],axis=1)
            p = np.pi*vy*wave
            cross = np.cross(H[:,:,None],rhs,axis=1)
            dot = np.einsum('vi,vic->vc',H,rhs)
            dm = np.empty_like(rhs); nonzero = p!=0
            dm[nonzero] = (p[nonzero,None,None]*rhs[nonzero]-2*cross[nonzero]
                +4*H[nonzero,:,None]*dot[nonzero,None,:]/p[nonzero,None,None]) / (
                    p[nonzero,None,None]**2+4*energy[i,nonzero,None,None]**2)
            zero = ~nonzero
            proj = (np.einsum('vi,vic->vc',H,dl)+np.einsum('vic,vi->vc',dh,gl-gm))
            dm[zero] = (H[zero,:,None]*proj[zero,None,:]-cross[zero]/2)/energy[i,zero,None,None]**2
            mean[:,i] += np.einsum('v,vi->i',weight,gm)
            kernel[:,i] += np.einsum('v,vic->ic',weight,dm)
            jy[i] += np.einsum('v,v,vc->c',weight,vy,dm[:,2])
            current[i] += np.sum(weight*vy*gm[:,2])
            flux[i] += np.einsum('v,v,vc->c',weight,sign*mu,dl[:,2])
            right_flux += np.einsum('v,v,vc->c',weight,sign*mu,dr[:,2])
        if previous_right is not None: jumps[i-1] = flux[i]-previous_right
        previous_right = right_flux
    flux[-1] = previous_right
    return mean,kernel,jy,flux,current,jumps


def _bare(gap,q,widths,omega,sigma,wave,mu,vy,weight,angular_batch=8):
    # Angular contributions are linear before the common Born vertex solve.
    # Stream them so retained characteristic tangents scale with batch size.
    total = None
    for start in range(0,len(mu),angular_batch):
        sl = slice(start,start+angular_batch)
        part = _bare_angles(gap,q,widths,omega,sigma,wave,mu[sl],vy[sl],weight[sl])
        if total is None:
            total = list(part)
        else:
            for summed,value in zip(total,part): summed += value
    jumps = total.pop()
    # Sum signed jumps before taking the norm, preserving the original metric.
    return (*total,float(np.max(abs(jumps))) if jumps.size else 0.)


def _angular_rule(n,polar,azimuths,angular_batch):
    mu,vy,weight = angles(polar,azimuths)
    if angular_batch is None:
        # Four retained 2*N*V*(5*N-1) complex tangent arrays plus transfers.
        angular_batch = max(1,min(len(mu),64*1024**2//(160*n*(5*n-1))))
    return mu,vy,weight,angular_batch


def _frequency_response(values,sigma,gamma,iteration,norm):
    mean,kernel,jy,flux,current,flux_jump = values
    n = sigma.shape[1]
    external = np.r_[np.arange(n,2*n),np.arange(3*n,5*n-1)]
    vertex = kernel[[2,0,1]].reshape(3*n,5*n-1)
    ds = (np.linalg.solve(np.eye(3*n)-gamma*vertex[:,:3*n],gamma*vertex[:,external])
        if gamma else np.zeros((3*n,len(external)),complex))
    def total(raw): return raw[...,external]+np.einsum('...i,ij->...j',raw[...,:3*n],ds)
    response = total(kernel)
    return dict(mean=mean,sigma=sigma,response=response,phase=-response[1].imag,
        jx=-np.sqrt(6)*total(flux).real,jy=-np.sqrt(6)*total(jy).imag,
        current=-np.sqrt(6)*current.imag,iterations=iteration,residual=norm,flux_jump=flux_jump)


def frequency(gap,q,widths,omega,gamma,wave=0.,polar=8,azimuths=16,angular_batch=None):
    """Return self-consistent mean, U/link/V tangent, and physical currents.

    External columns: gap amplitudes N, integrated normal links N-1,
    tangential momenta N. phase=-Im(g2); jx is the sine amplitude, jy cosine.
    """
    gap,q,widths = [np.asarray(v,dtype=float) for v in (gap,q,widths)]
    if (gap.ndim!=1 or not len(gap) or q.shape!=gap.shape or widths.shape!=gap.shape
        or not np.isfinite([gap,q,widths]).all() or min(widths)<=0 or min(gap)<0
        or not np.isfinite([omega,gamma,wave]).all() or omega<=0 or gamma<0
        or polar<2 or azimuths<4
        or angular_batch is not None and (not isinstance(angular_batch,(int,np.integer)) or angular_batch<1)): raise ValueError('Invalid cell transport inputs.')
    n = len(gap); mu,vy,weight,angular_batch = _angular_rule(n,polar,azimuths,angular_batch)
    energy = np.hypot(omega,gap)
    sigma = gamma*np.array([omega/energy,gap/energy])
    values = _bare(gap,q,widths,omega,sigma,0.,mu,vy,weight,angular_batch)
    for iteration in range(40):
        mean,kernel = values[:2]
        residual = sigma-gamma*mean[[2,0]].real
        norm = np.max(abs(residual))
        if norm < 2e-12*(1+gamma): break
        derivative = kernel[[2,0],:,:2*n].reshape(2*n,2*n).real
        step = np.linalg.solve(np.eye(2*n)-gamma*derivative,residual.ravel()).reshape(2,n)
        for power in range(12):
            trial = sigma-step*2.**(-power)
            if min(omega+trial[0])<=0 or min(gap+trial[1])<0: continue
            tested = _bare(gap,q,widths,omega,trial,0.,mu,vy,weight,angular_batch)
            if np.max(abs(trial-gamma*tested[0][[2,0]].real)) < norm:
                sigma = trial; values = tested; break
        else: raise BornConvergenceError('Cell Born line search failed.')
    else: raise BornConvergenceError('Cell Born background did not converge.')
    if wave!=0: values = _bare(gap,q,widths,omega,sigma,wave,mu,vy,weight,angular_batch)
    return _frequency_response(values,sigma,gamma,iteration,norm)


def _wave_numbers(waves):
    values = np.asarray(waves,dtype=float)
    if (values.ndim!=1 or not len(values) or not np.isfinite(values).all()
            or len(set(values))!=len(values)):
        raise ValueError('Distinct finite wave numbers required.')
    return tuple(float(wave) for wave in values)


def frequency_waves(gap,q,widths,omega,gamma,waves,polar=8,azimuths=16,angular_batch=None):
    """Share one Born equilibrium; retain the implicit vertex at every wave."""
    waves = _wave_numbers(waves)
    background = frequency(gap,q,widths,omega,gamma,0.,polar,azimuths,angular_batch)
    gap,q,widths = [np.asarray(v,dtype=float) for v in (gap,q,widths)]
    mu,vy,weight,angular_batch = _angular_rule(len(gap),polar,azimuths,angular_batch)
    result = {}
    for wave in waves:
        if wave==0:
            result[wave] = background
        else:
            values = _bare(gap,q,widths,omega,background['sigma'],wave,mu,vy,weight,angular_batch)
            result[wave] = _frequency_response(values,background['sigma'].copy(),gamma,
                                              background['iterations'],background['residual'])
    return result


def _empty_response(n):
    return dict(gap=np.zeros(n),gap_tangent=np.zeros((n,3*n-1)),
        phase=np.zeros((n,3*n-1)),jx=np.zeros((n+1,3*n-1)),
        jy=np.zeros((n,3*n-1)),current=np.zeros(n),born_residual=0.)


def _add_frequency(result,response,gap,bulk,omega,weight):
    n = len(gap)
    result['gap']+=weight*(gap/np.hypot(omega,bulk)-response['mean'][0].real)
    result['gap_tangent']-=weight*response['response'][0].real
    result['gap_tangent'][:,:n]+=weight*np.eye(n)/np.hypot(omega,bulk)
    for name in ['phase','jx','jy','current']:result[name]+=weight*response[name]
    result['born_residual']=max(result['born_residual'],response['residual'])


def _matsubara_rule(rule,ratio,bulk):
    nodes,weights=[np.asarray(v,dtype=float) for v in rule]
    if (nodes.ndim!=1 or not len(nodes) or weights.shape!=nodes.shape
        or not np.isfinite([nodes,weights]).all() or min(nodes)<0 or min(weights)<=0
        or not 0<ratio<1 or not np.isfinite(bulk) or bulk<=0):
        raise ValueError('Positive Matsubara rule and superconducting temperature required.')
    return nodes,weights


def evaluate(gap,q,widths,ratio,gamma,rule,bulk,wave=0.,polar=8,azimuths=16,angular_batch=None):
    """Stream a supplied positive Matsubara rule; BCS counterterm as legacy.

    rule contains discrete frequency indices and weights (not energies).
    """
    nodes,weights = _matsubara_rule(rule,ratio,bulk)
    gap=np.asarray(gap,dtype=float);n=len(gap);factor=2*ratio*np.exp(.5772156649015329)
    result=_empty_response(n)
    for node,weight in zip(nodes,weights):
        omega=factor*(node+.5);w=factor*weight
        r=frequency(gap,q,widths,omega,gamma,wave,polar,azimuths,angular_batch)
        _add_frequency(result,r,gap,bulk,omega,w)
    return result


def evaluate_waves(gap,q,widths,ratio,gamma,rule,bulk,waves,polar=8,azimuths=16,angular_batch=None):
    """Stream frequencies with one Born solve shared by the requested waves.

    Nothing persists across profiles, rules or calls. Storage grows with the
    requested output waves, not with frequencies or all angular trajectories.
    """
    waves = _wave_numbers(waves)
    nodes,weights = _matsubara_rule(rule,ratio,bulk)
    gap=np.asarray(gap,dtype=float);factor=2*ratio*np.exp(.5772156649015329)
    results={wave:_empty_response(len(gap)) for wave in waves}
    for node,weight in zip(nodes,weights):
        omega=factor*(node+.5)
        responses=frequency_waves(gap,q,widths,omega,gamma,waves,polar,azimuths,angular_batch)
        for wave,response in responses.items():
            _add_frequency(results[wave],response,gap,bulk,omega,factor*weight)
    return results
