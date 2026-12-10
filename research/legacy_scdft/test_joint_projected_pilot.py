"""Owner provenance, full selected coverage, independent dense IO and stale cases."""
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

from block_frobenius_algebra import mm,transpose,add,scale,eye,diagonal
from inverse_material_run import identity
from projected_gram_enclosure import projected_gram
import joint_projected_pilot as owner


class ProjectedPilotTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.compiled=tempfile.TemporaryDirectory();cls.exe=Path(cls.compiled.name)/'tile'
        subprocess.run(['cc','-std=c11','-O2','-fno-fast-math','-ffp-contract=off','-frounding-math',
            str(owner.R/'interval_tile_product.c'),'-lm','-o',str(cls.exe)],check=True,capture_output=True)

    @classmethod
    def tearDownClass(cls):cls.compiled.cleanup()

    def fixture(self,base):
        counts=[2,3];n=5;paths={}
        values=dict(state=[0.]*20+[.5]*5,c=[-1/16]*n,q=[2.]*n,d0=[.5]*n,
            derivative=[.25]*10,h=[-3/256]*2+[-2/256]*3,g=[3/8]*2+[2/8]*3,
            p=[3/8]*2+[2/8]*3,amax=[.125]*n,**{'column-square':[3/64]*2+[2/64]*3})
        for key,data in values.items():
            path=base/(key+'.bin');path.write_bytes(array('d',data).tobytes());paths[key]=str(path)
        umax=[]
        for side in range(2):
            path=base/f'umax{side}.bin';path.write_bytes(array('d',[1.]).tobytes());umax.append(str(path))
        box=lambda x:[[[x,x]]]
        files=[Path(p) for p in (*paths.values(),*umax,str(self.exe))]
        return dict(counts=counts,rank=1,paths=paths,umax=umax,
            blocks=[dict(w=box(.25),n=box(1-count/128),gram=box(float(count))) for count in counts],
            w0=box(.5),executable=str(self.exe),weight_error=0.,transforms=[[[1.]],[[1.]]],
            basis_gram_lower=2.,basis_gram_upper=3.,pins={str(p):identity(p) for p in files})

    def stage(self,base,data):
        args=[]
        for name in ('proof-m','proof-r','selection'):
            path=base/(name+'.json');path.write_text('{}');args.append(path)
        return owner.stage(*args,base/'run',native_total_before_s=0,native_cap_s=180)

    def terminal(self,m):
        root=Path(m['cwd']);out=root/'results/pilot';out.mkdir(parents=True)
        receipt=dict(status='PASS',exit=0,error=None,command=m['command'],cwd=m['cwd'],
            guard_source_sha256=m['guard_source_sha256'],continuous_deadline_s=180,wall_s=5,
            max_individual_descendant_rss_bytes=100,sampled_peak_group_rss_bytes=100)
        (out/'receipt.json').write_text(json.dumps(receipt));(out/'console.log').write_text('COMPLETE_JOINT_PROJECTED_PILOT 5\n')
        (root/'campaign_launch_watch.json').write_text(json.dumps(dict(phase='completed')))
        return out,receipt

    def test_binary_layout_both_input_sides_against_independent_dense_E(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);root=base/'out';root.mkdir();result=owner.engine(data,root)
            n,left=5,2;f=F
            a=[[f(1,8) if (i<left)!=(j<left) else f(0) for j in range(n)] for i in range(n)]
            u=[[f(1)] for _ in range(n)];q=[[f(2)] for _ in range(n)];c=[[f(-1,16)]*n]
            b0=add(eye(n),mm(mm(mm(u,[[f(1,2)]]),transpose(q)),diagonal([f(1,2)]*n)))
            t=eye(n)
            for first,last in ((0,left),(left,n)):
                block=add(eye(last-first),mm(mm(mm(u[first:last],[[f(1,4)]]),[c[0][first:last]]),diagonal([f(1,2)]*(last-first))))
                for i,row in enumerate(block):t[first+i][first:last]=row
            e=add(eye(n),scale(mm(mm(t,b0),add(eye(n),scale(mm(a,diagonal([f(1,4)]*n)),-1))),-1))
            basis=[[f(i<left),f(i>=left)] for i in range(n)];y=mm(transpose(basis),e)
            values=array('d');values.frombytes((root/owner.OUTPUTS[0]).read_bytes())
            for j in range(n):
                for i in range(2):
                    lo,hi=values[2*(j*2+i):2*(j*2+i)+2]
                    self.assertLessEqual(F(lo),y[i][j]);self.assertGreaterEqual(F(hi),y[i][j])
            covariance=mm(y,transpose(y))
            for i in range(2):
                for j in range(2):
                    lo,hi=result['covariance_intervals'][i][j]
                    self.assertLessEqual(F(lo),covariance[i][j]);self.assertGreaterEqual(F(hi),covariance[i][j])
            self.assertEqual(result['selected_input_columns'],5);self.assertEqual(result['exact_entry_controls'],4)
            self.assertFalse(result['full_input_coverage']);self.assertFalse(result['full_space_norm_certified'])
            self.assertEqual(owner.ranges(dict(counts=[66867,67940])),[(0,0,256),(1,66867,67123)])

    def test_basis_reconstructs_legacy_report_and_rejects_stale_or_wrong_context(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);pm={};items=[]
            for key in ('gram_manifest','gram_result'):
                path=base/(key+'.json');path.write_text('{}');pm[key]=str(path);items.append(identity(path))
            blocks=[]
            for side in (1,2):
                for suffix in ('singular','vt'):
                    path=base/f'block-{side}-factor-{suffix}.bin';path.write_bytes(array('d',[1.]).tobytes());items.append(identity(path))
                bounded=projected_gram(data['blocks'][side-1]['gram'],[[1.]])
                blocks.append(dict(side=side,candidates=[dict(width=1,transform_rows=[[1.]],**bounded)]))
            good=dict(inputs=items,input_factor_treated_as_exact_binary64=True,transform_treated_as_exact_binary64=True,blocks=blocks)
            report=base/'selection.json';report.write_text(json.dumps(good));pins={x['path']:x for x in items}
            selected=owner.basis(report,data,pm,dict(pins));self.assertEqual(selected['basis_gram_lower'],2.)
            other=base/'unaccepted';other.mkdir();replacement=other/'block-1-factor-singular.bin'
            replacement.write_bytes(array('d',[1.]).tobytes())
            substituted=copy.deepcopy(good)
            substituted['inputs']=[identity(replacement) if Path(x['path']).name==replacement.name else x for x in good['inputs']]
            report.write_text(json.dumps(substituted))
            with self.assertRaises(ValueError):owner.basis(report,data,pm,dict(pins))
            for change in ('missing-parent','wrong-side','stale-transform','wrong-Gram','unqualified','stale-payload'):
                bad=copy.deepcopy(good)
                if change=='missing-parent':bad['inputs']=bad['inputs'][1:]
                elif change=='wrong-side':bad['blocks'].reverse()
                elif change=='stale-transform':bad['blocks'][0]['candidates'][0]['transform_rows']=[[2.]]
                elif change=='wrong-Gram':bad['blocks'][1]['candidates'][0]['gram_eigenvalue_lower']=1.
                elif change=='unqualified':bad['transform_treated_as_exact_binary64']=False
                else:bad['inputs'][-1]['sha256']='changed'
                report.write_text(json.dumps(bad))
                with self.assertRaises(ValueError):owner.basis(report,data,pm,dict(pins))

    def test_nonzero_rank_two_C_and_Q_layout_against_dense_projection(self):
        from test_joint_projected_tile import box
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);n,rank,left=5,2,2
            a=[[F((3*i+2*j)%7-3,16) if (i<left)!=(j<left) else F(0) for j in range(n)] for i in range(n)]
            u=[[F((i+2)*(k+1)%5-2,8) for k in range(rank)] for i in range(n)]
            q=[[F((i+1)*(k+3)%7-3,8) for k in range(rank)] for i in range(n)]
            c=[[F((k+2)*(j+1)%5-2,16) for j in range(n)] for k in range(rank)]
            d0=[F(i+2,8) for i in range(n)];d=[F(i+3,16) for i in range(n)]
            w0=[[F(1),F(1,4)],[F(-1,2),F(3,4)]];ws=[w0,[[F(1,2),F(-1,4)],[F(1,4),F(5,4)]]]
            transforms=[[[F(1)],[F(1,4)]],[[F(1,2)],[F(-3,4)]]]
            t=eye(n);blocks=[];basis=[[F(0),F(0)] for _ in range(n)]
            for side,(first,last) in enumerate(((0,left),(left,n))):
                us=u[first:last];cs=[row[first:last] for row in c];ds=d0[first:last]
                ts=add(eye(last-first),mm(mm(mm(us,ws[side]),cs),diagonal(ds)))
                for i,row in enumerate(ts):t[first+i][first:last]=row
                ns=add(eye(rank),mm(mm(mm(ws[side],cs),diagonal(ds)),us))
                blocks.append(dict(w=box(ws[side]),n=box(ns),gram=box(mm(transpose(us),us))))
                Path(data['umax'][side]).write_bytes(array('d',[float(max(abs(row[k]) for row in us)) for k in range(rank)]).tobytes())
                for i,row in enumerate(mm(us,transforms[side])):basis[first+i][side]=row[0]
            bnew=mm(t,add(eye(n),mm(mm(mm(u,w0),transpose(q)),diagonal(d0))))
            e=add(eye(n),scale(mm(bnew,add(eye(n),scale(mm(a,diagonal(d)),-1))),-1))
            y=mm(transpose(basis),e)
            centers=dict(h=mm(mm(c,diagonal(d0)),a),g=mm(transpose(u),a),p=mm(mm(transpose(q),diagonal(d0)),a))
            values=dict(state=[0.]*20+list(d0),d0=d0,derivative=d+d,
                c=[c[k][j] for j in range(n) for k in range(rank)],q=[q[i][k] for k in range(rank) for i in range(n)],
                amax=[max(abs(row[j]) for row in a) for j in range(n)],
                **{'column-square':[sum(row[j]**2 for row in a) for j in range(n)]})
            for key,matrix in centers.items():values[key]=[matrix[k][j] for j in range(n) for k in range(rank)]
            for key,value in values.items():Path(data['paths'][key]).write_bytes(array('d',map(float,value)).tobytes())
            data.update(rank=rank,w0=box(w0),blocks=blocks,transforms=[[[float(x) for x in row] for row in s] for s in transforms])
            root=base/'out';root.mkdir();owner.engine(data,root)
            payload=array('d');payload.frombytes((root/owner.OUTPUTS[0]).read_bytes())
            for j in range(n):
                for i in range(2):
                    lo,hi=payload[2*(j*2+i):2*(j*2+i)+2]
                    self.assertLessEqual(F(lo),y[i][j]);self.assertGreaterEqual(F(hi),y[i][j])

    def test_unaccepted_incomplete_proof_and_budget_fail_before_staging(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base)
            for key in ('transforms','basis_gram_lower','basis_gram_upper'):data.pop(key)
            pm={k:'missing' for k in owner.proof.PARENTS};pm.update({k:v for k,v in data.items() if k!='pins'})
            pm.update(source_commit='qualified',source_ci=dict(conclusion='success',status='completed',headSha='qualified'))
            pr=dict(independent_persisted_recheck=True,source_ci=pm['source_ci'],independent_persisted_column_checks=5,
                    measured=dict(completed_input_columns=5,complete_stored_kernel_operator_bounds=True))
            for field,value in (('independent_persisted_recheck',False),('independent_persisted_column_checks',4),
                                ('source_ci',dict(conclusion='failure')),('measured',dict(completed_input_columns=4,complete_stored_kernel_operator_bounds=True))):
                with patch.object(owner,'accepted',return_value=(pm,{**pr,field:value},data['pins'])), \
                     patch.object(owner.proof,'parents',return_value=data),patch.object(owner,'basis') as basis:
                    with self.assertRaisesRegex(ValueError,'Unaccepted'):owner.parents('m','r','s')
                    basis.assert_not_called()
            with patch.object(owner,'parents') as parent:
                with self.assertRaisesRegex(ValueError,'reservation'):owner.stage('m','r','s',base/'bad',native_total_before_s=1,native_cap_s=180)
                parent.assert_not_called();self.assertFalse((base/'bad').exists())

    def test_terminal_recheck_saved_covariance_coverage_receipt_and_changed_inputs(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base)
            with patch.object(owner,'parents',side_effect=lambda *a:copy.deepcopy(data)):
                m=self.stage(base,data);mp=Path(m['cwd'])/'run-manifest.json'
                with contextlib.redirect_stdout(io.StringIO()):owner.run(mp)
                out,receipt=self.terminal(m);result=owner.analyze(mp)
                self.assertTrue(result['terminal_guard_pass']);self.assertEqual(result['independent_persisted_column_checks'],5)
                root=Path(m['cwd']);binary=root/owner.OUTPUTS[0];before=binary.read_bytes();values=array('d');values.frombytes(before);values[5]+=1;binary.write_bytes(values.tobytes())
                with self.assertRaisesRegex(ValueError,'persisted'):owner.analyze(mp)
                binary.write_bytes(before);progress=root/owner.OUTPUTS[1];old=progress.read_text();progress.write_text(old.splitlines()[0]+'\n')
                with self.assertRaisesRegex(ValueError,'coverage'):owner.analyze(mp)
                progress.write_text(old);(out/'receipt.json').write_text(json.dumps({**receipt,'status':'FAIL'}))
                with self.assertRaisesRegex(ValueError,'terminal'):owner.analyze(mp)
                (out/'receipt.json').write_text(json.dumps(receipt));path=Path(data['paths']['h']);path.write_bytes(path.read_bytes()+b'stale')
                with self.assertRaises(ValueError):owner.analyze(mp)

    def test_partial_failure_stale_payload_and_manifest_mutation_never_finish(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);actual=owner.projected_columns
            def fail_right(*args,**kwargs):
                if args[1]==1:raise RuntimeError('interrupted RIGHT')
                return actual(*args,**kwargs)
            root=base/'partial';root.mkdir()
            with patch.object(owner,'projected_columns',side_effect=fail_right):
                with self.assertRaisesRegex(RuntimeError,'interrupted'):owner.engine(data,root)
            self.assertEqual((root/owner.OUTPUTS[0]).stat().st_size,64);self.assertFalse((root/owner.OUTPUTS[2]).exists())
            with self.assertRaisesRegex(ValueError,'Fresh'):owner.engine(data,root)
            d0=Path(data['paths']['d0']);before=d0.read_bytes();d0.write_bytes(array('d',[1.]*5).tobytes())
            with self.assertRaisesRegex(ValueError,'D0'):owner.prepare(data)
            d0.write_bytes(before);path=Path(data['paths']['g']);before=path.read_bytes();path.write_bytes(before+b'stale')
            with self.assertRaisesRegex(ValueError,'shape'):owner.prepare(data)
            path.write_bytes(before)
            with patch.object(owner,'parents',side_effect=lambda *a:copy.deepcopy(data)):
                m=self.stage(base,data);mp=Path(m['cwd'])/'run-manifest.json';actual_engine=owner.engine
                def change(*args):
                    result=actual_engine(*args);mp.write_text(mp.read_text()+'\n');return result
                with patch.object(owner,'engine',side_effect=change):
                    with self.assertRaisesRegex(ValueError,'Changed projected manifest'):owner.run(mp)
                self.assertFalse((Path(m['cwd'])/owner.OUTPUTS[2]).exists())


if __name__=='__main__':unittest.main()
