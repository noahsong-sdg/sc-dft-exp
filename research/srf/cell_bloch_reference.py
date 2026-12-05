"""Homogeneous zero-current Born cell dispersion, derived from one-cell transfer.

For a cell source S_j proportional to exp(i*k*j*h), integrate
(pi*mu/2)*df/dx + (E+Gamma)*f = S_j exactly within a cell and
impose f(x+h)=exp(i*k*h)*f(x). Average over the cell and both
velocity signs, then solve the scalar conserving Born vertex.
This predicts the existing piecewise-constant discretization; it does not
modify production physics or approximate an inhomogeneous threshold.
"""
import numpy as np


def gradient(gap, gamma, omega, weights, wave, width, polar=8):
    if min(gap, wave, width) <= 0 or gamma < 0:
        raise ValueError('Positive gap, wave, width and nonnegative scattering required')
    omega, weights = np.asarray(omega), np.asarray(weights)
    energy = np.hypot(omega, gap)
    total = energy+gamma
    mu, wm = np.polynomial.legendre.leggauss(polar)
    mu, wm = (mu+1)/2, wm/2
    optical = 2*total[:, None]*width/(np.pi*mu)
    decay = np.exp(-optical)
    one_cos = 2*np.sin(wave*width/2)**2
    # Loss from the zero-wave angular response, avoiding cancellation A(0)-A(k).
    loss = np.sum(wm*one_cos*(-np.expm1(-2*optical))/(
        optical*((-np.expm1(-optical))**2+2*decay*one_cos)), axis=1)
    # A_h=(1-loss)/(E+Gamma); eliminate Gamma*A_h without subtracting close values.
    difference = omega**2/energy**3 * total*loss/(energy+gamma*loss)
    return float(np.dot(weights, difference)/wave**2)
