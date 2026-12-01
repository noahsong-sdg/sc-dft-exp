"""Constrained generalized spectra: multiplicity, complex modes and covariance."""
import importlib.util
import hashlib
import json
import runpy
import types
import contextlib
import io
from unittest.mock import patch
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest
import numpy as np

spec=importlib.util.spec_from_file_location('srf_spectrum',Path(__file__).parent/'srf/stability.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
solve=module.constrained_eigenmodes


class SpectrumTests(unittest.TestCase):
    def test_stale_stability_receipts_are_preserved(self):
        cases=[('spectral_validation',[],'spectral_validation'),
               ('turning_validation',[],'turning_validation'),
               ('spectral_validation',['--folds'],'fold_wave_validation'),
               ('mode_continuation',[],'mode_continuation'),
               ('mode_continuation',['--audit'],'mode_continuation_admission'),
               ('adaptive_continuation',[],'adaptive_continuation'),
               ('branch_connection',[],'branch_connection'),
               ('branch_connection',['--classify'],'mode_classification'),
               ('branch_connection',['--refine'],'mode_refinement')]
        for stem,arguments,receipt in cases:
            with self.subTest(runner=stem,arguments=arguments),tempfile.TemporaryDirectory() as directory:
                target=Path(directory);root=Path(__file__).parent/'srf'
                for name in [stem+'.py','stability.py','gl_reference.py','bcs_reference.py']:
                    (target/name).write_bytes((root/name).read_bytes())
                output=target/(receipt+'.json');stale=b'{"old_schema":true}\n'
                output.write_bytes(stale)
                result=subprocess.run([sys.executable,str(target/(stem+'.py')),*arguments],capture_output=True,text=True)
                self.assertNotEqual(result.returncode,0)
                self.assertIn('Existing receipt retained',result.stderr)
                self.assertEqual(output.read_bytes(),stale)

    def test_duals_separate_nearly_parallel_right_modes(self):
        basis=np.array([[1.,1.],[0.,1e-6]])
        operator=np.einsum('ij,jk,kl->il',basis,np.diag([1.,2.]),np.linalg.inv(basis))
        previous=solve(operator,np.eye(2),duals=True)
        self.assertGreater(abs(np.vdot(previous['vectors'][:,0],previous['vectors'][:,1])),1-1e-10)
        self.assertLess(previous['biorthogonality_error'],1e-9)
        left=previous['dual_vectors'].conj().T
        defect=np.einsum('ij,jk->ik',left,operator)-previous['values'][:,None]*left
        self.assertLess(np.linalg.norm(defect)/(np.linalg.norm(operator)*np.linalg.norm(left)),1e-14)
        current={key:value[:,::-1].copy() for key,value in previous.items() if key in ['vectors','dual_vectors']}
        current['values']=previous['values'][::-1]
        match=module.biorthogonal_match(previous,current,0)
        self.assertEqual(match['index'],1)
        self.assertFalse(match['ambiguous'])
        np.testing.assert_allclose(match['scores'],[0,1],atol=1e-9)
        scales=np.array([2j,.1])
        current['vectors']=current['vectors']*scales
        current['dual_vectors']=current['dual_vectors']/scales.conj()
        np.testing.assert_allclose(module.biorthogonal_match(previous,current,0)['scores'],match['scores'],atol=1e-9)

    def test_defective_frame_is_reported_as_ill_conditioned(self):
        result=solve(np.array([[1.,1.],[0.,1.]]),np.eye(2),duals=True)
        self.assertGreater(result['basis_condition'],1e12)

    def test_rotated_degenerate_subspace_flags_individual_ambiguity(self):
        previous=solve(np.eye(2),np.eye(2),duals=True)
        rotation=np.array([[1.,-1.],[1.,1.]])/np.sqrt(2)
        current=dict(vectors=rotation,dual_vectors=rotation,values=np.ones(2))
        match=module.biorthogonal_match(previous,current,0)
        self.assertTrue(match['ambiguous'])
        self.assertLess(match['contrast'],1e-14)

    def test_unchanged_degenerate_basis_is_still_ambiguous(self):
        modes=solve(np.eye(2),np.eye(2),duals=True)
        match=module.biorthogonal_match(modes,modes,0)
        self.assertTrue(match['ambiguous'])
        self.assertEqual(match['cluster'],[0,1])

    def test_continuation_retains_even_root_without_sign_change(self):
        previous=solve(np.diag([.01,2.]),np.eye(2),duals=True)
        for q in [0.,.1]:
            current=solve(np.diag([q*q,2.]),np.eye(2),duals=True)
            match=module.biorthogonal_match(previous,current,0)
            self.assertFalse(match['ambiguous'])
            self.assertEqual(match['index'],0)
            self.assertAlmostEqual(float(current['values'][0]),q*q)
            previous=current

    def test_constraint_duals_and_residual_units(self):
        operator=np.array([[2.,1.,0.],[1.,2.,0.],[1.,-1.,1.]])
        mass=np.diag([1.,1.,0.]);rows=np.array([-7.,.03,200.])
        previous=solve(operator,mass,[2],duals=True)
        current=solve(rows[:,None]*operator,rows[:,None]*mass,[2],duals=True)
        self.assertLess(previous['biorthogonality_error'],1e-14)
        match=module.biorthogonal_match(previous,current,0)
        self.assertEqual(match['index'],0)
        self.assertFalse(match['ambiguous'])

    def test_adaptive_step_halves_when_direct_and_midpoint_labels_disagree(self):
        seen=[]
        def evaluate(q):
            seen.append(q);theta=np.deg2rad(70*q)
            basis=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
            return dict(parameter=q,values=np.array([1.,2.]),vectors=basis,dual_vectors=basis)
        result=module.adaptive_mode_step(evaluate(0),0,1,evaluate)
        self.assertFalse(result['attempts'][0]['admitted'])
        self.assertTrue(all(row['admitted'] for row in result['attempts'][1:]))
        self.assertEqual(result['nodes'][-1]['index'],0)
        self.assertIn(.25,seen)

    def test_adaptive_midpoint_retains_even_root(self):
        def evaluate(q):
            return dict(parameter=q,**solve(np.diag([q*q,3.]),np.eye(2),duals=True))
        result=module.adaptive_mode_step(evaluate(-1),0,1,evaluate)
        self.assertTrue(any(node['frame']['values'][node['index']]==0 for node in result['nodes']))

    def test_adaptive_step_stops_at_unresolved_degeneracy(self):
        def evaluate(q):
            return dict(parameter=q,**solve(np.diag([q,-q]),np.eye(2),duals=True))
        with self.assertRaisesRegex(RuntimeError,'Unresolved mode/cluster'):
            module.adaptive_mode_step(evaluate(-1),0,1,evaluate,max_depth=1)

    def test_adaptive_driver_retains_saved_anchor_and_exact_sampled_zero(self):
        for threshold in [1.2,1.5]:
            with self.subTest(root=threshold),tempfile.TemporaryDirectory() as directory:
                target=Path(directory);root=Path(__file__).parent/'srf'
                for name in ['adaptive_continuation.py','stability.py','response.f90']:
                    (target/name).write_bytes((root/name).read_bytes())
                def profile(q):
                    return dict(gap=np.ones(2),q=np.full(2,q),state=np.array([q]),history=[0.],field=2-(q-1)**2)
                def packed(q):
                    return {k:np.asarray(v).tolist() for k,v in profile(q).items()}
                class FakeHalfSpace:
                    def __init__(self,*args,**kwargs):pass
                    def solve(self,q,seed):return profile(q)
                    def eigenmodes(self,p,wave,duals=False):
                        return solve(np.diag([threshold-p['q'][0],3.]),np.eye(2),duals=duals)
                pins={'response.f90':hashlib.sha256((target/'response.f90').read_bytes()).hexdigest()}
                raw=dict(sources=pins,trace=[dict(wave=.0625,index=0,values_real=[threshold-1,3.],
                    values_imag=[0.,0.],vector_real=[1.,0.],vector_imag=[0.,0.],dual_real=[1.,0.],dual_imag=[0.,0.])])
                (target/'mode_continuation.json').write_text(json.dumps(raw))
                admission=dict(pilot_admitted=True,input_sha256=hashlib.sha256((target/'mode_continuation.json').read_bytes()).hexdigest())
                (target/'mode_continuation_admission.json').write_text(json.dumps(admission))
                old=packed(1);old.pop('field') # Existing persisted schema stores field at the outer level.
                turning=dict(sources=pins,cases=[dict(nmu=24,turning_point=dict(qs=1.,field=2.,profile=old))])
                (target/'turning_validation.json').write_text(json.dumps(turning))
                quadrature=dict(sources=pins,bare_nb=[dict(nmu=24,qs=2.,profile=packed(2))])
                (target/'quadrature_validation.json').write_text(json.dumps(quadrature))
                fake=types.SimpleNamespace(HalfSpace=FakeHalfSpace,Transport=lambda *a,**k:None,
                    KAPPA=.7,adaptive_mode_step=module.adaptive_mode_step)
                with patch.dict(sys.modules,{'stability':fake}),patch.object(sys,'argv',['runner','--worker']),patch('subprocess.run'),contextlib.redirect_stdout(io.StringIO()):
                    runpy.run_path(str(target/'adaptive_continuation.py'),run_name='__main__')
                result=json.loads((target/'adaptive_continuation.json').read_text())
                self.assertNotIn('failure',result)
                low,high=result['local_zero_qs']
                self.assertLessEqual(low,threshold);self.assertGreaterEqual(high,threshold)
                if threshold==1.5:self.assertEqual([low,high],[1.5,1.5])

    def test_small_wave_projection_keeps_normal_component_separate(self):
        with patch.dict(sys.modules,{'stability':module}):
            driver=runpy.run_path(str(Path(__file__).parent/'srf/branch_connection.py'))
        compare=driver['projected_alignment']
        measured=compare(np.array([2j,6j,4j]),np.array([1.,2.]))
        self.assertAlmostEqual(measured['overlap'],1.)
        self.assertAlmostEqual(measured['normal_fraction'],6/np.sqrt(56))
        with self.assertRaisesRegex(ValueError,'frames'):
            compare(np.ones(4),np.ones(2))

    def test_branch_connection_driver_reuses_anchor_and_checks_increasing_field(self):
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory);root=Path(__file__).parent/'srf';fold=1.5172274912735864
            for name in ['branch_connection.py','stability.py','response.f90']:
                (target/name).write_bytes((root/name).read_bytes())
            def profile(q):
                return dict(gap=[1.,1.],q=[q,0.],state=[q],history=[0.],field=2-(q-fold)**2)
            calls=[]
            class FakeHalfSpace:
                def __init__(self,*a,**k):self.cells=1
                def solve(self,q,seed):return profile(q)
                def branch_tangent(self,p):
                    return dict(gap=np.array([1.,0.]),q=np.array([0.,0.]),
                        field_slope=2*(fold-p['q'][0]),interior_residual=0.)
                def eigenmodes(self,p,wave,duals=False):
                    calls.append((p['q'][0],wave));values=[fold-p['q'][0]+wave**2,3.,4.] if wave else [fold-p['q'][0],3.]
                    return solve(np.diag(values),np.eye(len(values)),duals=duals)
            pins={'response.f90':hashlib.sha256((target/'response.f90').read_bytes()).hexdigest()}
            raw=dict(sources=pins,nmu=24,nphi=32,qs=fold,trace=[dict(wave=.03125,index=0,values_real=[.03125**2,3.,4.],
                values_imag=[0.,0.,0.],vector_real=[1.,0.,0.],vector_imag=[0.,0.,0.],
                dual_real=[1.,0.,0.],dual_imag=[0.,0.,0.])])
            (target/'mode_continuation.json').write_text(json.dumps(raw))
            (target/'mode_continuation_admission.json').write_text(json.dumps(dict(pilot_admitted=True,
                input_sha256=hashlib.sha256((target/'mode_continuation.json').read_bytes()).hexdigest())))
            p=profile(fold);p.pop('field')
            (target/'turning_validation.json').write_text(json.dumps(dict(sources=pins,
                cases=[dict(nmu=24,turning_point=dict(qs=fold,field=2.,profile=p))])))
            fake=types.SimpleNamespace(HalfSpace=FakeHalfSpace,Transport=lambda *a,**k:None,
                KAPPA=.7,adaptive_mode_step=module.adaptive_mode_step)
            with patch.dict(sys.modules,{'stability':fake}),patch.object(sys,'argv',['runner','--worker']),patch('subprocess.run'),contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(str(target/'branch_connection.py'),run_name='__main__')
            result=json.loads((target/'branch_connection.json').read_text())
            self.assertNotIn('failure',result);self.assertEqual(len(calls),7)
            self.assertNotIn((fold,.03125),calls)
            self.assertEqual(len(set(calls)),len(calls))
            self.assertGreater(result['profiles'][1]['slope'],0.)
            self.assertGreater(result['stable_k0']['real'],0.)
            self.assertEqual(result['profiles'][0]['small_wave_comparison']['overlap'],1.)
            self.assertEqual([p['name'] for p in result['paths']],
                ['fold_small_wave','decreasing_qs','increasing_field_small_wave'])
            calls.clear()
            with patch.dict(sys.modules,{'stability':fake}),patch.object(sys,'argv',['runner','--worker','--classify']),patch('subprocess.run'),patch.object(FakeHalfSpace,'solve',side_effect=AssertionError('Saved profiles must be reused')),contextlib.redirect_stdout(io.StringIO()):
                runpy.run_path(str(target/'branch_connection.py'),run_name='__main__')
            classified=json.loads((target/'mode_classification.json').read_text())
            self.assertNotIn('failure',classified);self.assertEqual(len(calls),4)
            for row in classified['evaluations']:
                np.testing.assert_allclose(np.sum(np.array(row['component_fractions'])**2,axis=0),1.)
                np.testing.assert_allclose(row['component_roughness'],0.)
                np.testing.assert_allclose(row['vectors_real'],np.eye(3))
                np.testing.assert_allclose(row['duals_real'],np.eye(3))
            coarse_x=8*np.expm1(2*np.linspace(0,1,65))/np.expm1(2)
            saved=json.loads((target/'branch_connection.json').read_text())
            saved['profiles'][1]['profile'].update(gap=(1+coarse_x/8).tolist(),
                q=(1.5125*(1-coarse_x/8)).tolist())
            (target/'branch_connection.json').write_text(json.dumps(saved))
            coarse_vectors=np.zeros((192,2));coarse_vectors[64:128,0]=(-1.)**np.arange(64)
            coarse_vectors[:64,1]=1
            classified['evaluations'][0].update(vectors_real=coarse_vectors.tolist(),
                vectors_imag=np.zeros_like(coarse_vectors).tolist(),retained_indices=[0,27],
                component_fractions=[np.zeros(28).tolist() for _ in range(3)])
            classified['evaluations'][0]['component_fractions'][1][0]=1.
            (target/'mode_classification.json').write_text(json.dumps(classified))
            solved=[]
            class RefinedHalfSpace:
                def __init__(self,transport,cells,*a):
                    self.cells=cells;self.x=8*np.expm1(2*np.linspace(0,1,cells+1))/np.expm1(2)
                def solve(self,q,seed):
                    solved.append(q);self.assert_seed=seed
                    np.testing.assert_allclose(seed,np.r_[1+self.x[:-1]/8,q*(1-self.x[1:-1]/8)],atol=1e-14)
                    return dict(gap=np.r_[seed[:96],2.],q=np.r_[q,seed[96:],0.],state=seed,history=[0.],field=2.5)
                def eigenmodes(self,p,wave,duals=False):
                    size=3*self.cells;modes=solve(np.diag(np.arange(1.,size+1)),np.eye(size),duals=duals)
                    basis=np.cos(np.pi*(np.arange(size)[:,None]+.5)*np.arange(size)/size)*np.sqrt(2/size)
                    basis[:,0]/=np.sqrt(2)
                    modes.update(vectors=basis,dual_vectors=basis.astype(complex))
                    return modes
            refined_fake=types.SimpleNamespace(HalfSpace=RefinedHalfSpace,Transport=lambda *a,**k:None,
                KAPPA=.7,adaptive_mode_step=module.adaptive_mode_step)
            with patch.dict(sys.modules,{'stability':refined_fake}),patch.object(sys,'argv',['runner','--worker','--refine']),patch('subprocess.run'),contextlib.redirect_stdout(io.StringIO()),np.errstate(all='raise'):
                runpy.run_path(str(target/'branch_connection.py'),run_name='__main__')
            refined=json.loads((target/'mode_refinement.json').read_text())
            self.assertNotIn('failure',refined);self.assertEqual(solved,[1.5125])
            self.assertEqual(refined['cells'],96);self.assertEqual(len(refined['evaluations']),1)
            self.assertEqual(refined['evaluations'][0]['field'],2.5)
            self.assertEqual(len(refined['evaluations'][0]['retained_indices']),64)
            projections=refined['evaluations'][0]['mesh_projections']
            self.assertEqual([p['coarse_index'] for p in projections],[0,27])
            self.assertTrue(all(len(p['scores'])==288 for p in projections))
            (target/'branch_connection.json').unlink();raw['qs']-=.01
            (target/'mode_continuation.json').write_text(json.dumps(raw))
            (target/'mode_continuation_admission.json').write_text(json.dumps(dict(pilot_admitted=True,
                input_sha256=hashlib.sha256((target/'mode_continuation.json').read_bytes()).hexdigest())))
            with patch.dict(sys.modules,{'stability':fake}),patch.object(sys,'argv',['runner','--worker']),patch('subprocess.run') as compiler:
                with self.assertRaisesRegex(ValueError,'same discretization and Qs'):
                    runpy.run_path(str(target/'branch_connection.py'),run_name='__main__')
                compiler.assert_not_called()

    def test_generalized_symmetric_problem(self):
        mass=np.diag([2.,3.]);operator=np.array([[4.,1.],[1.,6.]])
        result=solve(operator,mass)
        root=np.sqrt(np.diag(mass))
        expected=np.linalg.eigvalsh(operator/root[:,None]/root[None,:])
        np.testing.assert_allclose(result['values'],expected,atol=1e-14)
        self.assertLess(result['backward_errors'].max(),1e-14)

    def test_boundary_elimination_and_row_unit_covariance(self):
        operator=np.array([[2.,1.,0.],[1.,2.,0.],[1.,-1.,1.]])
        mass=np.diag([1.,1.,0.])
        result=solve(operator,mass,[2])
        np.testing.assert_allclose(result['values'],[1.,3.],atol=1e-14)
        self.assertLess(result['constraint_error'],1e-14)
        # Residual equation units change both J and M, not just J.
        rows=np.array([-7.,.03,200.])
        scaled=solve(rows[:,None]*operator,rows[:,None]*mass,[2])
        np.testing.assert_allclose(scaled['values'],result['values'],atol=1e-13)
        self.assertLess(scaled['backward_errors'].max(),1e-14)

    def test_even_crossing_and_zero_multiplicity_are_retained(self):
        for q in [-.1,0.,.1]:
            result=solve(np.diag([q*q,q,q,2.]),np.eye(4))
            values=result['values']
            self.assertEqual(np.count_nonzero(np.abs(values)<1e-12),3 if q==0 else 0)
            self.assertEqual(np.count_nonzero(values<0),2 if q<0 else 0)
            self.assertAlmostEqual(float(np.min(np.abs(values))),q*q)

    def test_complex_pair_is_not_discarded(self):
        result=solve(np.array([[0.,-1.],[1.,0.]]),np.eye(2))
        np.testing.assert_allclose(np.sort(result['values'].imag),[-1.,1.])
        self.assertLess(result['backward_errors'].max(),1e-14)

    def test_old_boundary_rows_cannot_be_given_dynamic_mass(self):
        with self.assertRaisesRegex(ValueError,'zero mass'):
            solve(np.eye(3),np.eye(3),[2])
        with self.assertRaises(np.linalg.LinAlgError):
            solve(np.array([[1.,0.],[1.,0.]]),np.diag([1.,0.]),[1])


if __name__=='__main__':unittest.main()
