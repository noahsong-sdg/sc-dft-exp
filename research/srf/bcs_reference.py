"""Independent equilibrium weak-coupling Bc(T)/Bc(0) normalization checks.

The gap is supplied in Delta(0) units and must be the equilibrium bulk gap.
An arbitrary non-self-consistent gap does not define a thermodynamic Bc.
"""
import math


def matsubara_field_ratio(temperature_ratio, gap, frequencies=8192):
    t = temperature_ratio*math.exp(.5772156649015329)/math.pi
    total = 0.0
    for n in range(frequencies):
        omega = (2*n+1)*math.pi*t
        s = math.hypot(omega,gap)
        total += (gap*gap/(s+omega))**2/s
    return math.sqrt(4*math.pi*t*total)


def free_energy_field_ratio(temperature_ratio, gap, intervals=4096):
    """Real-energy quasiparticle free energy, independent of Matsubara truncation."""
    t = temperature_ratio*math.exp(.5772156649015329)/math.pi
    upper = max(8,40*t)
    h = upper/intervals
    def integrand(energy):
        return math.log1p(math.exp(-math.hypot(energy,gap)/t))
    integral = h/3*(integrand(0)+integrand(upper)+sum(
        (4 if i % 2 else 2)*integrand(i*h) for i in range(1,intervals)))
    condensation = gap*gap*(1-2*math.log(gap))+8*t*integral-2*math.pi**2*t*t/3
    return math.sqrt(condensation)
