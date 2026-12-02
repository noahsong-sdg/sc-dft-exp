"""Independent homogeneous finite-current/Fourier-wave Born response.

Energies are in Delta0, lengths in clean xi0; omega/weights are positive
Matsubara nodes/weights in those units. No spatial solver or Riccati transfer
is used. The angular polar axis is the background current direction (y).

For H=E G, g.g=1, the normalized matrix transport equation gives
K dh = [4E(dh-g(g.dh)) + 2P(g cross dh)]/(4E**2+P**2),
where P=pi*v.p. The conserving Born vertex solves
<dg> = <K source> + Gamma <K><dg>, a 3x3 system per frequency.

Conventions: https://arxiv.org/html/2606.10420, Eqs.1-5;
Born self-energy: https://arxiv.org/abs/1202.5513, Sec.II.
"""
import math
import numpy as np


def equilibrium(gap,q,gamma,omega):
    """Real homogeneous frequency/anomalous self-energies, analytic angles."""
    energy=math.hypot(omega,gap)
    s=omega*(1+gamma/energy);d=gap*(1+gamma/energy)
    if q==0:return s,d
    flow=math.pi*q/2
    for _ in range(50):
        z=s+1j*flow;e=np.sqrt(z*z+d*d);a=np.arcsinh(z/d)
        g=e.imag/flow;f=d*a.imag/flow
        r=s-omega-gamma*g;t=d-gap-gamma*f
        if max(abs(r),abs(t))<2e-12*(1+gamma):return s,d
        gs=(z/e).imag/flow;gd=(d/e).imag/flow
        fs=d*(1/e).imag/flow;fd=a.imag/flow-gs
        aa=1-gamma*gs;bb=-gamma*gd;cc=-gamma*fs;dd=1-gamma*fd
        det=aa*dd-bb*cc
        s-=(dd*r-bb*t)/det;d-=(aa*t-cc*r)/det
        if min(s,d)<=0:raise RuntimeError('Nonpositive homogeneous self-energy.')
    raise RuntimeError('Homogeneous Born reference did not converge.')


def response(gap,q,gamma,omega,weights,bulk,normal_wave,parallel_wave,
             polar=64,azimuths=32):
    """Rows: gap residual, phase residual, jx, jy; columns: delta gap,Qx,Qy.

    Sources are plane-wave amplitudes with wave vector (normal_wave,
    parallel_wave). For a specular film's reflected real basis, Qx changes
    sign, jx has a minus-sine depth profile, and other rows have cosine
    profiles. This is a homogeneous kernel benchmark, not a stack Bsh solver.
    """
    omega=np.asarray(omega,dtype=float);weights=np.asarray(weights,dtype=float)
    scalars=np.array([gap,q,gamma,bulk,normal_wave,parallel_wave])
    if (not np.isfinite(scalars).all() or min(gap,bulk)<=0 or gamma<0
        or omega.ndim!=1 or weights.shape!=omega.shape or not len(omega)
        or not np.isfinite(omega).all() or not np.isfinite(weights).all()
        or min(omega)<=0 or min(weights)<=0 or polar<2 or azimuths<4):
        raise ValueError('Positive finite gap/frequencies/weights and nonnegative rate required.')
    vy,wm=np.polynomial.legendre.leggauss(polar)
    phi=2*math.pi*(np.arange(azimuths)+.5)/azimuths
    yy=np.broadcast_to(vy[:,None],(polar,azimuths)).ravel()
    xx=(np.sqrt(1-vy[:,None]**2)*np.cos(phi)).ravel()
    weight=np.broadcast_to(wm[:,None]/(2*azimuths),(polar,azimuths)).ravel()
    momentum=math.pi*(normal_wave*xx+parallel_wave*yy)
    source=np.zeros((len(xx),3,3),complex)
    source[:,0,0]=1
    source[:,2,1]=1j*math.pi*xx/2;source[:,2,2]=1j*math.pi*yy/2
    result=np.zeros((4,3))
    for om,frequency_weight in zip(omega,weights):
        s,d=equilibrium(gap,q,gamma,om)
        z=s+1j*math.pi*q*yy/2;energy=np.sqrt(z*z+d*d)
        g=np.zeros((len(xx),3),complex);g[:,0]=d/energy;g[:,2]=z/energy
        cross=np.zeros((len(xx),3,3),complex)
        cross[:,0,1]=-g[:,2];cross[:,1,0]=g[:,2]
        cross[:,1,2]=-g[:,0];cross[:,2,1]=g[:,0]
        kernel=(4*energy[:,None,None]*(np.eye(3)-np.einsum('vi,vj->vij',g,g))
                +2*momentum[:,None,None]*cross)/(
                    4*energy[:,None,None]**2+momentum[:,None,None]**2)
        average=np.einsum('v,vij->ij',weight,kernel)
        rhs=np.einsum('v,vij,vjc->ic',weight,kernel,source)
        mean=np.linalg.solve(np.eye(3)-gamma*average,rhs)
        dg=np.einsum('vij,vjc->vic',kernel,source+gamma*mean)
        result[0]-=frequency_weight*mean[0].real
        result[0,0]+=frequency_weight/math.hypot(om,bulk)
        result[1]-=frequency_weight*mean[1].imag
        for row,velocity in [(2,xx),(3,yy)]:
            result[row]-=math.sqrt(6)*frequency_weight*np.einsum(
                'v,v,vc->c',weight,velocity,dg[:,2,:].imag)
    return result
