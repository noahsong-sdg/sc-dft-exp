import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from block_frobenius_algebra import mm,transpose,diagonal,squared_frobenius
from fractions import Fraction as F
import inverse_moment_full as owner
import test_inverse_moment_pilot as fixtures


class InverseMomentFullTest(unittest.TestCase):
    fixture=fixtures.InverseMomentPilotTest.fixture

    @classmethod
    def setUpClass(cls):
        fixtures.InverseMomentPilotTest.setUpClass();cls.exe=fixtures.InverseMomentPilotTest.exe

    @classmethod
    def tearDownClass(cls):fixtures.InverseMomentPilotTest.tearDownClass()

    def test_complete_unequal_sides_and_streamed_enclosing_sums(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base,(257,259));root=base/'out';root.mkdir()
            result=owner.engine(data,root)
            self.assertEqual(result['ranges'],[(0,0,256),(0,256,257),(1,257,513),(1,513,516)])
            self.assertEqual(result['completed_input_columns'],516)
            self.assertEqual(result['exact_entry_controls'],16)
            self.assertTrue(result['full_input_coverage']);self.assertFalse(result['material_norm_certified'])
            self.assertNotIn('tile_moments',result)
            tiles=[json.loads(line) for line in (root/owner.OUTPUTS[3]).read_text().splitlines()]
            expected=owner.aggregate(tiles)
            for key in expected:
                def enclose(actual,target):
                    if isinstance(actual[0],list):
                        for a,t in zip(actual,target):enclose(a,t)
                    else:
                        self.assertLessEqual(actual[0],target[0]);self.assertGreaterEqual(actual[1],target[1])
                enclose(result[key],expected[key])
            # Independent dense algebra for the small full-space example.
            small=base/'small';small.mkdir();data=self.fixture(small);out=small/'out';out.mkdir();r=owner.engine(data,out)
            a=[[F(1,8) if (i<2)!=(j<2) else F(0) for j in range(5)] for i in range(5)]
            l=mm(a,diagonal([F(1,4)]*5));z=[[F(i<2),F(i>=2)] for i in range(5)]
            v=mm(transpose(z),l)
            for key,target in dict(projected_square=mm(v,transpose(v)),projected_action=mm(v,z)).items():
                for i in range(2):
                    for j in range(2):
                        lo,hi=r[key][i][j];self.assertLessEqual(F(lo),target[i][j]);self.assertGreaterEqual(F(hi),target[i][j])
            lo,hi=r['raw_square'];self.assertLessEqual(F(lo),squared_frobenius(l));self.assertGreaterEqual(F(hi),squared_frobenius(l))

    def test_saved_replay_rejects_partial_stale_and_trailing_tiles(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base);args=[]
            for name in ('manifest','result','selection'):
                path=base/(name+'.json');path.write_text('{}');args.append(path)
            with patch.object(owner,'parents',side_effect=lambda *args:copy.deepcopy(data)):
                m=owner.stage(*args,base/'run',native_total_before_s=0,native_cap_s=600)
                root=Path(m['cwd']);mp=root/'run-manifest.json';owner.run(mp)
                out=root/'results/moment';out.mkdir(parents=True)
                receipt=dict(status='PASS',exit=0,error=None,cwd=m['cwd'],command=m['command'],guard_source_sha256=m['guard_source_sha256'],continuous_deadline_s=600,wall_s=5,max_individual_descendant_rss_bytes=100,sampled_peak_group_rss_bytes=100)
                (out/'receipt.json').write_text(json.dumps(receipt));(out/'console.log').write_text('INVERSE_MOMENT_FULL_COMPLETE 5\n')
                (root/'campaign_launch_watch.json').write_text(json.dumps(dict(phase='completed')))
                self.assertEqual(owner.analyze(mp)['independent_persisted_column_checks'],5)
                receipt_path=out/'receipt.json'
                for key,value in (('guard_source_sha256','stale'),('continuous_deadline_s',180),('command',['stale'])):
                    changed=dict(receipt);changed[key]=value;receipt_path.write_text(json.dumps(changed))
                    with self.assertRaises(ValueError):owner.analyze(mp)
                receipt_path.write_text(json.dumps(receipt))
                tile=root/owner.OUTPUTS[3];saved=tile.read_bytes()
                for changed in (b'',saved+b'{}\n',saved.replace(b'0.',b'1.',1)):
                    tile.write_bytes(changed)
                    with self.assertRaises((ValueError,KeyError)):owner.analyze(mp)
                tile.write_bytes(saved)
                path=root/owner.OUTPUTS[2];raw=json.loads(path.read_text());raw['full_input_coverage']=False;path.write_text(json.dumps(raw))
                with self.assertRaises(ValueError):owner.analyze(mp)

    def test_budget_and_fresh_output_invariants(self):
        owner.reserve(40380.60447783163,41000)
        for before,cap in ((40401,41000),(False,600),(0,float('inf'))):
            with self.assertRaises(ValueError):owner.reserve(before,cap)
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);(root/owner.OUTPUTS[3]).touch()
            with self.assertRaises(ValueError):owner.engine({},root)


if __name__=='__main__':unittest.main()
