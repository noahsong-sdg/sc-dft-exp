"""Self-consistent spatial Born transport, exact tangent and dirty limits."""
import ctypes
import importlib.util
import json
import math
import runpy
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import numpy as np

ROOT=Path(__file__).parent/'srf'
def source(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+'.py'))
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result);return result
stability=source('stability');reference=source('usadel_reference');bulk_reference=source('dirty_bulk_reference')
fourier=source('fourier_born_reference')
with patch.dict(sys.modules,{'stability':stability}):sweep=source('born_sweep')


def homogeneous_born_reference(delta,q,ratio,gamma,cutoff=8192):
    """Independent angular integrals, Lin/Gurevich arXiv:1202.5513, II.B.

    Positive-current homogeneous s-wave test reference, not spatial transport.
    Their alpha=2*gamma and uv/Delta00=pi*q. No native solver/quadrature reused.
    """
    if delta<=0 or q<=0 or gamma<0:raise ValueError('Positive gap/current and nonnegative rate required.')
    factor=2*ratio*math.exp(.5772156649015329);omega=factor*(np.arange(cutoff)+.5)
    bulk=stability.bulk_gap(ratio);p=math.pi*q/2;bare=np.hypot(omega,delta)
    s=omega*(1+gamma/bare);d=delta*(1+gamma/bare)
    for _ in range(40):
        z=s+1j*p;e=np.sqrt(z*z+d*d);a=np.arcsinh(z/d)
        g=e.imag/p;f=d*a.imag/p;r=s-omega-gamma*g;t=d-delta-gamma*f
        gs=(z/e).imag/p;gd=(d/e).imag/p;fs=d*(1/e).imag/p;fd=a.imag/p-gs
        aa=1-gamma*gs;bb=-gamma*gd;cc=-gamma*fs;dd=1-gamma*fd;det=aa*dd-bb*cc
        if max(np.max(abs(r)),np.max(abs(t)))<2e-11:break
        s-=(dd*r-bb*t)/det;d-=(aa*t-cc*r)/det
        if min(np.min(s),np.min(d))<=0:raise RuntimeError('Nonpositive reference self-energy.')
    else:raise RuntimeError('Homogeneous reference did not converge.')
    response=fs*(-bb/det)+fd*(aa/det)
    velocity,weights=np.polynomial.legendre.leggauss(32)
    z=s[:,None]+1j*p*velocity;g=z/np.sqrt(z*z+d[:,None]**2)
    return dict(residual=float(factor*np.sum(delta/np.hypot(omega,bulk)-f)),
        gap_tangent=float(factor*np.sum(1/np.hypot(omega,bulk)-response)),
        current=float(-math.sqrt(6)*factor*np.einsum('ij,j->',g.imag,weights*velocity/2)))


class BornTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp=tempfile.TemporaryDirectory(prefix='srf-born-test-');cls.library=Path(cls.tmp.name)/'response.so'
        libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
        subprocess.run(['gfortran','-O2','-Wall','-Wextra','-Werror','-ffree-line-length-132','-fcheck=all','-shared','-fPIC',
            '-J',cls.tmp.name,str(ROOT/'response.f90'),'-o',str(cls.library),*libraries],check=True,capture_output=True,text=True)
    @classmethod
    def tearDownClass(cls):cls.tmp.cleanup()
    def transport(self,gamma,frequencies=8,angles=4,azimuths=8):
        return stability.Transport(self.library,angles,frequencies,azimuths=azimuths,gamma=gamma)

    def test_folded_born_azimuths_match_full_periodic_rule(self):
        code=(ROOT/'response.f90').read_text()
        folded=' do ip=1,(nphi+1)/2\n';weight='weight=2*weights(im)/nphi'
        unpaired='  if(2*ip==nphi+1)weight=weights(im)/nphi\n'
        for text in [folded,weight,unpaired]:self.assertEqual(code.count(text),1)
        code=code.replace(folded,' do ip=1,nphi\n').replace(weight,'weight=weights(im)/nphi').replace(unpaired,'')
        control=Path(self.tmp.name)/'unfolded.f90';library=Path(self.tmp.name)/'unfolded.so'
        control.write_text(code)
        libraries=['-framework','Accelerate'] if sys.platform=='darwin' else ['-llapack','-lblas']
        subprocess.run(['gfortran','-O2','-Wall','-Wextra','-Werror','-ffree-line-length-132','-fcheck=all',
            '-shared','-fPIC','-J',self.tmp.name,str(control),'-o',str(library),*libraries],check=True,capture_output=True,text=True)
        gap=np.array([.8,.85,.93,stability.bulk_gap(.2)]);q=np.array([.3,.2,.1,0.]);x=np.array([0.,.17,.6,1.2])
        for azimuths in [1,2,3,8,9]:
            full=stability.Transport(library,4,8,azimuths=azimuths,gamma=3.)
            folded_transport=self.transport(3.,8,4,azimuths)
            for film in [False,True]:
                for wave in [0.,.3]:
                    expected=full.evaluate(gap,q,1.2,.2,wave,film,x)
                    measured=folded_transport.evaluate(gap,q,1.2,.2,wave,film,x)
                    for actual,target in zip(measured,expected):
                        np.testing.assert_allclose(actual,target,rtol=2e-10,atol=2e-10)

    def test_rate_boundary_and_explicit_native_clean_dispatch(self):
        for gamma in [-1.,float('nan'),float('inf')]:
            with self.assertRaisesRegex(ValueError,'nonnegative'):self.transport(gamma)
        gap=np.array([.8,.9,.95,stability.bulk_gap(.2)]);q=np.array([.3,.2,.1,0.]);x=np.linspace(0,1,4)
        clean=self.transport(0).evaluate(gap,q,1.,wave=.3,film=True)
        born=self.transport(1.);ptr=ctypes.POINTER(ctypes.c_double)
        arrays=[np.empty(4),np.empty(4),*[np.empty((4,12),order='F') for _ in range(4)]]
        status=ctypes.c_int()
        born.call(3,4,8,8,.2,1.,1,.3,stability.bulk_gap(.2),0.,
            *[a.ctypes.data_as(ptr) for a in [gap,q,x,*arrays]],ctypes.byref(status))
        self.assertEqual(status.value,0)
        for a,b in zip(clean,arrays):np.testing.assert_array_equal(a,b)

    def test_small_rate_clean_limit_under_depth_refinement(self):
        # Positive-rate collocation and exact-cell clean transport share a
        # continuum limit, not identical coarse-grid truncation errors.
        for film in [False,True]:
            errors=[]
            for cells in [8,16,32]:
                x=np.linspace(0,1,cells+1);shape=np.cos(math.pi*x/2)**2
                gap=stability.bulk_gap(.2)-.2*shape;q=.3*shape
                direction=np.r_[.1*shape,.1*np.sin(math.pi*x),.1*shape]
                clean=self.transport(0).evaluate(gap,q,1.,wave=.3,film=film,coordinates=x)
                actual=self.transport(1e-9).evaluate(gap,q,1.,wave=.3,film=film,coordinates=x)
                errors.append(max([float(np.max(abs(a-b))) for a,b in zip(actual[:2],clean[:2])]+
                    [float(np.max(abs(np.einsum('ij,j->i',a-b,direction)))) for a,b in zip(actual[2:],clean[2:])]))
            self.assertLess(errors[-1],.001)
            self.assertTrue(all(b<a/2 for a,b in zip(errors,errors[1:])),errors)

    def test_implicit_tangent_reconverges_self_energy(self):
        gap=np.array([.8,.9,.95,stability.bulk_gap(.2)]);q=np.array([.35,.25,.1,0.])
        direction=np.array([.2,-.3,.4,0.,0.,0.,0.,0.,.3,.2,-.2,0.]);step=1e-5
        for film in [False,True]:
            for gamma in [.3,3.]:
                model=self.transport(gamma);base=model.evaluate(gap,q,1.,film=film)
                plus=model.evaluate(gap+step*direction[:4],q+step*direction[8:],1.,film=film)
                minus=model.evaluate(gap-step*direction[:4],q-step*direction[8:],1.,film=film)
                for output,jac in [(0,2),(1,4)]:
                    numeric=(plus[output]-minus[output])/(2*step)
                    analytic=np.einsum('ij,j->i',base[jac],direction)
                    np.testing.assert_allclose(analytic,numeric,atol=2e-8,rtol=2e-7)

    def test_zero_gap_normal_state_has_no_screening_current(self):
        gap=np.zeros(3);q=np.array([.4,.2,0.])
        # A film has no imposed superconducting reservoir at the far boundary.
        for gamma in [0.,3.,math.pi/.06]:
            values=self.transport(gamma).evaluate(gap,q,1.,wave=.3,film=True)
            for value in [values[0],values[1],values[3],values[4],values[5][:,6:]]:
                self.assertLess(float(np.max(abs(value))),1e-12)

    def test_anderson_zero_current_gap_and_uniform_gap_tangent(self):
        gap=np.full(4,.8);q=np.zeros(4);clean=self.transport(0).evaluate(gap,q,1.,film=True)
        for gamma in [.1,10.,100.]:
            actual=self.transport(gamma).evaluate(gap,q,1.,film=True)
            np.testing.assert_allclose(actual[0],clean[0],atol=2e-10,rtol=0)
            np.testing.assert_allclose(actual[2][:,:4].sum(axis=1),clean[2][:,:4].sum(axis=1),atol=2e-10,rtol=0)
            self.assertLess(np.max(abs(actual[1])),1e-13)

    def test_finite_rate_current_matches_independent_homogeneous_reference(self):
        ratio=.2*9.25/18;gamma=3.095321319166544
        for delta,q in [(.9009251484621407,1.),(.8309854641181227,1.2315373943312005)]:
            expected=homogeneous_born_reference(delta,q,ratio,gamma)
            transport=stability.Transport(self.library,8,8,azimuths=16,gamma=gamma,
                frequency_rule=stability.matsubara_rule(8))
            rg,current,jg,_,_,_=transport.evaluate(np.full(3,delta),np.full(3,q),1.,ratio,film=True)
            self.assertLess(float(np.max(abs(rg-expected['residual']))),2e-9)
            np.testing.assert_allclose(current,expected['current'],rtol=3e-8,atol=1e-10)
            np.testing.assert_allclose(jg[:,:3].sum(axis=1),expected['gap_tangent'],rtol=3e-8,atol=1e-10)

    def test_usadel_current_and_exact_tangent_dirty_convergence(self):
        gap=.8;ratio=.2;nw=32;errors=[]
        for gamma in [20.,80.,320.]:
            q=math.sqrt(12*gamma*.1)/math.pi
            expected=reference.uniform(gap,q,ratio,gamma,nw,stability.bulk_gap(ratio))
            actual=self.transport(gamma,nw,8,16).evaluate(np.full(4,gap),np.full(4,q),1.,film=True)
            measured=[actual[0][0],actual[1][0],actual[4][0,8:].sum(),actual[2][0,8:].sum()]
            targets=[expected[k] for k in ['residual','current','current_tangent','q_gap_tangent']]
            errors.append(max(abs(a/b-1) for a,b in zip(measured,targets)))
        self.assertLess(errors[-1],.012)
        self.assertTrue(all(b<a/3 for a,b in zip(errors,errors[1:])))

    def test_finite_wave_usadel_gap_tangent(self):
        gap=.8;ratio=.2;nw=32;errors=[]
        for gamma in [20.,80.,320.]:
            wave=math.sqrt(12*gamma*.1)/math.pi
            target=reference.uniform(gap,0.,ratio,gamma,nw,stability.bulk_gap(ratio),wave)['gap_tangent']
            actual=self.transport(gamma,nw,8,16).evaluate(np.full(4,gap),np.zeros(4),1.,wave=wave,film=True)
            errors.append(abs(actual[2][0,:4].sum()/target-1))
        self.assertLess(errors[-1],.0011)
        self.assertTrue(all(b<a/3 for a,b in zip(errors,errors[1:])))

    def test_nam_static_limit_matches_infinite_usadel_sum(self):
        gap=.8;ratio=.2;gamma=320.
        summed=reference.uniform(gap,0.,ratio,gamma,4096,stability.bulk_gap(ratio))['current_tangent']
        self.assertLess(abs(summed/reference.nam_static_stiffness(gap,ratio,gamma)-1),.0002)

    def test_dirty_film_clean_substrate_stack_jacobian(self):
        clean=self.transport(0);dirty=self.transport(3.)
        stack=stability.Stack(clean,.3,3,4,film_transport=dirty)
        self.assertEqual(stack.substrate.transport.gamma,0.)
        self.assertEqual(stack.film.transport.gamma,3.)
        profile=stack.solve(.5);state=profile['state'];step=1e-5
        direction=np.sin(np.arange(len(state))+.5)*.1
        before=stack.assemble(state-step*direction,.5)[0]
        after=stack.assemble(state+step*direction,.5)[0]
        jacobian=stack.assemble(state,.5)[1]
        np.testing.assert_allclose(np.einsum('ij,j->i',jacobian,direction),(after-before)/(2*step),atol=3e-8,rtol=2e-7)

    def test_stack_field_slope_matches_reconverged_difference(self):
        model=stability.Stack(self.transport(0),.3,3,4,film_transport=self.transport(3.))
        profile=model.solve(.5);h=1e-4
        analytic=sweep.metrics(model,profile,('zero',0.))['zero:0']['value']
        numeric=(model.solve(.5+h,profile['state'])['field']-model.solve(.5-h,profile['state'])['field'])/(2*h)
        self.assertAlmostEqual(analytic,numeric,places=8)

    def test_sweep_selects_accessible_qs_before_lower_postfold_field(self):
        class Model:
            def solve(self,q,seed=None):
                return dict(qs=q,field=q-q*q/10,state=np.array([q]),gap=np.ones(2),q=np.array([q,0.]),history=[0.])
        def metric(model,profile,channel=None):
            q=profile['qs'];rows={'zero:0':dict(value=5-q),'film:0.1':dict(value=6-q,closest=abs(6-q))}
            if channel is not None:return {'zero:0' if channel[0]=='zero' else 'film:0.1':rows['zero:0' if channel[0]=='zero' else 'film:0.1']}
            return rows
        record={}
        with patch.object(sweep,'metrics',metric):sweep.threshold(Model(),record,lambda:None,3.,12.)
        self.assertEqual(record['candidate']['channel'],'zero:0')
        self.assertLess(record['candidate']['qs'][1],record['roots'][1]['qs'][1])
        self.assertGreater(record['candidate']['fields'][1],record['roots'][1]['fields'][1])

    def test_low_frequency_self_energy_regression(self):
        data=json.loads((ROOT.parent/'fixtures/srf_born_low_frequency.json').read_text())
        gap=np.array(data['gap']);q=np.array(data['q']);size=len(gap);h=1e-5
        model=self.transport(math.pi/2,16,6,12)
        def evaluate(g,p):
            return model.evaluate(g,p,data['length'],data['ratio'],coordinates=np.array(data['coordinates']))
        base=evaluate(gap,q);direction=np.sin(np.arange(size))*.01
        plus=evaluate(gap+h*direction,q);minus=evaluate(gap-h*direction,q)
        for output,jac in [(0,2),(1,4)]:
            np.testing.assert_allclose(np.einsum('ij,j->i',base[jac][:,:size],direction),
                (plus[output]-minus[output])/(2*h),atol=3e-8,rtol=2e-6)

    def test_retry_preserves_success_and_rejects_stale_settings(self):
        prior=dict(settings=dict(angles=6),cases=[dict(kind='nb',thickness=None,ell_over_xi=None),
            dict(kind='stack',thickness=10.,ell_over_xi=1.,failure=dict(message='Born failure'))])
        self.assertEqual(sweep.retry_jobs(prior,dict(angles=6)),[('stack',10.,1.)])
        with self.assertRaisesRegex(ValueError,'settings differ'):
            sweep.retry_jobs(prior,dict(angles=12))

    def test_independent_local_dirty_bulk_field_scale(self):
        value=bulk_reference.local_dirty_bulk(256,171)['field_over_bc']
        self.assertLess(abs(value-.795),.015)

    def test_dirty_gap_response_normal_to_surface_matches_usadel(self):
        gamma=320.;wave=math.sqrt(12*gamma*.1)/math.pi;length=math.pi/wave
        limiting=reference.uniform(.8,0.,.2,gamma,8,stability.bulk_gap(.2),wave)['gap_tangent']
        parallel=self.transport(gamma,8,8,16).evaluate(np.full(3,.8),np.zeros(3),length,wave=wave,film=True)
        expected=float(parallel[2][:,:3].sum(axis=1).mean())
        self.assertLess(abs(expected-limiting),.002)
        errors=[]
        for cells in [16,32]:
            x=np.linspace(0,length,cells+1);direction=np.cos(wave*x)
            result=self.transport(gamma,8,8,16).evaluate(np.full(cells+1,.8),np.zeros(cells+1),length,
                film=True,coordinates=x)
            actual=np.einsum('ij,j->i',result[2][:,:cells+1],direction)
            errors.append(float(np.max(abs(actual-expected*direction))))
        self.assertLess(errors[0],.02)
        self.assertLess(errors[1],errors[0]/2)
        self.assertLess(errors[1],.005)

    def test_strong_scattering_depth_tangent_reconverges(self):
        gamma=80.;k=math.sqrt(12*gamma*.1)/math.pi;x=np.linspace(0,math.pi/k,9)
        direction=np.cos(k*x);gap=np.full(9,.8);q=np.zeros(9);h=1e-4
        model=self.transport(gamma,8,4,8)
        def evaluate(g):return model.evaluate(g,q,x[-1],film=True,coordinates=x)
        base=evaluate(gap);numeric=(evaluate(gap+h*direction)[0]-evaluate(gap-h*direction)[0])/(2*h)
        np.testing.assert_allclose(np.einsum('ij,j->i',base[2][:,:9],direction),numeric,atol=2e-7,rtol=2e-6)

    def test_fixed_state_runner_preserves_receipts_and_rejects_stale_seed(self):
        runner=ROOT/'born_bulk_spatial.py'
        old=subprocess.run([sys.executable,str(runner),'--refined'],capture_output=True,text=True)
        self.assertNotEqual(old.returncode,0);self.assertIn('Existing receipt retained',old.stderr)
        with tempfile.TemporaryDirectory() as directory:
            seed=Path(directory)/'seed.json';output=Path(directory)/'output.json'
            previous=json.loads((ROOT/'born_bulk_spatial_refined.json').read_text())
            previous['settings']['gamma']*=2;seed.write_text(json.dumps(previous))
            stale=subprocess.run([sys.executable,str(runner),'--cells','32','--grading','8',
                '--qs','4.2','--seed',str(seed),'--output',str(output)],capture_output=True,text=True)
            self.assertNotEqual(stale.returncode,0);self.assertIn('Seed settings differ',stale.stderr)
            self.assertFalse(output.exists())

    def test_resolution_changed_seed_is_only_a_reconverged_initial_guess(self):
        receipt=json.loads((ROOT/'born_bulk_upper48.json').read_text())
        saved=receipt['cases'][0]['profile']
        with tempfile.TemporaryDirectory() as directory:
            output=Path(directory)/'result.json'
            argv=[str(ROOT/'born_bulk_spatial.py'),'--cells','48','--grading','8',
                '--frequencies','32','--qs','4.25','--waves','.4',
                '--seed',str(ROOT/'born_bulk_upper48.json'),'--output',str(output)]
            with patch.dict(sys.modules,{'stability':stability}),patch.object(sys,'argv',argv), \
                 patch.object(subprocess,'run'),patch.object(stability,'Transport') as transport, \
                 patch.object(stability,'HalfSpace') as halfspace,patch('builtins.print'):
                model=halfspace.return_value
                model.solve.return_value=dict(field=.123,gap=np.array(saved['gap']),q=np.array(saved['q']),
                    state=np.array(saved['state']),history=[0.])
                model.eigenmodes.return_value=dict(values=np.array([1.+0.j]),backward_errors=np.array([0.]))
                runpy.run_path(str(ROOT/'born_bulk_spatial.py'),run_name='__main__')
            self.assertEqual(transport.call_args.args[1:],(6,32))
            self.assertEqual(model.solve.call_count,1)
            np.testing.assert_array_equal(model.solve.call_args.args[1],saved['state'])
            result=json.loads(output.read_text())
            self.assertEqual(result['cases'][0]['field'],.123)
            self.assertEqual(result['settings']['frequencies'],32)

    def test_independent_fourier_ward_identity_and_reciprocity(self):
        ratio=.2*9.25/18;factor=2*ratio*math.exp(.5772156649015329)
        omega=factor*(np.arange(16)+.5);weights=np.full(16,factor)
        args=(.83,1.23,3.095321319166544,omega,weights,stability.bulk_gap(ratio),math.pi/8,.5)
        result=fourier.response(*args)
        np.testing.assert_allclose(result,fourier.response(*args,polar=96,azimuths=64),atol=2e-10,rtol=0)
        np.testing.assert_allclose(-(math.pi/8*result[2]+.5*result[3]),
            2*math.sqrt(6)/math.pi*.83*result[1],atol=2e-12,rtol=0)
        np.testing.assert_allclose(result[2:,0],-2*math.sqrt(6)/math.pi*result[0,1:],atol=2e-12)
        self.assertAlmostEqual(result[2,2],result[3,1],places=12)

    def test_fourier_clean_zero_current_closed_form(self):
        omega=np.array([.2,.7,1.4]);weights=np.array([.3,.4,.5]);gap=.8;px=.3;wave=.5
        actual=fourier.response(gap,0.,0.,omega,weights,1.,px,wave)
        # Independent Cartesian spherical integration of the clean BCS kernel.
        vx,wm=np.polynomial.legendre.leggauss(96)
        phi=2*math.pi*np.arange(128)/128
        vy=np.sqrt(1-vx[:,None]**2)*np.cos(phi)
        vx=np.broadcast_to(vx[:,None],vy.shape)
        momentum=math.pi*(px*vx+wave*vy)/2
        expected=np.zeros((2,2))
        for om,weight in zip(omega,weights):
            energy=math.hypot(om,gap)
            kernel=gap**2/(energy*(energy**2+momentum**2))
            for i,a in enumerate([vx,vy]):
                for j,b in enumerate([vx,vy]):
                    expected[i,j]-=math.sqrt(6)*math.pi/2*weight*np.sum(
                        wm[:,None]*a*b*kernel)/(2*len(phi))
        np.testing.assert_allclose(actual[2:,1:],expected,atol=2e-12,rtol=0)

    def test_finite_current_fourier_response_depth_convergence(self):
        ratio=.2*9.25/18;factor=2*ratio*math.exp(.5772156649015329)
        gamma=3.095321319166544;length=8.;px=math.pi/length;wave=.5
        expected=fourier.response(.83,1.23,gamma,factor*(np.arange(16)+.5),
            np.full(16,factor),stability.bulk_gap(ratio),px,wave)
        expected[:,1]*=-1 # Reflected real basis uses minus-Qx for the sine source.
        errors=[]
        for cells in [16,32]:
            x=np.linspace(0,length,cells+1);n=len(x)
            _,_,jg,jx,jy,phase=self.transport(gamma,16,8,16).evaluate(
                np.full(n,.83),np.full(n,1.23),length,ratio,wave,True,x)
            errors.append(0.)
            for column in range(3):
                direction=np.zeros(3*n)
                direction[column*n:(column+1)*n]=np.sin(px*x) if column==1 else np.cos(px*x)
                actual=np.array([np.einsum('ij,j->i',matrix,direction) for matrix in [jg,phase,jx,jy]])
                target=expected[:,column,None]*np.array([
                    np.cos(px*x),np.cos(px*x),-np.sin(px*x),np.cos(px*x)])
                errors[-1]=max(errors[-1],float(np.max(abs(actual-target))))
        self.assertLess(errors[-1],1.3e-4)
        self.assertLess(errors[-1],errors[0]/3.5)

    def test_born_linear_current_conservation(self):
        cells=8;x=np.linspace(0,4,cells+1);gap=np.full(cells+1,.8);q=np.full(cells+1,.2);wave=.4
        direction=np.r_[.1*np.cos(math.pi*x/4),np.sin(math.pi*x/4),.2*np.cos(math.pi*x/4)]
        for gamma in [3.,80.]:
            _,_,_,jx,jy,phase=self.transport(gamma).evaluate(gap,q,4,.2,wave,True,x)
            normal=np.einsum('ij,j->i',jx,direction);parallel=np.einsum('ij,j->i',jy,direction)
            divergence=np.einsum('ij,j->i',stability.difference(x)[0],normal)-wave*parallel
            source=2*math.sqrt(6)/math.pi*gap*np.einsum('ij,j->i',phase,direction)
            interior=slice(2,-2)
            self.assertLess(np.linalg.norm((divergence-source)[interior])/np.linalg.norm(divergence[interior]),1e-9)

    def test_nonuniform_born_current_conservation_refines(self):
        for gamma in [3.,80.]:
            errors=[]
            for cells in [8,16]:
                x=np.linspace(0,4,cells+1);gap=.8+.1*np.cos(math.pi*x/4)**2
                q=.2+.1*np.cos(math.pi*x/4)**2;wave=.4
                direction=np.r_[.1*np.cos(math.pi*x/4),np.sin(math.pi*x/4),.2*np.cos(math.pi*x/4)]
                _,_,_,jx,jy,phase=self.transport(gamma,16,6,12).evaluate(gap,q,4,.2,wave,True,x)
                normal=np.einsum('ij,j->i',jx,direction);parallel=np.einsum('ij,j->i',jy,direction)
                divergence=np.einsum('ij,j->i',stability.difference(x)[0],normal)-wave*parallel
                source=2*math.sqrt(6)/math.pi*gap*np.einsum('ij,j->i',phase,direction)
                errors.append(float(np.linalg.norm((divergence-source)[2:-2])/np.linalg.norm(divergence[2:-2])))
            self.assertLess(errors[-1],.002);self.assertLess(errors[-1],errors[0]/3)

    def test_smooth_mixed_gap_current_reciprocity_refines(self):
        errors=[]
        for cells in [8,16]:
            x=np.linspace(0,4,cells+1);u=x/4;n=len(x)
            gap=.8+.05*np.cos(math.pi*u);q=.2+.1*np.cos(math.pi*u)
            _,_,jg,_,jy,_=self.transport(3.,16,6,12).evaluate(gap,q,4,.2,film=True,coordinates=x)
            weights=np.r_[.5,np.ones(cells-1),.5]*(4/cells)
            basis=np.array([np.sin(math.pi*u)**2*np.cos(j*math.pi*u) for j in range(3)])
            left=np.einsum('ai,ij,bj->ab',basis*weights,jy[:,:n],basis)
            right=-2*math.sqrt(6)/math.pi*np.einsum('ai,ij,bj->ab',basis*weights,jg[:,2*n:],basis).T
            errors.append(float(np.linalg.norm(left-right)/max(np.linalg.norm(left),np.linalg.norm(right))))
        self.assertLess(errors[-1],.01);self.assertLess(errors[-1],errors[0]/2)

    def test_discrete_matsubara_moments_and_static_stiffness(self):
        nodes,weights=stability.matsubara_rule(8,1000,4)
        self.assertTrue(np.all(np.diff(nodes)>0));self.assertTrue(np.all(weights>0))
        for degree in range(8):
            expected=np.sum((np.arange(1000)/1000)**degree)
            self.assertAlmostEqual(float(np.sum(weights*(nodes/1000)**degree)),float(expected),places=10)
        factor=2*(.2*9.25/18)*math.exp(.5772156649015329)
        omega=factor*(np.arange(8192)+.5);energy=np.hypot(omega,.8)
        for gamma in [.1,3.,80.]:
            exact=factor*np.sum(.8**2/(energy**2*(energy+gamma)));errors=[]
            for order in [3,4,6]:
                nodes,weights=stability.matsubara_rule(8,8192,order);e=np.hypot(factor*(nodes+.5),.8)
                errors.append(abs(float(factor*np.sum(weights*.8**2/(e**2*(e+gamma))))-exact))
            self.assertLess(errors[-1],1e-8);self.assertTrue(all(b<a/10 for a,b in zip(errors,errors[1:])))
        for arguments in [(0,64,4),(8,4,4),(8,64,0)]:
            with self.assertRaises(ValueError):stability.matsubara_rule(*arguments)

    def test_quadrature_transport_matches_direct_sum_and_tangents(self):
        rule=stability.matsubara_rule(8,256,6)
        for gamma in [3.,80.]:
            gap=np.full(3,.8);q=np.full(3,math.sqrt(12*gamma*.1)/math.pi)
            direct=self.transport(gamma,256).evaluate(gap,q,1.,wave=.3,film=True)
            model=stability.Transport(self.library,4,azimuths=8,gamma=gamma,frequency_rule=rule)
            compressed=model.evaluate(gap,q,1.,wave=.3,film=True)
            for a,b in zip(compressed,direct):np.testing.assert_allclose(a,b,atol=2e-8,rtol=2e-7)

    def test_fixed_pilot_preserves_prior_receipt_and_rejects_invalid_thickness(self):
        with tempfile.TemporaryDirectory() as tmp:
            output=Path(tmp)/'prior.json';old='{"prior_run":true}';output.write_text(old)
            with self.assertRaisesRegex(SystemExit,'retained'):
                sweep.fixed_pilot(['--output',str(output)])
            self.assertEqual(output.read_text(),old);output.unlink()
            for thickness in ['0','-1','nan','inf']:
                with patch('sys.stderr'),self.assertRaises(SystemExit) as error:
                    sweep.fixed_pilot(['--output',str(output),'--thickness',thickness])
                self.assertEqual(error.exception.code,2);self.assertFalse(output.exists())

    def test_material_si_anchors_and_superseded_nominal_case(self):
        data=json.loads((ROOT/'born_material_calibration_si.json').read_text())
        constant=math.sqrt(1.5)*(6.62607015e-34/(2*math.pi))/(math.pi*1.602176634e-19)*1e18
        self.assertGreater(abs(data['nominal_prior_product_tesla_nm_squared']/constant-1),.09)
        for material in data['screening_only_calibrations']:
            self.assertAlmostEqual(material['bc_tesla']*material['lambda_clean_nm']*material['xi0_model_nm'],constant,places=11)
            self.assertAlmostEqual(material['bc_nb_tesla']*material['lambda_nb_nm']*material['xi_nb_nm'],constant,places=11)
            self.assertAlmostEqual(material['lambda_nb_nm']/material['xi_nb_nm'],stability.KAPPA,places=10)

    def test_calibrated_static_screening_matches_native_response(self):
        ratio=.2*9.25/18;factor=2*ratio*math.exp(.5772156649015329)
        energy=np.hypot(factor*(np.arange(8192)+.5),1.)
        clean=-math.sqrt(6)*math.pi/6*factor*np.sum(1/energy**3)
        model=stability.Transport(self.library,4,azimuths=8,gamma=3.095321319166544,
            frequency_rule=stability.matsubara_rule(8))
        values=model.evaluate(np.ones(3),np.zeros(3),1.,ratio,film=True)
        measured=values[4][0,6:].sum()
        self.assertAlmostEqual(89*math.sqrt(clean/measured),160.,places=5)

    def test_quadrature_rejects_invalid_native_inputs(self):
        for gamma,rule in [(0.,([0.,1.],[1.,1.])),(1.,([0.,1.],[1.])),
            (1.,([1.,0.],[1.,1.])),(1.,([0.,1.],[1.,-1.])),(1.,([0.,1.],[1.,float('nan')]))]:
            with self.assertRaises(ValueError):stability.Transport('unused',gamma=gamma,frequency_rule=rule)
