"""Independent cell integration, half-space regression, and interface derivatives."""
import ctypes
import importlib.util
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import warnings
import numpy as np

SPEC=importlib.util.spec_from_file_location('stability',Path(__file__).parent/'srf/stability.py')
stability=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(stability)


class StabilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory(prefix='srf-tangent-tests-')
        cls.library=Path(cls.tmp.name)/'response.so'
        libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
        subprocess.run(['gfortran','-O2','-Wall','-Wextra','-Werror','-ffree-line-length-132','-fcheck=all','-shared','-fPIC',
            '-J',cls.tmp.name,str(Path(__file__).parent/'srf/response.f90'),'-o',str(cls.library),*libraries],
            check=True,capture_output=True,text=True)
        cls.transport=stability.Transport(cls.library,4,16)

    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()

    def test_quadrature_validation_preserves_stale_receipt(self):
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            root=Path(__file__).parent/'srf'
            for name in ['quadrature_validation.py','stability.py','bcs_reference.py','gl_reference.py']:
                (target/name).write_bytes((root/name).read_bytes())
            receipt=target/'quadrature_validation.json'
            stale=b'{"old_schema":true,"status":"unfinished"}\n'
            receipt.write_bytes(stale)
            result=subprocess.run([sys.executable,str(target/'quadrature_validation.py')],capture_output=True,text=True)
            self.assertNotEqual(result.returncode,0)
            self.assertIn('Existing receipt retained',result.stderr)
            self.assertEqual(receipt.read_bytes(),stale)

    def test_constrained_native_zero_field_spectra(self):
        model=stability.HalfSpace(self.transport,12,grading=2)
        profile=model.solve(0)
        for wave in [0,.5]:
            result=model.eigenmodes(profile,wave)
            self.assertLess(result['backward_errors'].max(),1e-13)
            self.assertLess(result['constraint_error'],1e-10)
            self.assertGreater(result['values'].real.min(),0)
            # Collocation is non-Hermitian: complex modes must remain explicit,
            # not be discarded to manufacture a physical Hessian criterion.
            self.assertTrue(np.isfinite(result['values']).all())
        with self.assertRaisesRegex(NotImplementedError,'two-surface'):
            stability.Film(self.transport,12).eigenmodes(profile,.5)

    def test_finite_wave_current_matches_homogeneous_angular_kernel(self):
        # Linearized homogeneous Eilenberger equations at fixed real gap:
        # delta g = i*pi/2 * Delta^2*(v.Q)/(E*(E^2+(pi*v.p/2)^2)).
        # Reflection extends Qy as cos(px*x), Qx as sin(px*x).
        length=8.;px=math.pi/length;wave=.4;ratio=.2
        delta=stability.bulk_gap(ratio);factor=2*ratio*math.exp(stability.GAMMA)
        mu,wm=np.polynomial.legendre.leggauss(32)
        phi=2*math.pi*(np.arange(64)+.5)/64
        vx=np.broadcast_to(mu[:,None],(32,64))
        vy=np.sqrt(1-mu[:,None]**2)*np.cos(phi)
        weight=np.broadcast_to(wm[:,None]/128,(32,64))
        kernel=np.zeros((2,2))
        for iw in range(64):
            energy=math.hypot(factor*(iw+.5),delta)
            response=math.sqrt(6)*math.pi/2*factor*delta**2/(energy*(energy**2+(math.pi/2*(px*vx+wave*vy))**2))
            for i,a in enumerate([vx,vy]):
                for j,b in enumerate([vx,vy]):
                    kernel[i,j]+=np.sum(weight*response*a*b)
        errors=[]
        for cells in [16,32,64]:
            x=np.linspace(0,length,cells+1);size=cells+1
            transport=stability.Transport(self.library,8,64,azimuths=16)
            _,_,_,jx,jy,_=transport.evaluate(np.full(size,delta),np.zeros(size),length,ratio,wave,True,x)
            direction=np.r_[np.zeros(2*size),np.cos(px*x)]
            expected_x=kernel[0,1]*np.sin(px*x)
            expected_y=-kernel[1,1]*np.cos(px*x)
            errors.append(max(np.max(abs(np.einsum('ij,j->i',jx,direction)-expected_x)),
                              np.max(abs(np.einsum('ij,j->i',jy,direction)-expected_y))))
        self.assertLess(errors[1],errors[0]/3)
        self.assertLess(errors[2],errors[1]/3)
        self.assertLess(errors[2],5e-4)

    def test_mu_gauss_legendre_moments(self):
        pointer=ctypes.POINTER(ctypes.c_double)
        quadrature=self.transport.library.mu_quadrature
        quadrature.argtypes=[ctypes.c_int,pointer,pointer]
        for n in [1,2,12,16,24]:
            nodes=np.empty(n);weights=np.empty(n)
            quadrature(n,nodes.ctypes.data_as(pointer),weights.ctypes.data_as(pointer))
            expected,w=np.polynomial.legendre.leggauss(n)
            np.testing.assert_allclose(nodes,(expected+1)/2,atol=2e-15,rtol=0)
            np.testing.assert_allclose(weights,w/2,atol=2e-15,rtol=0)
            self.assertTrue(np.all((nodes>0)&(nodes<1)))
            self.assertTrue(np.all(weights>0))
            for degree in range(2*n):
                self.assertAlmostEqual(float(np.sum(weights*nodes**degree)),1/(degree+1),places=13)

    def test_cell_against_independent_runge_kutta(self):
        values=np.array([.2,.03,.9,.4,.35,.6,.5,.3,.8,-1.,1.])
        for normal_sign,rotation in [(-1,1),(1,1),(-1,-1),(1,-1)]:
            values[-2:]=normal_sign,rotation
            output=np.zeros(22)
            pointer=ctypes.POINTER(ctypes.c_double)
            self.transport.library.probe(values.ctypes.data_as(pointer),output.ctypes.data_as(pointer))
            packed=output.view(complex)
            transfer=packed[1:5].reshape((2,2),order='F');source=packed[5:].reshape((2,3),order='F')
            v=complex(*values[:2]);d,q,omega,mu,vy,h,k,sgn,rot=values[2:]
            eta,V,W=.2,-.3,.15;initial=np.array([.07+.02j,-.03+.01j])
            state=np.r_[v,initial];w=omega+1j*math.pi*vy*q/2
            def rhs(y):
                v,c,s=y
                decay=2*(d*v+w)/(math.pi*mu);beta=rot*k*vy/mu
                return np.array([(d*(1-v*v)-2*w*v)/(math.pi*mu),
                    -decay*c-beta*s+((1-v*v)*eta-1j*math.pi*vy*V*v)/(math.pi*mu),
                    -decay*s+beta*c-1j*sgn*W*v])
            step=h/2000
            for _ in range(2000):
                a=rhs(state);b=rhs(state+step*a/2);c=rhs(state+step*b/2);e=rhs(state+step*c)
                state+=step*(a+2*b+2*c+e)/6
            predicted=np.einsum('ij,j->i',transfer,initial)+np.einsum('ij,j->i',source,[eta,V,W])
            self.assertLess(abs(packed[0]-state[0]),1e-11)
            self.assertLess(np.max(np.abs(predicted-state[1:])),1e-11)

    def test_tangent_against_numeric_profiles_including_film(self):
        x=8*np.expm1(2*np.linspace(0,1,13))/math.expm1(2)
        gap=stability.bulk_gap(.2)*(1-.1*np.exp(-x));q=.8*np.exp(-x)
        dg=np.sin(x);dq=np.cos(x);dg[-1]=dq[-1]=0
        direction=np.r_[dg,np.zeros(13),dq];eps=1e-6
        for film in [False,True]:
            base=self.transport.evaluate(gap,q,8,film=film,coordinates=x)
            plus=self.transport.evaluate(gap+eps*dg,q+eps*dq,8,film=film,coordinates=x)
            minus=self.transport.evaluate(gap-eps*dg,q-eps*dq,8,film=film,coordinates=x)
            for result,matrix in [(0,2),(1,4)]:
                error=(plus[result]-minus[result])/(2*eps)-np.einsum('ij,j->i',base[matrix],direction)
                self.assertLess(np.max(np.abs(error)),1e-7)
            finite=self.transport.evaluate(gap,q,8,wave=.7,film=film,coordinates=x)
            self.assertLess(np.max(np.abs(finite[3][0])),1e-12)
            if film:self.assertLess(np.max(np.abs(finite[3][-1])),1e-10)

    def test_nonuniform_derivatives_and_bulk(self):
        model=stability.HalfSpace(self.transport,12,grading=2)
        first,second=model.first,model.second;x=model.x
        self.assertLess(np.max(np.abs(np.einsum('ij,j->i',first,x*x)-2*x)),1e-12)
        self.assertLess(np.max(np.abs(np.einsum('ij,j->i',second,x*x)-2)),1e-12)
        profile=model.solve(0)
        self.assertLess(np.max(np.abs(profile['gap']-model.bulk)),1e-12)
        self.assertEqual(profile['field'],0)

    def test_stack_jacobian_and_interface(self):
        for grading in [0,2]:
            model=stability.Stack(self.transport,2,6,8,film_grading=grading,substrate_grading=grading)
            profile=model.solve(.8)
            state=profile['state'];direction=np.sin(np.arange(len(state)));eps=1e-6
            base,jac,_=model.assemble(state,.8)
            plus=model.assemble(state+eps*direction,.8)[0]
            minus=model.assemble(state-eps*direction,.8)[0]
            self.assertLess(np.max(np.abs((plus-minus)/(2*eps)-np.einsum('ij,j->i',jac,direction))),1e-6)
            self.assertLess(np.max(np.abs(base)),1e-8)
            self.assertGreater(profile['film']['gap'].min(),0)
            for wave in [0,.5]:
                self.assertTrue(all(np.isfinite(m).all() for m in model.matrices(profile,wave)))

    def test_signature_and_stale_accelerate_flags(self):
        with warnings.catch_warnings():
            warnings.simplefilter('error')
            self.assertEqual(self.transport.signature(np.eye(33))[0],1)
            self.assertEqual(self.transport.signature(np.diag([-1.,2.]))[0],-1)
            self.assertEqual(self.transport.signature(np.zeros((2,2)))[0],0)
            # This contraction avoids the independently reproduced NumPy/Accelerate matmul warnings.
            np.testing.assert_equal(np.einsum('ij,j->i',np.eye(33),np.ones(33)),np.ones(33))

    def test_bare_reference_profile_and_turning_operator(self):
        transport=stability.Transport(self.library,8,32)
        model=stability.HalfSpace(transport,32)
        profile=model.solve(1.5)
        self.assertAlmostEqual(profile['field'],1.3888402660177164,places=8)
        # Independent branch tangent must satisfy every interior fixed-field row.
        eps=1e-5
        plus=model.solve(1.5+eps,profile['state'])
        minus=model.solve(1.5-eps,profile['state'])
        tangent=np.r_[(plus['gap'][:-1]-minus['gap'][:-1])/(2*eps),
                      (plus['q'][:-1]-minus['q'][:-1])/(2*eps)]
        residual=np.einsum('ij,j->i',model.stability(profile,0),tangent)
        self.assertLess(np.max(np.abs(np.delete(residual,model.cells))),1e-6)
        derivative=(plus['field']-minus['field'])/(2*eps)
        self.assertAlmostEqual(abs(residual[model.cells])*math.pi*model.kappa/math.sqrt(6),
                               abs(derivative),places=6)

    def test_branch_tangent_matches_independent_field_differences(self):
        model=stability.HalfSpace(self.transport,16,grading=2)
        for qs in [-.8,0.,.8,1.5]:
            profile=model.solve(qs);tangent=model.branch_tangent(profile);eps=1e-5
            plus=model.solve(qs+eps,profile['state'])
            if qs:
                minus=model.solve(qs-eps,profile['state'])
                observed=(plus['field']-minus['field'])/(2*eps)
                np.testing.assert_allclose(tangent['q'],(plus['q']-minus['q'])/(2*eps),atol=1e-7)
            else:observed=plus['field']/eps
            self.assertAlmostEqual(tangent['field_slope'],observed,delta=1e-7)
            self.assertLess(tangent['interior_residual'],1e-12)
            vector=np.r_[tangent['gap'][:-1],tangent['q'][:-1]]
            action=np.einsum('ij,j->i',model.stability(profile,0),vector)
            self.assertLess(np.max(np.abs(np.delete(action,model.cells))),1e-10)
            self.assertAlmostEqual(action[model.cells],tangent['surface_derivative'],places=11)
        with self.assertRaisesRegex(NotImplementedError,'two-surface'):
            stability.Film(self.transport,16).branch_tangent(profile)

    def test_uniform_stack_gauss_legendre_background(self):
        transport=stability.Transport(self.library,8,32)
        model=stability.Stack(transport,3,12,24)
        profile=model.solve(.5)
        self.assertAlmostEqual(profile['field'],.1927316271621428,places=9)

    def test_normal_film_has_no_supercurrent(self):
        # A film has no superconducting bulk seed imposed at its back surface.
        residual,current,*_=self.transport.evaluate(np.zeros(9),np.full(9,.7),4,film=True)
        self.assertLess(np.max(np.abs(residual)),1e-12)
        self.assertLess(np.max(np.abs(current)),1e-12)

    def test_newton_reuses_accepted_linearization(self):
        calls=[]
        def evaluate(state):
            calls.append(state.copy())
            return state-2,np.eye(len(state)),{'answer':state.copy()}
        state,details,history=stability.newton(evaluate,np.zeros(2))
        np.testing.assert_equal(state,[2,2])
        np.testing.assert_equal(details['answer'],state)
        self.assertEqual(history,[2,0])
        self.assertEqual(len(calls),2)  # Initial and accepted state, no duplicate expensive call.

    def test_warm_probe_preserves_stale_receipt(self):
        with tempfile.TemporaryDirectory() as directory:
            script=Path(directory)/'near_tc_warm_probe.py'
            script.write_bytes((Path(__file__).parent/'srf/near_tc_warm_probe.py').read_bytes())
            receipt=script.with_name('near_tc_warm_probe_003.json')
            stale=b'{"old_schema":true,"status":"unfinished"}\n'
            receipt.write_bytes(stale)
            result=subprocess.run([sys.executable,str(script)],capture_output=True,text=True)
            self.assertNotEqual(result.returncode,0)
            self.assertIn('Existing receipt retained',result.stderr)
            self.assertEqual(receipt.read_bytes(),stale)

    def test_invalid_profile_boundary(self):
        with self.assertRaises(ValueError):self.transport.evaluate(np.ones(5),np.ones(4),8)
        with self.assertRaises(ValueError):self.transport.evaluate(np.ones(5),np.ones(5),8,coordinates=np.zeros(5))


if __name__=='__main__':unittest.main()
