import copy
from fractions import Fraction as F
import json
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch

from block_frobenius_algebra import mm,transpose,diagonal,squared_frobenius
import expanded_moment_full as owner
from expanded_moment_tile import accumulate
import test_inverse_moment_pilot as fixtures


class ExpandedMomentFullTest(unittest.TestCase):
    fixture=fixtures.InverseMomentPilotTest.fixture

    @classmethod
    def setUpClass(cls):
        fixtures.InverseMomentPilotTest.setUpClass();cls.exe=fixtures.InverseMomentPilotTest.exe

    @classmethod
    def tearDownClass(cls):fixtures.InverseMomentPilotTest.tearDownClass()

    def test_complete_unequal_sides_sparse_file_and_streamed_sums(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory);data=self.fixture(base,(257,259));root=base/'out';root.mkdir();r=owner.engine(data,root)
            self.assertEqual(r['ranges'],[(0,0,256),(0,256,257),(1,257,513),(1,513,516)])
            self.assertEqual(r['completed_input_columns'],516);self.assertEqual(r['exact_entry_controls'],16)
            self.assertEqual((root/owner.OUTPUTS[0]).stat().st_size,16*2*516)
            self.assertTrue(r['full_input_coverage']);self.assertFalse(r['material_norm_certified']);self.assertNotIn('tile_moments',r)
            self.assertEqual(r['stored_column_layout'],owner.LAYOUT)
            total=None
            for line in (root/owner.OUTPUTS[3]).read_text().splitlines():total=accumulate(total,json.loads(line))
            for key,value in total.items():self.assertEqual(r[key],value)
            small=base/'small';small.mkdir();data=self.fixture(small);out=small/'out';out.mkdir();r=owner.engine(data,out)
            a=[[F(1,8) if (i<2)!=(j<2) else F(0) for j in range(5)] for i in range(5)]
            l=mm(a,diagonal([F(1,4)]*5));z=[[F(i<2),F(i>=2)] for i in range(5)];v=mm(transpose(z),l)
            for key,target in dict(projected_square_blocks=mm(v,transpose(v)),projected_action_blocks=mm(v,z)).items():
                for side in (0,1):
                    column=side if key=='projected_square_blocks' else 1-side
                    lo,hi=r[key][side][0][0]
                    self.assertLessEqual(F(lo),target[side][column]);self.assertGreaterEqual(F(hi),target[side][column])
            lo,hi=r['raw_square'];self.assertLessEqual(F(lo),squared_frobenius(l));self.assertGreaterEqual(F(hi),squared_frobenius(l))
            values=struct.unpack('d'*20,(out/owner.OUTPUTS[0]).read_bytes())
            for j in range(5):
                for view,target in enumerate((F(3 if j<2 else 2,32),F(1))):
                    lo,hi=values[4*j+2*view:4*j+2*view+2]
                    self.assertLessEqual(F(lo),target);self.assertGreaterEqual(F(hi),target)

    def test_saved_sparse_replay_rejects_dense_stale_partial_and_trailing_data(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);data=self.fixture(root);args=[]
            # Transport-only fixture: distinct48-row views; physical Gram qualification has separate tests.
            data['transforms']=[[[float(i+1)/64 for i in range(48)]],[[-float(i+1)/128 for i in range(48)]]]
            for key in owner.PARENTS:
                p=root/(key+'.json');p.write_text('{}');args.append(p)
            with patch.object(owner,'parents',side_effect=lambda *a:copy.deepcopy(data)):
                m=owner.stage(*args,root/'out',native_total_before_s=0,native_cap_s=1000)
                out=Path(m['cwd']);mp=out/'run-manifest.json';owner.run(mp);rp=out/'results/moment';rp.mkdir(parents=True)
                receipt=dict(status='PASS',exit=0,error=None,cwd=m['cwd'],command=m['command'],guard_source_sha256=m['guard_source_sha256'],continuous_deadline_s=1000,wall_s=1,max_individual_descendant_rss_bytes=100,sampled_peak_group_rss_bytes=100)
                receipt_path=rp/'receipt.json';receipt_path.write_text(json.dumps(receipt));(rp/'console.log').write_text('EXPANDED_MOMENT_FULL_COMPLETE 5\n')
                (out/'campaign_launch_watch.json').write_text(json.dumps(dict(phase='completed')))
                replay=owner.analyze(mp)
                self.assertEqual(replay['independent_persisted_column_checks'],5)
                self.assertEqual(replay['independent_exact_entry_controls'],384)
                self.assertEqual((out/owner.OUTPUTS[0]).stat().st_size,16*96*5)
                path=out/owner.OUTPUTS[0];saved=path.read_bytes()
                for changed in (saved[:-1],saved+saved,struct.pack('d',123.)+saved[8:]):
                    path.write_bytes(changed)
                    with self.assertRaises(ValueError):owner.analyze(mp)
                path.write_bytes(saved)
                tile=out/owner.OUTPUTS[3];savedtile=tile.read_bytes()
                for changed in (b'',savedtile+b'{}\n',savedtile.replace(b'0.',b'1.',1)):
                    tile.write_bytes(changed)
                    with self.assertRaises((ValueError,KeyError)):owner.analyze(mp)
                tile.write_bytes(savedtile)
                rawpath=out/owner.OUTPUTS[2];raw=json.loads(rawpath.read_text())
                for key,value in (('full_input_coverage',False),('stored_column_layout','dense-old-layout'),('exact_entry_controls',0)):
                    bad=copy.deepcopy(raw);bad[key]=value;rawpath.write_text(json.dumps(bad))
                    with self.assertRaises(ValueError):owner.analyze(mp)
                bad=copy.deepcopy(raw);bad['projected_action_blocks'][0][0][0][1]+=1;rawpath.write_text(json.dumps(bad))
                with self.assertRaises(ValueError):owner.analyze(mp)
                rawpath.write_text(json.dumps(raw))
                for key,value in (('guard_source_sha256','stale'),('command',['stale']),('continuous_deadline_s',180)):
                    bad=dict(receipt);bad[key]=value;receipt_path.write_text(json.dumps(bad))
                    with self.assertRaises(ValueError):owner.analyze(mp)
                receipt_path.write_text(json.dumps(receipt))
                bad=copy.deepcopy(m);bad['stored_column_layout']='dense-old-layout';mp.write_text(json.dumps(bad));
                with self.assertRaises(ValueError):owner.analyze(mp)
                mp.write_text(json.dumps(m))
                old=m['files'][0]['sha256'];m['files'][0]['sha256']='0'*64;mp.write_text(json.dumps(m))
                with self.assertRaises(ValueError):owner.analyze(mp)
                m['files'][0]['sha256']=old

    def test_whole_reservation_and_all_output_freshness(self):
        owner.reserve(40873.24261420639,42000)
        for before,cap in ((40873.24261420639,41000),(False,1000),(0,float('inf'))):
            with self.assertRaises(ValueError):owner.reserve(before,cap)
        for name in owner.OUTPUTS:
            with tempfile.TemporaryDirectory() as directory:
                root=Path(directory);(root/name).touch()
                with self.assertRaises(ValueError):owner.engine({},root)


if __name__=='__main__':unittest.main()
