"""Thermodynamic action controls independent of the cell-response tangent."""
import importlib.util
from pathlib import Path
import unittest
import numpy as np

ROOT=Path(__file__).parent/'srf'
def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+'.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module

energy=load('fourier_born_reference');cell=load('born_cell')
BETA=np.pi/(2*np.sqrt(6))


class EnergyReferenceTests(unittest.TestCase):
    def test_uniform_normal_anderson_and_current_reversal_limits(self):
        omega=np.array([.17,.51,1.4,4.,12.]);weights=np.array([.34,.34,.8,2.,7.])
        expected=np.dot(weights,.83**2/(2*np.hypot(omega,1.))-.83**2/(np.hypot(omega,.83)+omega))
        for gamma in [0.,3.,30.]:
            self.assertEqual(energy.free_energy(0.,.4,gamma,omega,weights,1.),0.)
            self.assertAlmostEqual(energy.free_energy(.83,0.,gamma,omega,weights,1.),expected,places=12)
            self.assertAlmostEqual(energy.free_energy(.83,.4,gamma,omega,weights,1.),
                                   energy.free_energy(.83,-.4,gamma,omega,weights,1.),places=12)

    def test_uniform_energy_curvature_matches_conserving_response(self):
        omega=np.array([.17,.51,1.4,4.,12.]);weights=np.array([.34,.34,.8,2.,7.]);step=5e-4
        for gamma,q in [(0.,.4),(3.095321319166544,1.23),(30.,2.)]:
            x=np.array([.83,q]);fun=lambda x:energy.free_energy(*x,gamma,omega,weights,1.)
            r=energy.response(*x,gamma,omega,weights,1.,0.,0.,96,8)
            expected=np.array([[r[0,0],r[0,2]],[-BETA*r[3,0],-BETA*r[3,2]]])
            approximations=[];center=fun(x)
            for spacing in [2*step,step]:
                measured=np.zeros((2,2))
                for i,ei in enumerate(np.eye(2)*spacing):
                    measured[i,i]=(fun(x+ei)-2*center+fun(x-ei))/spacing**2
                    for j,ej in enumerate((np.eye(2)*spacing)[:i]):
                        measured[i,j]=measured[j,i]=(fun(x+ei+ej)-fun(x+ei-ej)-fun(x-ei+ej)+fun(x-ei-ej))/(4*spacing**2)
                approximations.append(measured)
            extrapolated=(4*approximations[1]-approximations[0])/3
            np.testing.assert_allclose(extrapolated,expected,atol=1e-7,rtol=2e-7)

    def test_uniform_transfer_trace_matches_scalar_energy(self):
        h=np.array([.1,.3,.8])
        for gamma,q in [(0.,.4),(3.,1.23)]:
            gap=np.full(3,.83);flow=np.full(3,q)
            r=cell.frequency(gap,flow,h,.31,gamma,0.,24,48)
            measured=energy.specular_free_energy(gap,flow,h,.31,gamma,r['sigma'],1.,24,48)
            expected=sum(h)*energy.free_energy(.83,q,gamma,[.31],[1.],1.)
            self.assertAlmostEqual(measured,expected,places=10)

    def test_nonuniform_trace_gradient_and_born_stationarity(self):
        h=np.array([.1,.3,.8]);x=np.r_[[.8,.9,.95],[.4,.2,.1]];step=1e-5
        for gamma in [0.,3.]:
            def fun(x):
                r=cell.frequency(x[:3],x[3:],h,.31,gamma,0.,8,16)
                return energy.specular_free_energy(x[:3],x[3:],h,.31,gamma,r['sigma'],1.,8,16)
            r=cell.frequency(x[:3],x[3:],h,.31,gamma,0.,8,16)
            expected=np.r_[h*(x[:3]/np.hypot(.31,1.)-r['mean'][0].real),-BETA*h*r['current']]
            measured=[(fun(x+step*e)-fun(x-step*e))/(2*step) for e in np.eye(6)]
            np.testing.assert_allclose(measured,expected,atol=2e-9,rtol=2e-8)
            if gamma:
                for i in range(6):
                    direction=np.eye(6)[i].reshape(2,3)*step
                    plus=energy.specular_free_energy(x[:3],x[3:],h,.31,gamma,r['sigma']+direction,1.,8,16)
                    minus=energy.specular_free_energy(x[:3],x[3:],h,.31,gamma,r['sigma']-direction,1.,8,16)
                    self.assertLess(abs((plus-minus)/(2*step)),2e-9)

    def test_frozen_self_energy_fails_the_curvature_control(self):
        h=np.array([.1,.3,.8]);gap=np.array([.8,.9,.95]);q=np.array([.4,.2,.1]);step=5e-4
        base=cell.frequency(gap,q,h,.31,3.,0.,8,16)
        expected=h[0]*(1/np.hypot(.31,1.)-base['response'][0,0,0].real)
        errors=[]
        for freeze in [False,True]:
            values=[]
            for change in [-step,0.,step]:
                g=gap.copy();g[0]+=change
                sigma=base['sigma'] if freeze else cell.frequency(g,q,h,.31,3.,0.,8,16)['sigma']
                values.append(energy.specular_free_energy(g,q,h,.31,3.,sigma,1.,8,16))
            errors.append(abs((values[0]-2*values[1]+values[2])/step**2-expected))
        self.assertLess(errors[0],3e-8)
        self.assertGreater(errors[1],1e-3)

    def test_energy_domain_boundaries(self):
        for gap,gamma,omega,weights in [(-1.,0.,[1.],[1.]),(1.,-1.,[1.],[1.]),
                                      (1.,0.,[0.],[1.]),(1.,0.,[1.],[-1.])]:
            with self.assertRaises(ValueError):energy.free_energy(gap,.1,gamma,omega,weights,1.)
        for sigma in [np.zeros((2,2)),np.ones((2,1))]:
            with self.assertRaises(ValueError):energy.specular_free_energy([1.],[.1],[1.],.3,0.,sigma,1.)


if __name__=='__main__':unittest.main()
