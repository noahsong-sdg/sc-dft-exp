"""Independent homogeneous Usadel bulk threshold, B/Bc(0), kappa->infinity.

Kubo arXiv:2006.12003: solve the gap/Usadel equations, maximize current,
then use the Maxwell first integral (Eq.17). No Born or cell solver imported.
u=q/sqrt(Gamma), alpha=pi^2*u^2/12. The shared discrete Matsubara rule is
an integration choice, not a shared transport/equilibrium implementation.
"""
import math
import numpy as np


def state(u, ratio, nodes, weights, bulk):
    factor = 2*ratio*math.exp(.5772156649015329)
    omega, weight = factor*(nodes+.5), factor*weights
    alpha = math.pi**2*u*u/12
    gap = bulk
    for _ in range(15):
        theta = np.arctan(gap/omega)
        for _ in range(20):
            f, g = np.sin(theta), np.cos(theta)
            residual = omega*f+alpha*f*g-gap*g
            denominator = omega*g+alpha*(g*g-f*f)+gap*f
            if max(abs(residual)) < 2e-13:
                break
            theta -= residual/denominator
            if min(theta) <= 0 or max(theta) >= math.pi/2:
                raise RuntimeError('Usadel angle left physical branch')
        else:
            raise RuntimeError('Usadel angle did not converge')
        residual = float(np.dot(weight, gap/np.hypot(omega, bulk)-f))
        if abs(residual) < 2e-12:
            current = -math.sqrt(6)*math.pi/6*u*np.dot(weight, f*f)
            return dict(u=u, gap=gap, residual=residual, current=float(current))
        derivative = np.dot(weight, 1/np.hypot(omega, bulk)-g*g/denominator)
        gap -= residual/derivative
        if not .3*bulk < gap <= 1.001*bulk:
            raise RuntimeError('Usadel gap left superconducting bracket')
    raise RuntimeError('Usadel gap did not converge')


def threshold(ratio, nodes, weights, bulk, integral_order=32):
    low, high = .25, .65
    fraction = (math.sqrt(5)-1)/2
    left, right = high-fraction*(high-low), low+fraction*(high-low)
    a, b = state(left, ratio, nodes, weights, bulk), state(right, ratio, nodes, weights, bulk)
    for _ in range(38):
        if a['current'] < b['current']:
            high, right, b = right, left, a
            left = high-fraction*(high-low)
            a = state(left, ratio, nodes, weights, bulk)
        else:
            low, left, a = left, right, b
            right = low+fraction*(high-low)
            b = state(right, ratio, nodes, weights, bulk)
    critical = state((low+high)/2, ratio, nodes, weights, bulk)
    x, w = np.polynomial.legendre.leggauss(integral_order)
    current = np.array([state(float(u), ratio, nodes, weights, bulk)['current']
                        for u in (x+1)*critical['u']/2])
    field2 = -2*math.pi/math.sqrt(6)*critical['u']/2*np.dot(w, current)
    return dict(critical=critical, u_bracket=[low, high],
                field_over_bc0=float(np.sqrt(field2)), integral_order=integral_order)
