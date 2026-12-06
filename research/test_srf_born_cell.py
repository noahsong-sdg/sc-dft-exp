"""Independent controls for cell-integrated, specular Born transport."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch
import numpy as np


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).parent/'srf'/(name+'.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module

cell=load('born_cell');fourier=load('fourier_born_reference');film=load('cell_film')


class CellBornTests(unittest.TestCase):
    def test_accepted_born_trial_tangent_is_not_recomputed(self):
        calls = []
        bare = cell._bare
        def traced(*args, **kwargs):
            calls.append(np.array(args[4], copy=True))
            return bare(*args, **kwargs)
        with patch.object(cell, '_bare', side_effect=traced):
            result = cell.frequency([.8,.9,.95], [1.1,.7,.2], [.1,.3,.7], .31, 3., 0., 4, 8)
        self.assertGreater(result['iterations'], 0)
        self.assertEqual(len(calls), result['iterations']+1)
        self.assertFalse(any(np.array_equal(a,b) for a,b in zip(calls,calls[1:])))
        self.assertLess(result['residual'], 8e-12)

    def test_rejected_born_trial_is_never_reused_as_accepted(self):
        args = ([.8,.9,.95], [1.1,.7,.2], [.1,.3,.7], .31, 3., .5, 4, 8)
        expected = cell.frequency(*args)
        bare = cell._bare
        calls = 0
        def reject_first_trial(*values, **kwargs):
            nonlocal calls
            result = bare(*values, **kwargs)
            calls += 1
            if calls == 2:
                result = (np.zeros_like(result[0]), *result[1:])
            return result
        with patch.object(cell, '_bare', side_effect=reject_first_trial):
            measured = cell.frequency(*args)
        for name in ['mean','sigma','response','phase','jx','jy','current']:
            np.testing.assert_allclose(measured[name], expected[name], atol=3e-11, rtol=3e-10)
        self.assertLess(measured['residual'], 8e-12)

    def test_failed_born_trials_still_raise(self):
        bare = cell._bare
        calls = 0
        def reject_trials(*args, **kwargs):
            nonlocal calls
            result = bare(*args, **kwargs)
            calls += 1
            return result if calls == 1 else (np.zeros_like(result[0]), *result[1:])
        with patch.object(cell, '_bare', side_effect=reject_trials):
            with self.assertRaisesRegex(cell.BornConvergenceError, 'line search'):
                cell.frequency([.8,.9,.95], [1.1,.7,.2], [.1,.3,.7], .31, 3., 0., 4, 8)

    def test_high_rate_current_carrying_state_reaches_born_tolerance(self):
        gap, q, omega, gamma = .6714499829149035, 8.221921916437788, .1830546651823259, 160.
        r = cell.frequency([gap], [q], [.7], omega, gamma, 0., 16, 32)
        s, d = fourier.equilibrium(gap, q, gamma, omega)
        flow = np.pi*q/2
        z = s+1j*flow
        expected = [d*np.arcsinh(z/d).imag/flow, 0., np.sqrt(z*z+d*d).imag/flow]
        np.testing.assert_allclose(r['mean'][:, 0].real, expected, atol=3e-11, rtol=3e-10)
        self.assertLess(r['residual'], 2e-12*(1+gamma))

    def test_reflected_azimuth_fold_matches_full_rule_and_odd_unpaired_point(self):
        def full_angles(polar,azimuths):
            mu,w=np.polynomial.legendre.leggauss(polar)
            mu=np.repeat((mu+1)/2,azimuths)
            indices=np.arange(azimuths)
            phi=np.tile(2*np.pi*(indices+.5)/azimuths,polar)
            vy=np.sqrt(1-mu*mu)*np.cos(phi)
            vy[np.tile(((4*indices+2)%(2*azimuths))==azimuths,polar)]=0
            return mu,vy,np.repeat(w/(4*azimuths),azimuths)
        for azimuths in [5,6,8,9]:
            mu,vy,w=cell.angles(4,azimuths)
            self.assertEqual(len(mu),4*((azimuths+1)//2))
            self.assertAlmostEqual(sum(w),.5,places=14)
            self.assertTrue(np.all(w>0))
            for gamma in [0.,3.]:
                for wave in [0.,.17]:
                    args=([.81,.89,.97],[1.2,.65,.14],[.08,.31,.91],.23,gamma,wave,4,azimuths)
                    measured=cell.frequency(*args)
                    with patch.object(cell,'angles',side_effect=full_angles):
                        expected=cell.frequency(*args)
                    for name in ['mean','sigma','response','phase','jx','jy','current']:
                        np.testing.assert_allclose(measured[name],expected[name],atol=3e-11,rtol=3e-10)

    def test_finite_current_fourier_reference_clean_and_dirty(self):
        for gamma in [0.,3.095321319166544]:
            q=.4 if gamma==0 else 1.23
            r=cell.frequency([.83],[q],[.7],.31,gamma,.5,32,48)
            expected=fourier.response(.83,q,gamma,[.31],[1.],1.,0.,.5,80,64)
            measured=np.array([-r['response'][0,0].real,r['phase'][0],r['jx'][0],r['jy'][0]])
            expected[0,0]-=1/np.hypot(.31,1.)
            np.testing.assert_allclose(measured,expected[:,[0,2]],atol=2e-9,rtol=2e-8)

    def test_nonuniform_full_cell_ward_including_surface_cells(self):
        gap=np.array([.8,.9,.95]);h=np.array([.07,.31,.82])
        for gamma in [0.,3.,30.]:
            for wave in [0.,.5]:
                r=cell.frequency(gap,[1.1,.7,.2],h,.3,gamma,wave,4,8)
                defect=np.diff(r['jx'],axis=0)/h[:,None]-wave*r['jy']
                expected=2*np.sqrt(6)/np.pi*gap[:,None]*r['phase']
                np.testing.assert_allclose(defect,expected,atol=5e-11,rtol=5e-10)
                np.testing.assert_allclose(r['jx'][[0,-1]],0.,atol=5e-13)
                self.assertLess(r['flux_jump'],2e-13)

    def test_reconverged_background_finite_difference(self):
        gap=np.array([.8,.9,.95]);q=np.array([1.1,.7,.2]);h=[.2,.4,.6]
        r=cell.frequency(gap,q,h,.3,3.,0.,4,8);eps=1e-5
        for col in [0,1,2,5,6,7]:
            results=[]
            for direction in [1,-1]:
                dg=gap.copy();dq=q.copy()
                if col<3:dg[col]+=direction*eps
                else:dq[col-5]+=direction*eps
                results.append(cell.frequency(dg,dq,h,.3,3.,0.,4,8))
            derivative=(results[0]['mean']-results[1]['mean'])/(2*eps)
            np.testing.assert_allclose(derivative,r['response'][:,:,col],atol=2e-9,rtol=2e-8)
            current=(results[0]['current']-results[1]['current'])/(2*eps)
            np.testing.assert_allclose(current,r['jy'][:,col],atol=2e-9,rtol=2e-8)

    def test_exact_mean_against_independent_spatial_quadrature(self):
        # Clean case: integrate pointwise normalized Riccati solutions, no
        # integrated transport identity or mean formula used in the reference.
        gap=np.array([.7,.9]);q=np.array([.8,.2]);h=np.array([.21,.6])
        mu,vy,wt=cell.angles(4,8);omega=.3
        d=np.broadcast_to(gap[:,None],(2,len(mu)))
        z=omega+1j*np.pi*q[:,None]*vy/2;e=np.sqrt(d*d+z*z)
        a,b=cell._orbit(d,z,e,h,mu)
        points,weights=np.polynomial.legendre.leggauss(60)
        expected=np.zeros((3,2),complex)
        for i in range(2):
            for t,w in zip((points+1)*h[i]/2,weights/2):
                av=cell._map(a[i],d[i],z[i],e[i],t,mu)
                bv=cell._map(b[i+1],d[i],z[i],e[i],h[i]-t,mu)
                g=cell._green(av,bv,np.zeros((len(mu),0)),np.zeros((len(mu),0)))[0]
                opposite=cell._green(bv,av,np.zeros((len(mu),0)),np.zeros((len(mu),0)))[0]
                expected[:,i]+=w*np.einsum('v,vi->i',wt,g+opposite)
        measured=cell.frequency(gap,q,h,omega,0.,0.,4,8)['mean']
        np.testing.assert_allclose(measured,expected,atol=3e-13)

    def test_normal_limit_and_anderson_theorem(self):
        for gamma in [0.,3.,100.]:
            r=cell.frequency([0.,0.],[.8,.2],[.1,.9],.3,gamma,.5,4,8)
            np.testing.assert_allclose(r['current'],0.,atol=1e-14)
            np.testing.assert_allclose(r['jy'][:,3:],0.,atol=2e-12)
            r=cell.frequency([.8],[0.],[.7],.3,gamma,0.,4,8)
            np.testing.assert_allclose(r['mean'][:,0],[.8/np.hypot(.3,.8),0.,.3/np.hypot(.3,.8)],atol=2e-12)

    def test_dirty_static_nam_frequency_limit(self):
        # At q=0 the dirty-frequency stiffness is -sqrt(6)*pi*f^2/(6 Gamma).
        errors=[]
        for gamma in [30.,100.,300.]:
            r=cell.frequency([.8],[0.],[.7],.3,gamma,0.,8,16)
            target=-np.sqrt(6)*np.pi/(6*gamma)*.8**2/(.8**2+.3**2)
            errors.append(abs(r['jy'][0,1]/target-1))
        self.assertLess(errors[-1],.004)
        self.assertLess(errors[-1],errors[0]/8)

    def test_magnetic_closure_checks_all_phase_cells(self):
        h=np.array([.1,.4,.8]);gap=np.array([.8,.9,.95])
        r=cell.evaluate(gap,[1.1,.7,.2],h,.2,3.,(np.arange(8),np.ones(8)),1.,.5,4,8)
        result=film.forced_response(r,h,gap,.5,.1)
        self.assertLess(result['ward_defect'],2e-11)
        self.assertLess(result['phase_closure_defect'],2e-11)
        np.testing.assert_allclose(result['phase'][1:],0.,atol=2e-11)
        self.assertGreater(abs(result['phase'][0]),.1)  # forcing is not a zero mode

    def test_background_and_fixed_boundary_jacobian_path(self):
        h=np.array([.1,.4,.8]);rule=(np.arange(8),np.ones(8))
        def evaluate(gap,q,wave):return cell.evaluate(gap,q,h,.2,3.,rule,1.,wave,4,8)
        r=film.background(evaluate,h,.1,.2,-.03,np.r_[np.ones(3),[.24,.23,.21]])
        self.assertLess(r['history'][-1],2e-9)
        self.assertLess(abs(r['q'][-1]+h[-1]*(-.03)/2-.2),1e-12)
        np.testing.assert_allclose(r['response']['gap'],0.,atol=2e-9)

    def test_characteristic_tangent_against_independent_rk4(self):
        d=.93;z=.7+.2j;mu=.4;beta=.37;width=.19;v=.21+.03j
        state=np.array([v,0j,0j,0j])
        def rhs(y):
            a=y[0];rate=(-2*z-2*d*a)/(np.pi*mu)-1j*beta
            return np.r_[(d-2*z*a-d*a*a)/(np.pi*mu),
                rate*y[1:]+np.array([-2*a,1-a*a,-1j*(1+a*a)])/(np.pi*mu)]
        step=width/500
        for _ in range(500):
            k1=rhs(state);k2=rhs(state+step*k1/2)
            k3=rhs(state+step*k2/2);k4=rhs(state+step*k3)
            state+=step*(k1+2*k2+2*k3+k4)/6
        _,f1,f2,f0=cell._transfer(np.array([v]),np.array([d]),np.array([z]),
            np.array([np.sqrt(d*d+z*z)]),width,np.array([mu]),np.array([beta]))
        np.testing.assert_allclose(state[1:],[f0[0],f1[0],f2[0]],atol=2e-13)

    def test_finite_wave_mean_against_pointwise_tangent_quadrature(self):
        gap=np.array([.7,.9]);q=np.array([.5,.2]);h=np.array([.07,.13]);wave=.5;n=2
        mu,vy,wt=cell.angles(4,8);size=len(mu);omega=.3;columns=5*n-1
        d=np.broadcast_to(gap[:,None],(n,size));z=omega+1j*np.pi*q[:,None]*vy/2;e=np.sqrt(d*d+z*z)
        a,b=cell._orbit(d,z,e,h,mu)
        al,ar=cell._tangent(a,b,d,z,e,h,mu,vy,wave,1)
        bl,br=cell._tangent(a,b,d,z,e,h,mu,vy,wave,-1)
        points,weights=np.polynomial.legendre.leggauss(50)
        expected=np.zeros((3,n,columns),complex)
        def propagate(value,derivative,i,distance,charge):
            t,f1,f2,f0=cell._transfer(value,d[i],z[i],e[i],distance,mu,charge*wave*vy/mu)
            tangent=t[:,None]*derivative
            tangent[:,i]+=f0;tangent[:,n+i]+=f1;tangent[:,2*n+i]+=charge*f2
            tangent[:,4*n-1+i]+=f0*1j*np.pi*vy/2
            return cell._map(value,d[i],z[i],e[i],distance,mu),tangent
        for i in range(n):
            for x,w in zip((points+1)*h[i]/2,weights/2):
                for side,sign in [(0,1),(1,-1)]:
                    av,da=propagate((a if sign==1 else b)[i if sign==1 else i+1],
                        (al if sign==1 else ar)[side,i],i,x if sign==1 else h[i]-x,1)
                    bv,db=propagate((b if sign==1 else a)[i+1 if sign==1 else i],
                        (br if sign==1 else bl)[1-side,i],i,h[i]-x if sign==1 else x,-1)
                    dg=cell._green(av,bv,da,db)[1]
                    expected[:,i]+=w*np.einsum('v,vic->ic',wt,dg)
        external=np.r_[np.arange(n,2*n),np.arange(3*n,5*n-1)]
        measured=cell.frequency(gap,q,h,omega,0.,wave,4,8)['response']
        np.testing.assert_allclose(measured,expected[:,:,external],atol=5e-12)

    def test_clean_high_current_angular_refinement(self):
        target=fourier.response(.83,1.23,0.,[.31],[1.],1.,0.,.5,256,128)
        target[0,0]-=1/np.hypot(.31,1.)
        errors=[]
        for polar,azimuths in [(24,32),(48,64),(96,128)]:
            r=cell.frequency([.83],[1.23],[.7],.31,0.,.5,polar,azimuths)
            value=np.array([-r['response'][0,0].real,r['phase'][0],r['jx'][0],r['jy'][0]])
            errors.append(float(np.max(abs(value-target[:,[0,2]]))))
        self.assertGreater(errors[0],1e-3)
        self.assertLess(errors[1],errors[0]/500)
        self.assertLess(errors[-1],2e-10)

    def test_input_boundaries(self):
        for args in [([.8],[0.],[-1.],.3,3.),([.8],[0.],[1.],0.,3.),([.8],[0.],[1.],.3,-1.)]:
            with self.assertRaises(ValueError):cell.frequency(*args)


if __name__=='__main__':unittest.main()
