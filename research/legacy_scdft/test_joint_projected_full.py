from array import array
import contextlib
import copy
from fractions import Fraction as F
import io
import itertools
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from block_frobenius_algebra import mm,transpose,add,scale,eye,diagonal
from block_frobenius_enclosure import outward
from inverse_material_run import identity
import joint_projected_full as owner
import test_joint_projected_pilot as fixtures


def determinant(a):
    if len(a)==1:return a[0][0]
    return sum((-1)**j*a[0][j]*determinant([row[:j]+row[j+1:] for row in a[1:]]) for j in range(len(a)))


class CompleteProjectedTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):fixtures.ProjectedPilotTest.setUpClass.__func__(cls)
    @classmethod
    def tearDownClass(cls):fixtures.ProjectedPilotTest.tearDownClass.__func__(cls)

    def fixture(self,base):
        d=fixtures.ProjectedPilotTest.fixture(self,base);d['total_defect_square_upper']=1.;return d

    def stage(self,base):
        paths=[]
        for name in owner.PARENTS:
            path=base/(name+'.json');path.write_text('{}');paths.append(path)
        return owner.stage(*paths,base/'run',native_total_before_s=0,native_cap_s=owner.SECONDS)

    def terminal(self,m,n=5):
        root=Path(m['cwd']);out=root/'results/projected';out.mkdir(parents=True)
        r=dict(status='PASS',exit=0,error=None,command=m['command'],cwd=m['cwd'],guard_source_sha256=m['guard_source_sha256'],continuous_deadline_s=owner.SECONDS,wall_s=5,max_individual_descendant_rss_bytes=100,sampled_peak_group_rss_bytes=100)
        (out/'receipt.json').write_text(json.dumps(r));(out/'console.log').write_text(f'COMPLETE_JOINT_PROJECTED_FULL {n}\n')
        (root/'campaign_launch_watch.json').write_text(json.dumps(dict(phase='completed')));return out,r

    def test_complete_dense_covariance_and_independent_operator_psd(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);d=self.fixture(base);n=5;left=2
            a=[[F(1,8) if (i<left)!=(j<left) else F(0) for j in range(n)] for i in range(n)]
            u=[[F(1)] for _ in range(n)];q=[[F(2)] for _ in range(n)];c=[[F(-1,16)]*n]
            b=add(eye(n),mm(mm(mm(u,[[F(1,2)]]),transpose(q)),diagonal([F(1,2)]*n)));t=eye(n)
            for first,last in ((0,left),(left,n)):
                block=add(eye(last-first),mm(mm(mm(u[first:last],[[F(1,4)]]),[c[0][first:last]]),diagonal([F(1,2)]*(last-first))))
                for i,row in enumerate(block):t[first+i][first:last]=row
            e=add(eye(n),scale(mm(mm(t,b),add(eye(n),scale(mm(a,diagonal([F(1,4)]*n)),-1))),-1))
            d['total_defect_square_upper']=outward(sum(x*x for row in e for x in row),True)
            root=base/'out';root.mkdir();r=owner.engine(d,root)
            basis=[[F(i<left),F(i>=left)] for i in range(n)];y=mm(transpose(basis),e);cov=mm(y,transpose(y))
            values=array('d');values.frombytes((root/owner.OUTPUTS[0]).read_bytes())
            for j in range(n):
                for i in range(2):
                    lo,hi=values[2*(j*2+i):2*(j*2+i)+2];self.assertLessEqual(F(lo),y[i][j]);self.assertGreaterEqual(F(hi),y[i][j])
            for i in range(2):
                for j in range(2):
                    lo,hi=r['covariance_intervals'][i][j];self.assertLessEqual(F(lo),cov[i][j]);self.assertGreaterEqual(F(hi),cov[i][j])
            square=F(r['stored_kernel_operator_bound']['operator_square_upper']);ete=mm(transpose(e),e)
            psd=[[square*F(i==j)-ete[i][j] for j in range(n)] for i in range(n)]
            for size in range(1,n+1):
                for ix in itertools.combinations(range(n),size):self.assertGreaterEqual(determinant([[psd[i][j] for j in ix] for i in ix]),0)
            self.assertTrue(r['full_input_coverage']);self.assertFalse(r['full_space_norm_certified']);self.assertEqual(r['exact_entry_controls'],4)

    def test_exact_range_coverage_unequal_sides_and_remainders(self):
        actual=owner.ranges(dict(counts=[257,259]));self.assertEqual(actual,[(0,0,256),(0,256,257),(1,257,513),(1,513,516)])
        self.assertEqual([i for _,first,last in actual for i in range(first,last)],list(range(516)))
        self.assertEqual(len(owner.ranges(dict(counts=[66867,67940]))),528)

    def test_engine_every_column_across_four_tiles_and_two_remainders(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);d=self.fixture(base);n=516;d['counts']=[257,259]
            values=dict(state=[0.]*(4*n)+[.5]*n,c=[-1/16]*n,q=[2.]*n,d0=[.5]*n,
                        derivative=[.25]*(2*n),h=[-.125]*n,g=[.125]*n,p=[.125]*n,
                        amax=[.125]*n,**{'column-square':[.5]*n})
            for key,v in values.items():Path(d['paths'][key]).write_bytes(array('d',v).tobytes())
            box=lambda x:[[[x,x]]]
            d['blocks']=[dict(w=box(.25),n=box(1-count/128),gram=box(float(count))) for count in d['counts']]
            d.update(basis_gram_lower=257.,basis_gram_upper=259.,total_defect_square_upper=1e12)
            root=base/'out';root.mkdir();r=owner.engine(d,root)
            self.assertEqual(r['completed_input_columns'],516);self.assertEqual(r['exact_entry_controls'],8)
            self.assertEqual([row['completed'] for row in r['timing']],[256,257,513,516])
            x=array('d');x.frombytes((root/owner.OUTPUTS[0]).read_bytes());self.assertEqual(len(x),4*n)
            centers=[[(F(x[4*j+2*i])+F(x[4*j+2*i+1]))/2 for j in range(n)] for i in range(2)]
            for i in range(2):
                for j in range(2):
                    exact=sum(a*b for a,b in zip(centers[i],centers[j]));lo,hi=r['covariance_intervals'][i][j]
                    self.assertLessEqual(F(lo),exact);self.assertGreaterEqual(F(hi),exact)
            self.assertNotEqual(r['covariance_intervals'][0][1],[0.,0.])

    def test_run_saved_recheck_and_stale_coverage_output_receipt(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);d=self.fixture(base)
            with patch.object(owner,'parents',side_effect=lambda *args:copy.deepcopy(d)):
                m=self.stage(base);root=Path(m['cwd']);mp=root/'run-manifest.json'
                with contextlib.redirect_stdout(io.StringIO()):owner.run(mp)
                out,receipt=self.terminal(m);r=owner.analyze(mp);self.assertEqual(r['independent_persisted_column_checks'],5)
                self.assertEqual(r['independent_exact_entry_controls'],4)
                path=root/owner.OUTPUTS[2];original=path.read_bytes();raw=json.loads(original)
                for field,value in [('full_input_coverage',False),('completed_input_columns',4),('ranges',[[0,0,2]]),('exact_entry_controls',0),('kernel_construction_error_enclosed',True)]:
                    changed=dict(raw,**{field:value});path.write_text(json.dumps(changed))
                    with self.assertRaises(ValueError):owner.analyze(mp)
                path.write_bytes(original);payload=root/owner.OUTPUTS[0];original=payload.read_bytes();payload.write_bytes(original[:-8])
                with self.assertRaises(ValueError):owner.analyze(mp)
                payload.write_bytes(original);x=array('d');x.frombytes(original);x[0]=x[1]=1.;payload.write_bytes(x.tobytes())
                with self.assertRaises(ValueError):owner.analyze(mp)
                payload.write_bytes(original);progress=root/owner.OUTPUTS[1];text=progress.read_text();progress.write_text(text+text.splitlines()[0]+'\n')
                with self.assertRaises(ValueError):owner.analyze(mp)
                progress.write_text(text);receipt['continuous_deadline_s']=180;(out/'receipt.json').write_text(json.dumps(receipt))
                with self.assertRaises(ValueError):owner.analyze(mp)

    def test_budget_stage_context_and_changed_manifest(self):
        for before,cap in ((1,1950),(0,1949),(True,4000),(float('nan'),4000),(0,360001)):
            with self.assertRaises(ValueError):owner.reserve(before,cap)
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);d=self.fixture(base)
            with patch.object(owner,'parents',side_effect=lambda *args:copy.deepcopy(d)):
                m=self.stage(base);mp=Path(m['cwd'])/'run-manifest.json';owner.context(mp)
                changed=dict(m,launch_normal_seconds=0);mp.write_text(json.dumps(changed))
                with self.assertRaises(ValueError):owner.context(mp)
                mp.write_text(json.dumps(m));source=Path(d['paths']['d0']);source.write_bytes(source.read_bytes()+b'bad')
                with self.assertRaises(ValueError):owner.context(mp)

    def test_parent_matching_complete_proof_and_spectral_source_gate(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);d=self.fixture(base);paths=[]
            for name in owner.PARENTS:
                p=base/(name+'.json');p.write_text(json.dumps(dict(measured=dict(squared_frobenius_intervals=dict(defect=[0.,1.])))));paths.append(p)
            pm={k:v for k,v in d.items() if k!='pins'};pm.update({k:str(p) for k,p in zip(owner.PARENTS[:3],paths[:3])})
            ci=dict(status='completed',conclusion='success',headSha='source');pm.update(source_ci=ci,source_commit='source')
            pr=dict(independent_persisted_recheck=True,independent_persisted_column_checks=5,source_ci=ci)
            sm=dict(parent_result=str(paths[4]),source_ci=ci,source_commit='source')
            sr=dict(independent_persisted_recheck=True,source_ci=ci,measured=dict(parent_result=identity(paths[4]),spectral=dict(eigenvalue_upper=.25),selected_trace_lower=.5))
            with patch.object(owner.pilot,'parents',return_value=copy.deepcopy(d)),patch.object(owner,'accepted',side_effect=lambda *a: (pm,pr,{}) if a[2]=='pilot' else (sm,sr,{})):
                self.assertEqual(owner.parents(*paths)['total_defect_square_upper'],1.)
                pm['selection']='other'
                with self.assertRaises(ValueError):owner.parents(*paths)
                pm['selection']=str(paths[2]);sr['measured']['spectral']['eigenvalue_upper']=.6
                with self.assertRaises(ValueError):owner.parents(*paths)
                sr['measured']['spectral']['eigenvalue_upper']=.25;sm['source_ci']=dict(ci,headSha='stale')
                with self.assertRaises(ValueError):owner.parents(*paths)


if __name__=='__main__':unittest.main()
