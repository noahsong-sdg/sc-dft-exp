"""Independent homogeneous dirty-limit Matsubara/Usadel reference.

Kubo, Supercond. Sci. Technol. 34, 045006 (2021), doi:10.1088/1361-6668/abdedd.
Gamma= hbar/(2 tau Delta0); alpha=pi^2 q^2/(12 Gamma), lengths in clean xi0.
This is an equilibrium reference, not a Nam AC conductivity implementation.
"""
import math


def uniform(gap,q,ratio,gamma,frequencies,bulk,wave=0.):
    if gamma<=0 or gap<=0 or (wave and q):
        raise ValueError('Dirty reference requires positive gap/rate; finite-wave check is at zero current.')
    factor=2*ratio*math.exp(.5772156649015329)
    diffusion=math.pi**2/(12*gamma);alpha=diffusion*q*q
    result=dict(residual=0.,current=0.,gap_tangent=0.,current_tangent=0.,q_gap_tangent=0.)
    coefficient=-math.sqrt(6)*math.pi/(6*gamma)
    for index in range(frequencies):
        omega=(index+.5)*factor;low=0.;high=math.pi/2
        for _ in range(60):
            theta=(low+high)/2;f=math.sin(theta);g=math.cos(theta)
            if omega*f+alpha*f*g-gap*g>0:high=theta
            else:low=theta
        denominator=omega*g+alpha*(g*g-f*f)+gap*f
        theta_q=-2*diffusion*q*f*g/denominator
        result['residual']+=factor*(gap/math.hypot(omega,bulk)-f)
        result['current']+=factor*coefficient*q*f*f
        result['gap_tangent']+=factor*(1/math.hypot(omega,bulk)-g*g/(denominator+diffusion*wave*wave))
        result['current_tangent']+=factor*coefficient*(f*f+2*q*f*g*theta_q)
        result['q_gap_tangent']-=factor*g*theta_q
    return result


def nam_static_stiffness(gap,ratio,gamma):
    """Zero-frequency dirty-limit stiffness, infinite Matsubara sum."""
    temperature=ratio*math.exp(.5772156649015329)/math.pi
    return -math.sqrt(6)*math.pi**2*gap/(12*gamma)*math.tanh(gap/(2*temperature))
