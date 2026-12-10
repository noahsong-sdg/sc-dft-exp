from array import array
import contextlib
import copy
from fractions import Fraction as F
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from inverse_material_run import identity
import joint_proof_stream as owner


class StreamProofTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.compiled=tempfile.TemporaryDirectory();cls.exe=Path(cls.compiled.name)/'tile'
        subprocess.run(['cc','-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
            str(owner.R/'interval_tile_product.c'),'-lm','-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.compiled.cleanup()

    def fixture(self,base):
        counts=[2,3];n=5;paths={}
        values=dict(state=[0.]*20+[1.]*5,c=[0.]*n,q=[0.]*n,d0=[1.]*n,
            derivative=[.5]*10,curvature=[2.]*n,h=[0.]*n,g=[0.]*n,p=[0.]*n,
            amax=[.125]*n,**{'column-square':[3/64]*2+[2/64]*3})
        for key,data in values.items():
            path=base/(key+'.bin');path.write_bytes(array('d',data).tobytes());paths[key]=str(path)
        umax=[]
        for side in range(2):
            path=base/f'umax{side}.bin';path.write_bytes(array('d',[0.]).tobytes());umax.append(str(path))
        files=[Path(p) for p in (*paths.values(),*umax,str(self.exe))]
        return dict(counts=counts,rank=1,paths=paths,umax=umax,
            blocks=[dict(w=[[[1.,1.]]],n=[[[1.,1.]]],gram=[[[0.,0.]]]) for _ in counts],
            w0=[[[1.,1.]]],executable=str(self.exe),weight_error=0.,pins={str(p):identity(p) for p in files})

    def test_stream_both_sides_tail_columns_and_exact_aggregates(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);root=base/'out';root.mkdir()
            result=owner.engine(data,root,tile=2)
            self.assertEqual(result['completed_input_columns'],5);self.assertEqual(result['tiles'],3)
            values=array('d');values.frombytes((root/'proof-column-bounds.bin').read_bytes())
            for j in range(5):
                exact=F(3 if j<2 else 2,64)
                self.assertLessEqual(F(values[4*j]),exact);self.assertGreaterEqual(F(values[4*j+1]),exact)
                self.assertLessEqual(F(values[4*j+2]),exact/4);self.assertGreaterEqual(F(values[4*j+3]),exact/4)
            self.assertGreaterEqual(F(result['stored_kernel_defect_operator_upper'])**2,F(3,64))
            self.assertFalse(result['conditioned_equilibrium_verified'])
            with self.assertRaisesRegex(ValueError,'Fresh'):owner.engine(data,root)

    def test_nonzero_rank_two_file_layout_against_dense_operator(self):
        from block_frobenius_algebra import mm,transpose,add,scale,eye,diagonal
        from test_joint_column_tile_proof import box
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);n,rank,left=5,2,2
            a=[[F((3*i+2*j)%7-3,16) if (i<left)!=(j<left) else F(0) for j in range(n)] for i in range(n)]
            u=[[F((i+2)*(k+1)%5-2,8) for k in range(rank)] for i in range(n)]
            q=[[F((i+1)*(k+3)%7-3,8) for k in range(rank)] for i in range(n)]
            c=[[F((k+2)*(j+1)%5-2,16) for j in range(n)] for k in range(rank)]
            d0=[F(i+2,8) for i in range(n)];d=[F(i+3,16) for i in range(n)]
            w0=[[F(1),F(1,4)],[F(-1,2),F(3,4)]];ws=[w0,[[F(1,2),F(-1,4)],[F(1,4),F(5,4)]]]
            t=eye(n);blocks=[]
            for side,(first,last) in enumerate(((0,left),(left,n))):
                us=u[first:last];cs=[row[first:last] for row in c];ds=d0[first:last]
                ts=add(eye(last-first),mm(mm(mm(us,ws[side]),cs),diagonal(ds)))
                for i,row in enumerate(ts):t[first+i][first:last]=row
                ns=add(eye(rank),mm(mm(mm(ws[side],cs),diagonal(ds)),us))
                blocks.append(dict(w=box(ws[side]),n=box(ns),gram=box(mm(transpose(us),us))))
                Path(data['umax'][side]).write_bytes(array('d',[float(max(abs(row[k]) for row in us)) for k in range(rank)]).tobytes())
            ba=mm(mm(t,add(eye(n),mm(mm(mm(u,w0),transpose(q)),diagonal(d0)))),a)
            bnew=mm(t,add(eye(n),mm(mm(mm(u,w0),transpose(q)),diagonal(d0))))
            e=add(eye(n),scale(mm(bnew,add(eye(n),scale(mm(a,diagonal(d)),-1))),-1))
            centers=dict(h=mm(mm(c,diagonal(d0)),a),g=mm(transpose(u),a),p=mm(mm(transpose(q),diagonal(d0)),a))
            values=dict(state=[0.]*20+list(d0),d0=d0,derivative=d+d,
                c=[c[k][j] for j in range(n) for k in range(rank)],q=[q[i][k] for k in range(rank) for i in range(n)],
                amax=[max(abs(row[j]) for row in a) for j in range(n)],
                **{'column-square':[sum(row[j]**2 for row in a) for j in range(n)]})
            for key,matrix in centers.items():values[key]=[matrix[k][j] for j in range(n) for k in range(rank)]
            for key,value in values.items():Path(data['paths'][key]).write_bytes(array('d',map(float,value)).tobytes())
            data.update(rank=rank,w0=box(w0),blocks=blocks);root=base/'out';root.mkdir();owner.engine(data,root,tile=2)
            payload=array('d');payload.frombytes((root/'proof-column-bounds.bin').read_bytes())
            for j in range(n):
                for offset,target in enumerate((ba,e)):
                    exact=sum(row[j]**2 for row in target);lo,hi=payload[4*j+2*offset:4*j+2*offset+2]
                    self.assertLessEqual(F(lo),exact);self.assertGreaterEqual(F(hi),exact)

    def test_stale_shape_D0_and_partial_failure_never_finish(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base)
            for key,content in (('derivative',b'bad'),('d0',array('d',[2.]*5).tobytes())):
                root=base/key;root.mkdir();path=Path(data['paths'][key]);before=path.read_bytes();path.write_bytes(content)
                with self.assertRaises(ValueError):owner.engine(data,root)
                self.assertFalse((root/'proof-result.json').exists());path.write_bytes(before)
            root=base/'partial';root.mkdir();actual=owner.columns
            def fail_right(*args,**kwargs):
                if args[1]==1:raise RuntimeError('synthetic interrupted RIGHT block')
                return actual(*args,**kwargs)
            with patch.object(owner,'columns',side_effect=fail_right):
                with self.assertRaisesRegex(RuntimeError,'interrupted'):owner.engine(data,root,tile=2)
            self.assertEqual((root/'proof-column-bounds.bin').stat().st_size,2*32)
            self.assertFalse((root/'proof-result.json').exists())

    def test_singular_and_list_source_records_reject_stale_sources(self):
        with tempfile.TemporaryDirectory() as directory:
            source=Path(directory)/'source.py';source.write_text('original')
            report=Path(directory)/'report.json';item=identity(source)
            for record in (item,[item]):
                report.write_text(json.dumps(dict(source=record)));pins={}
                owner.report(report,pins);self.assertEqual(pins[str(source)],item)
                source.write_text('changed')
                with self.assertRaisesRegex(ValueError,'Changed proof component source'):owner.report(report,{})
                source.write_text('original')

    def test_curvature_must_match_complete_state_and_rank(self):
        with tempfile.TemporaryDirectory() as directory:
            state=Path(directory)/'state';state.write_bytes(b'fixture')
            fm={key:'missing' for key in owner.native.PARENTS}
            fm.update(counts=[2,3],rank=1,beta=2,temperature_kelvin=2,upath='u',cpath='c',
                      statepath=str(state),source_ci={'conclusion':'success'})
            fr=dict(independent_persisted_recheck=True,source_ci=fm['source_ci'],
                    measured=dict(complete_summaries=True,completed_left_rows=2,all_projection_entries_finite=15))
            gr=dict(measured=dict(input_factor_treated_as_exact_binary64=True))
            ns=dict(rank=1,chosen_W_treated_as_exact=True,exact_inverse_assumed=False,U_equals_AQ_assumed=False)
            deriv=dict(counts=[2,3],beta=2,temperature_kelvin=2,inputs=[identity(state)])
            curv={**deriv,'rank':1,'derivative_is_uniform_over_all_real_gaps':True}
            for field,value in (('inputs',[{**identity(state),'sha256':'other-state'}]),('rank',2)):
                with patch.object(owner,'accepted',side_effect=[(fm,fr,{}),(fm,{},{}),(fm,gr,{})]), \
                     patch.object(owner.native,'parents',return_value={**fm,'pins':{}}), \
                     patch.object(owner,'report',side_effect=[ns,deriv,{**curv,field:value}]):
                    with self.assertRaisesRegex(ValueError,'Different complete derivative/N context'):
                        owner.parents(*(['missing']*10))

    def test_N_report_binds_nested_chosen_matrices_and_accepted_parent(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);rm=dict(cwd=str(root),counts=[2,3]);top=[]
            for key in ('upath','cpath','diagonal_path'):
                path=root/key;path.write_text(key);rm[key]=str(path);top.append(identity(path))
            manifest=root/'manifest.json';result=root/'result.json'
            manifest.write_text('{}');result.write_text('{}');top.extend(map(identity,(manifest,result)))
            blocks=[]
            for side,count in enumerate(rm['counts'],1):
                paths=[root/f'block-{side}-{label}.bin' for label in ('matrix','inverse')]
                for path in paths:path.write_text(path.name)
                blocks.append(dict(side=side,states=count,inputs=list(map(identity,paths))))
            ns=dict(inputs=top,blocks=blocks)
            # Frozen report schema has no chosen inverse in top-level inputs.
            owner.N_context(ns,rm,manifest,result)
            for change in ('missing-parent','stale-inverse','wrong-order','missing-matrix'):
                bad=copy.deepcopy(ns)
                if change=='missing-parent':bad['inputs']=bad['inputs'][:-1]
                elif change=='stale-inverse':bad['blocks'][1]['inputs'][1]['sha256']='stale'
                elif change=='wrong-order':bad['blocks'].reverse()
                else:bad['blocks'][0]['inputs']=bad['blocks'][0]['inputs'][1:]
                with self.assertRaises(ValueError):owner.N_context(bad,rm,manifest,result)

    def test_strict_executable_compile_record_required(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'compile.json';exe=identity(self.exe);ci={'conclusion':'success'}
            build=dict(source_ci=ci,source=identity(owner.R/'interval_tile_product.c'),executable=exe,
                compile_command=['cc','-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
                                 str(owner.R/'interval_tile_product.c'),'-lm','-o',str(self.exe)])
            good=dict(build=build,terminal=dict(exit=0,source_ci=ci,executable=exe))
            path.write_text(json.dumps(good));self.assertEqual(owner.interval_executable(path,{}),exe)
            for field,value in (('compile_command',['cc','-ffast-math']),('source_ci',{'conclusion':'failure'}),
                                ('source',{**build['source'],'sha256':'changed'})):
                changed=copy.deepcopy(good);changed['build'][field]=value;path.write_text(json.dumps(changed))
                with self.assertRaisesRegex(ValueError,'Unqualified'):owner.interval_executable(path,{})

    def test_reservation_and_unqualified_native_parent_rejected(self):
        with patch.object(owner,'parents') as parents:
            with self.assertRaisesRegex(ValueError,'reservation'):owner.stage(*(['missing']*11),
                native_total_before_s=36004.44660149794,native_cap_s=36500)
            parents.assert_not_called()
        fm={key:'missing' for key in owner.native.PARENTS};fm.update(counts=[2,3],rank=1)
        with patch.object(owner,'accepted',return_value=(fm,{},{})),patch.object(owner.native,'parents',return_value=dict(counts=[2,3],rank=1,pins={})):
            with self.assertRaisesRegex(ValueError,'Unaccepted'):owner.parents(*(['missing']*10))

    def test_manifest_changed_during_run_never_finishes(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);args=[]
            for key in owner.PARENTS:
                path=base/(key+'.json');path.write_text('{}');args.append(path)
            root=base/'owned';actual=owner.engine
            with patch.object(owner,'parents',side_effect=lambda *a:copy.deepcopy(data)):
                owner.stage(*args,root,native_total_before_s=0,native_cap_s=3000)
                manifest=root/'run-manifest.json'
                def changed(*a,**k):
                    result=actual(*a,**k);manifest.write_text(manifest.read_text()+'\n');return result
                with patch.object(owner,'engine',side_effect=changed):
                    with self.assertRaisesRegex(ValueError,'Changed proof manifest'):owner.run(manifest)
                self.assertFalse((root/'proof-result.json').exists())

    def test_staging_terminal_readback_and_changed_inputs(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);args=[]
            for key in owner.PARENTS:
                p=base/(key+'.json');p.write_text('{}');args.append(p)
            root=base/'owned'
            with patch.object(owner,'parents',side_effect=lambda *a:copy.deepcopy(data)):
                m=owner.stage(*args,root,native_total_before_s=0,native_cap_s=3000)
                with contextlib.redirect_stdout(io.StringIO()):owner.run(root/'run-manifest.json')
                output=root/'results/proof';output.mkdir(parents=True)
                receipt=dict(status='PASS',exit=0,error=None,command=m['command'],cwd=m['cwd'],
                    guard_source_sha256=m['guard_source_sha256'],continuous_deadline_s=3000,wall_s=5,
                    max_individual_descendant_rss_bytes=100,sampled_peak_group_rss_bytes=100)
                rp=output/'receipt.json';rp.write_text(json.dumps(receipt))
                (output/'console.log').write_text('COMPLETE_STORED_KERNEL_COLUMN_PROOF 5\n')
                (root/'campaign_launch_watch.json').write_text(json.dumps({'phase':'completed'}))
                result=owner.analyze(root/'run-manifest.json');self.assertTrue(result['terminal_guard_pass'])
                self.assertEqual(result['independent_persisted_column_checks'],5)
                binary=root/'proof-column-bounds.bin';before=binary.read_bytes();values=array('d');values.frombytes(before);values[1]*=2;binary.write_bytes(values.tobytes())
                with self.assertRaisesRegex(ValueError,'aggregate'):owner.analyze(root/'run-manifest.json')
                binary.write_bytes(before)
                progress=root/'proof-progress.jsonl';before=progress.read_bytes();progress.write_text('')
                with self.assertRaisesRegex(ValueError,'progress'):owner.analyze(root/'run-manifest.json')
                progress.write_bytes(before)
                rp.write_text(json.dumps({**receipt,'status':'FAIL'}))
                with self.assertRaisesRegex(ValueError,'terminal'):owner.analyze(root/'run-manifest.json')
                rp.write_text(json.dumps(receipt));path=Path(data['paths']['h']);path.write_bytes(path.read_bytes()+b'stale')
                with self.assertRaises(ValueError):owner.analyze(root/'run-manifest.json')


if __name__=='__main__':unittest.main()
