"""Coupled interface, physical row weights and first-loss solver controls."""
import contextlib
import hashlib
import io
import json
import shutil
import tempfile
import subprocess
import importlib.util
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import numpy as np

ROOT=Path(__file__).parent/'srf'
def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+'.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
born=load('born_cell');film=load('cell_film')
with patch.dict(sys.modules,{'cell_film':film,'born_cell':born}):coupled=load('cell_stack')


class CellStackTests(unittest.TestCase):
    def model(self):
        hc=np.array([.13,.27,.6]);hs=np.array([.1,.3,.8]);rule=(np.arange(8),np.ones(8))
        def coat(gap,q,k):return born.evaluate(gap,q,hc,.2,3.,rule,1.,k,4,8)
        def nb(gap,q,k):return born.evaluate(gap,q,hs,.2,0.,rule,1.,k,4,8)
        return coupled.Stack(coat,nb,hc,hs,.5,.2,.1)

    def test_interrupted_progress_recovers_an_accepted_state_without_aliasing(self):
        model=self.model();seed=np.r_[np.ones(6),np.zeros(6)]
        expected=model.solve(.2,seed);saved=[]
        def observe(state,history):
            saved.append((state.copy(),history))
            state[:]=-999.  # The observer cannot mutate the live Newton state.
            if len(history)==2:raise InterruptedError('simulated interruption')
        with self.assertRaises(InterruptedError):model.solve(.2,seed,progress=observe)
        state,history=saved[-1]
        self.assertIsInstance(history,tuple)
        residual=model.assemble(state,.2)[0]
        self.assertAlmostEqual(max(abs(residual)),history[-1])
        self.assertLess(history[-1],history[0])
        recovered=model.solve(.2,state)
        np.testing.assert_allclose(recovered['state'],expected['state'],atol=2e-9,rtol=2e-9)

    def test_interface_and_full_implicit_jacobian(self):
        model=self.model();state=np.r_[[.8,.85,.9,.9,.95,.99],[.4,.35,.3,.25,.12,.03]]
        _,jac,profile=model.assemble(state,.45);eps=1e-5
        for column in range(len(state)):
            direction=np.zeros(len(state));direction[column]=eps
            plus=model.assemble(state+direction,.45)[0];minus=model.assemble(state-direction,.45)[0]
            np.testing.assert_allclose((plus-minus)/(2*eps),jac[:,column],atol=2e-8,rtol=2e-7)
        # One interface field is shared by both adjacent volumes.
        n=model.nc
        expected=(state[model.n+n]-state[model.n+n-1])/((model.h[n-1]+model.h[n])/2)
        self.assertAlmostEqual(profile['magnetic'][n],expected,places=14)

    def test_coupled_zero_field_and_work_reciprocity(self):
        model=self.model();profile=model.solve(0.,np.r_[np.ones(6),np.zeros(6)])
        np.testing.assert_allclose(profile['gap'],1.,atol=3e-12)
        np.testing.assert_allclose(profile['magnetic'],0.,atol=1e-14)
        result=coupled.spectrum(model.zero_wave(profile),model.work_weights())
        self.assertLess(result['asymmetry'],2e-12)
        self.assertGreater(min(result['eigenvalues'].real),0.)
        self.assertLess(max(abs(result['eigenvalues'].imag)),1e-12)

    def test_branch_tangent_and_fixed_field_boundary(self):
        model=self.model();seed=np.r_[np.ones(6),np.linspace(.19,.01,6)]
        profile=model.solve(.2,seed);tangent,slope=model.branch_tangent(profile);eps=1e-4
        plus=model.solve(.2+eps,profile['state']);minus=model.solve(.2-eps,profile['state'])
        np.testing.assert_allclose((plus['state']-minus['state'])/(2*eps),tangent,atol=3e-8,rtol=2e-6)
        self.assertAlmostEqual((plus['magnetic'][0]-minus['magnetic'][0])/(2*eps),slope,places=7)
        matrix=model.zero_wave(profile)
        expected=np.zeros(12);expected[6]=-slope/model.h[0]
        np.testing.assert_allclose(matrix@tangent,expected,atol=2e-12)
        result=coupled.spectrum(matrix,model.work_weights())
        self.assertLess(result['asymmetry'],2e-12)

    def test_nonuniform_finite_wave_work_conjugacy(self):
        h=np.array([.1,.4,.8]);gap=np.array([.8,.9,.95]);coefficient=.1;wave=.5
        r=born.evaluate(gap,[1.1,.7,.2],h,.2,3.,(np.arange(8),np.ones(8)),1.,wave,4,8)
        matrix=coupled.finite_wave_matrix(r,h,wave,coefficient)
        factor=np.pi/(2*np.sqrt(6)*coefficient)
        weights=np.r_[h,np.full(2,factor),h*factor]
        result=coupled.spectrum(matrix,weights)
        self.assertLess(result['asymmetry'],2e-12)
        self.assertGreater(min(result['eigenvalues'].real),0.)
        for column in range(matrix.shape[1]):
            vector=result['vectors'][:,column]
            np.testing.assert_allclose(weights*(matrix@vector),result['eigenvalues'][column]*vector,atol=2e-12)

    def test_single_material_bulk_path(self):
        widths=np.array([.1,.3,.8]);rule=(np.arange(8),np.ones(8))
        def transport(gap,q,k):return born.evaluate(gap,q,widths,.2,0.,rule,1.,k,4,8)
        model=coupled.Background([(transport,widths,1.,.1)])
        profile=model.solve(.1,np.r_[np.ones(3),[.09,.06,.01]])
        self.assertLess(profile['history'][-1],2e-8)
        self.assertEqual(len(profile['responses']),1)
        eig=coupled.spectrum(model.zero_wave(profile),model.work_weights())
        self.assertLess(eig['asymmetry'],2e-12)
        self.assertGreater(eig['eigenvalues'][0].real,0.)

    def test_layer_domain_boundaries(self):
        for layers in [[],[(None,[.1],1.,.1)],[(None,[.1,.2],0.,.1)],[(None,[.1,.2],1.,-.1)]]:
            with self.assertRaises(ValueError):coupled.Background(layers)

    def test_fixed_field_map_matches_original_boundary_and_full_jacobian(self):
        stability=load('stability')
        with patch.dict(sys.modules,{'born_cell':born,'cell_stack':coupled,'stability':stability}):
            mapping=load('exploratory_map')
        original=self.model();seed=np.r_[np.ones(6),np.linspace(.19,.01,6)]
        reference=original.solve(.2,seed);field=reference['magnetic'][0]
        layers=[(call,original.h[a:b]/scale,scale,original.c[a]) for a,b,scale,call in original.layers]
        model=mapping.FieldBackground(layers)
        result=model.solve(field,seed)
        np.testing.assert_allclose(result['state'],reference['state'],atol=3e-7)
        self.assertAlmostEqual(result['surface_q'],.2,places=7)
        self.assertAlmostEqual(result['magnetic'][0],field,places=12)
        np.testing.assert_allclose(model.zero_wave(result),original.zero_wave(reference),atol=2e-7)
        np.testing.assert_allclose(model.branch_tangent(result)[0],original.branch_tangent(reference)[0],atol=2e-7)
        residual,jac,_=model.assemble(result['state'],field);eps=1e-5
        self.assertLess(max(abs(residual)),2e-8)
        for column in range(len(seed)):
            step=np.zeros(len(seed));step[column]=eps
            difference=(model.assemble(result['state']+step,field)[0]-model.assemble(result['state']-step,field)[0])/(2*eps)
            np.testing.assert_allclose(difference,jac[:,column],atol=2e-8,rtol=2e-7)

    def test_map_rejects_nonfinite_spectrum_diagnostics(self):
        stability=load('stability')
        with patch.dict(sys.modules,{'born_cell':born,'cell_stack':coupled,'stability':stability}):
            mapping=load('exploratory_map')
        for key,value in [('eigenvalues',np.array([np.nan])),('asymmetry',float('nan'))]:
            result=dict(eigenvalues=np.array([1.+0j]),vectors=np.ones((1,1)),asymmetry=0.)
            result[key]=value
            with patch.object(mapping,'spectrum',return_value=result):
                with self.assertRaisesRegex(RuntimeError,'Nonfinite spectrum'):
                    mapping.eigen_record(np.ones((1,1)),np.ones(1))

    def test_map_geometry_changes_only_coating_extent_and_interpolation_is_local(self):
        stability=load('stability')
        with patch.dict(sys.modules,{'born_cell':born,'cell_stack':coupled,'stability':stability}):
            mapping=load('exploratory_map')
        material={'xi0_model_nm':5.}
        h=mapping.widths(16,32,150.,material);other=mapping.widths(16,32,250.,material)
        self.assertAlmostEqual(sum(h[0]),30.)
        self.assertAlmostEqual(sum(h[1]),8.)
        np.testing.assert_array_equal(h[1],other[1])
        self.assertGreater(min(np.concatenate(h)),0.)
        old={'widths':[[.1,.2],[.3,.4]],'gap':[1.,1.,2.,2.],'potential':[3.,3.,4.,4.]}
        values=mapping.interpolate(old,h)
        np.testing.assert_array_equal(values,np.r_[np.ones(16),np.full(32,2.),np.full(16,3.),np.full(32,4.)])

    def test_failed_inner_born_trial_is_backtracked_and_reconverged(self):
        model=self.model();seed=np.r_[np.ones(6),np.linspace(.19,.01,6)]
        expected=model.solve(.2,seed);assemble=model.assemble;states=[]
        def evaluated(state,qs):
            states.append(state.copy())
            if len(states)==2:raise born.BornConvergenceError('Cell Born line search failed.')
            return assemble(state,qs)
        with patch.object(model,'assemble',side_effect=evaluated):result=model.solve(.2,seed)
        np.testing.assert_allclose(states[2]-seed,(states[1]-seed)/2,atol=1e-15)
        np.testing.assert_allclose(result['state'],expected['state'],atol=2e-8)
        self.assertLess(result['history'][-1],2e-8)
        self.assertGreater(np.max(abs(result['state']-seed)),1e-4)

    def test_inner_failure_does_not_hide_invalid_seed_or_unrelated_error(self):
        model=self.model();seed=np.r_[np.ones(6),np.linspace(.19,.01,6)]
        with patch.object(model,'assemble',side_effect=born.BornConvergenceError('invalid seed')):
            with self.assertRaisesRegex(born.BornConvergenceError,'invalid seed'):model.solve(.2,seed)
        first=model.assemble(seed,.2)
        for error in [RuntimeError('unrelated error'),ValueError('invalid inputs')]:
            with patch.object(model,'assemble',side_effect=[first,error]):
                with self.assertRaisesRegex(type(error),str(error)):model.solve(.2,seed)

    def test_all_inner_trials_failing_never_returns_a_stale_profile(self):
        model=self.model();seed=np.r_[np.ones(6),np.linspace(.19,.01,6)]
        first=model.assemble(seed,.2);failure=born.BornConvergenceError('trial failed')
        with patch.object(model,'assemble',side_effect=[first]+[failure]*12) as assemble:
            with self.assertRaisesRegex(RuntimeError,'Coupled cell Newton line search failed'):
                model.solve(.2,seed)
        self.assertEqual(assemble.call_count,13)

    def test_failed_reconvergence_never_promotes_stale_seed_or_blocks_other_materials(self):
        stability=load('stability')
        with patch.dict(sys.modules,{'born_cell':born,'cell_stack':coupled,'stability':stability}):
            study=load('cell_stack_pilot')
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            for name in ['born_coating_depth64_corrected.json','cell_stack_pilot.json',
                         'born_cell.py','cell_stack.py','cell_stack_pilot.py']:
                shutil.copyfile(ROOT/name,target/name)
            stale=json.loads((target/'cell_stack_pilot.json').read_text())
            stale['cases'][0]['gap'][0]+=.1
            (target/'cell_stack_pilot.json').write_text(json.dumps(stale))
            study.__file__=str(target/'cell_stack_pilot.py')
            with patch.object(study,'evaluate',side_effect=RuntimeError('reconvergence failed')) as call:
                with patch.dict(sys.modules,{'cell_stack':coupled}),contextlib.redirect_stdout(io.StringIO()):
                    study.comparison()
            result=json.loads((target/'cell_stack_comparison.json').read_text())
            self.assertEqual([c['system'] for c in result['cases']],['nb','coating','stack'])
            self.assertEqual(call.call_count,3)
            for case in result['cases']:
                self.assertEqual(case['failure'],'reconvergence failed')
                self.assertNotIn('field_tesla',case)
                self.assertNotIn('zero_wave',case)

    def test_study_cli_help_has_no_conflicting_options(self):
        result=subprocess.run([sys.executable,str(ROOT/'cell_stack_pilot.py'),'--help'],capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        for option in ['--comparison','--critical','--nb-reference','--coating-q','--nb-controls','--stack-refined','--coating-search','--coating-controls','--coating-resume','--coating-bulk','--energy-reference','--coating-minimum']:
            self.assertIn(option,result.stdout)

    def test_refined_upper_seed_preserves_pilot_and_reconverges(self):
        stability=load('stability')
        with patch.dict(sys.modules,{'born_cell':born,'cell_stack':coupled,'stability':stability}):
            study=load('cell_stack_pilot')
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            for name in ['born_coating_depth64_corrected.json','cell_stack_pilot.json',
                         'cell_stack_comparison.json','born_cell.py','cell_stack.py','cell_stack_pilot.py']:
                shutil.copyfile(ROOT/name,target/name)
            prior=(target/'cell_stack_pilot.json').read_bytes()
            study.__file__=str(target/'cell_stack_pilot.py')
            with patch.object(coupled.Stack,'solve',side_effect=RuntimeError('test stop')) as solve:
                with self.assertRaisesRegex(RuntimeError,'test stop'):study.main(True)
            qs,seed=solve.call_args.args
            self.assertEqual(qs,10.65)
            self.assertEqual(seed.shape,(120,))
            self.assertTrue(np.isfinite(seed).all())
            self.assertEqual((target/'cell_stack_pilot.json').read_bytes(),prior)
            saved=json.loads((target/'cell_stack_refined.json').read_text())
            self.assertEqual(len(saved['cases']),1)
            self.assertEqual(saved['cases'][0]['failure'],'test stop')
            self.assertNotIn('field_tesla',saved['cases'][0])

    def test_coating_search_withholds_stale_background_on_failure(self):
        stability=load('stability')
        with patch.dict(sys.modules,{'born_cell':born,'cell_stack':coupled,'stability':stability}):
            study=load('cell_stack_pilot')
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            for name in ['born_coating_depth64_corrected.json','cell_stack_pilot.json',
                         'cell_stack_comparison.json','cell_stack_critical.json',
                         'born_cell.py','cell_stack.py','cell_stack_pilot.py']:
                shutil.copyfile(ROOT/name,target/name)
            stale=json.loads((target/'cell_stack_pilot.json').read_text())
            stale['cases'][-1]['gap'][0]+=.1
            (target/'cell_stack_pilot.json').write_text(json.dumps(stale))
            prior=(target/'cell_stack_pilot.json').read_bytes()
            study.__file__=str(target/'cell_stack_pilot.py')
            with patch.object(coupled.Background,'solve',side_effect=RuntimeError('stale background')):
                with patch.dict(sys.modules,{'cell_stack':coupled}),contextlib.redirect_stdout(io.StringIO()):
                    study.coating_search()
            saved=json.loads((target/'cell_coating_search.json').read_text())
            self.assertEqual(len(saved['cases']),1)
            self.assertEqual(saved['cases'][0]['failure'],'stale background')
            self.assertNotIn('field_tesla',saved['cases'][0])
            self.assertEqual(saved['cases'][0]['modes'],[])
            self.assertNotIn('sampled_crossing',saved)
            self.assertEqual((target/'cell_stack_pilot.json').read_bytes(),prior)

    def test_interrupted_coating_modes_cannot_cross_backgrounds(self):
        stability=load('stability')
        with patch.dict(sys.modules,{'born_cell':born,'cell_stack':coupled,'stability':stability}):
            study=load('cell_stack_pilot')
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            for name in ['born_coating_depth64_corrected.json','cell_stack_pilot.json',
                         'cell_stack_comparison.json','cell_stack_critical.json',
                         'born_cell.py','cell_stack.py','cell_stack_pilot.py']:
                shutil.copyfile(ROOT/name,target/name)
            saved=json.loads((target/'cell_stack_pilot.json').read_text())['cases'][-1]
            prior=dict(saved,widths=[(np.diff(saved['common_edges_coating'])/                .12745242909525129).tolist(),np.diff(saved['nb_edges']).tolist()])
            prior['gap']=saved['gap'][:];prior['gap'][0]+=.1
            prior['modes']=[dict(wave=.125,lowest_real=-1.)]
            pins={name:hashlib.sha256((target/name).read_bytes()).hexdigest() for name in
                ['born_coating_depth64_corrected.json','cell_stack_pilot.json',
                 'cell_stack_comparison.json','cell_stack_critical.json','cell_stack.py']}
            (target/'cell_coating_search_initial.json').write_text(json.dumps(dict(cases=[prior],source_sha256=pins)))
            profile=dict(gap=np.array(saved['gap']),potential=np.array(saved['potential']),
                         magnetic=np.zeros(61),history=[0.])
            study.__file__=str(target/'cell_stack_pilot.py')
            with patch.object(coupled.Background,'solve',return_value=profile):
                with patch.dict(sys.modules,{'cell_stack':coupled}),contextlib.redirect_stdout(io.StringIO()):
                    with self.assertRaisesRegex(ValueError,'different background'):study.coating_search(resume=True)
            result=json.loads((target/'cell_coating_search.json').read_text())
            self.assertEqual(result['cases'][0]['modes'],[])
            self.assertNotIn('sampled_crossing',result)
            pins['born_coating_depth64_corrected.json']='0'*64
            (target/'cell_coating_search_initial.json').write_text(json.dumps(dict(cases=[prior],source_sha256=pins)))
            with patch.dict(sys.modules,{'cell_stack':coupled}):
                with self.assertRaisesRegex(ValueError,'different scientific inputs'):study.coating_search(resume=True)

    def test_minimum_failure_preserves_existing_brackets(self):
        stability=load('stability')
        with patch.dict(sys.modules,{'born_cell':born,'cell_stack':coupled,'stability':stability}):
            study=load('cell_stack_pilot')
        with tempfile.TemporaryDirectory() as directory:
            target=Path(directory)
            names=['born_coating_depth64_corrected.json','cell_stack_pilot.json',
                   'cell_stack_comparison.json','cell_stack_critical.json','cell_coating_band.json',
                   'cell_coating_upper.json','cell_coating_search.json','born_cell.py',
                   'cell_stack.py','cell_stack_pilot.py']
            for name in names:shutil.copyfile(ROOT/name,target/name)
            parents={name:(target/name).read_bytes() for name in names if name.endswith('.json')}
            study.__file__=str(target/'cell_stack_pilot.py')
            with patch.object(coupled.Background,'solve',side_effect=RuntimeError('fresh minimum failed')):
                with patch.dict(sys.modules,{'cell_stack':coupled}),contextlib.redirect_stdout(io.StringIO()):
                    study.coating_search(bulk_only=True,minimum=True)
            saved=json.loads((target/'cell_coating_minimum.json').read_text())
            self.assertNotIn('parabolic_wave_proposal',saved)
            for case in saved['cases']:
                self.assertEqual(case['modes'],[])
                self.assertNotIn('field_tesla',case)
                self.assertEqual(case['failure'],'fresh minimum failed')
            for name,content in parents.items():self.assertEqual((target/name).read_bytes(),content)

    def test_wave_crossings_ignore_positive_small_eigenvalues_and_coordinate_scaling(self):
        stability=load('stability')
        with patch.dict(sys.modules,{'born_cell':born,'cell_stack':coupled,'stability':stability}):
            study=load('cell_stack_pilot')
        def case(q,values):
            return dict(surface_q=q,field_tesla=.3+q/10,widths=[[.1,.3]],polar=8,azimuths=16,
                modes=[dict(wave=k,lowest_real=v) for k,v in values])
        cases=[case(1.3,[(.5,1.),(.7,10.),(2.,1e-15)]),
               case(1.5,[(.5,-1.),(.7,-30.),(2.,5e-16)])]
        found=study.wave_crossings(cases)
        self.assertEqual([v['wave'] for v in found],[.7,.5])
        self.assertAlmostEqual(found[0]['next_probe_q'],1.35)
        self.assertAlmostEqual(found[1]['next_probe_q'],1.4)
        for c in cases:
            for m in c['modes']:m['lowest_real']*=100 if m['wave']==.5 else .001
        self.assertEqual(study.wave_crossings(cases),found)
        cases[1]['widths']=[[.1,.2,.1]]
        with self.assertRaisesRegex(ValueError,'matched discretization'):study.wave_crossings(cases)

    def test_figure_denominator_is_temperature_dependent_not_headline_bc0(self):
        stability=load('stability');bcs=load('bcs_reference')
        with patch.dict(sys.modules,{'born_cell':born,'cell_stack':coupled,
                                    'stability':stability,'bcs_reference':bcs}):
            study=load('cell_stack_pilot')
            units=study.nb_reference_units(.2749294611719659)
        self.assertAlmostEqual(units['bc_temperature_over_bc0'],.956800107564,places=8)
        self.assertAlmostEqual(units['independent_matsubara_ratio'],
                               units['bc_temperature_over_bc0'],places=7)
        self.assertAlmostEqual(units['field_over_bc0'],1.37464730586,places=9)
        self.assertAlmostEqual(units['field_over_bc_temperature'],1.43671316,places=7)
        # A historical receipt's headline approximation is not an acceptance target.
        stale={'reference_field_over_bc0':1.44}
        self.assertGreater(abs(units['field_over_bc0']/stale['reference_field_over_bc0']-1),.04)
        self.assertLess(abs(units['field_over_bc_temperature']/1.44-1),.003)
        self.assertNotIn('passed',units)

    def test_spectrum_preserves_double_negative_modes_and_asymmetry(self):
        matrix=np.diag([-2.,-1.,3.]);result=coupled.spectrum(matrix,np.ones(3))
        np.testing.assert_allclose(result['eigenvalues'],[-2.,-1.,3.])
        matrix[0,1]=.5
        self.assertGreater(coupled.spectrum(matrix,np.ones(3))['asymmetry'],.1)


if __name__=='__main__':unittest.main()
