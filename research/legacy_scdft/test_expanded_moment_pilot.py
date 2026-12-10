import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import expanded_moment_pilot as owner
import test_inverse_moment_pilot as fixtures


class ExpandedMomentPilotTest(unittest.TestCase):
    fixture=fixtures.InverseMomentPilotTest.fixture

    @classmethod
    def setUpClass(cls):
        fixtures.InverseMomentPilotTest.setUpClass();cls.exe=fixtures.InverseMomentPilotTest.exe

    @classmethod
    def tearDownClass(cls):fixtures.InverseMomentPilotTest.tearDownClass()

    def test_partial_coverage_sparse_layout_and_freshness(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);data=self.fixture(root,(257,259));out=root/'out';out.mkdir();r=owner.engine(data,out)
            self.assertEqual(r['completed_input_columns'],512);self.assertEqual(r['ranges'],[(0,0,256),(1,257,513)])
            self.assertEqual(r['exact_entry_controls'],8);self.assertEqual(r['block_width'],1)
            self.assertEqual(len(r['projected_square_blocks']),2);self.assertNotIn('projected_square',r)
            self.assertFalse(r['full_input_coverage']);self.assertFalse(r['material_norm_certified'])
            with self.assertRaises(ValueError):owner.engine(data,out)

    def test_saved_replay_and_stale_scope_blocks_source_guard(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);data=self.fixture(root);args=[]
            for key in owner.PARENTS:
                p=root/(key+'.json');p.write_text('{}');args.append(p)
            with patch.object(owner,'parents',side_effect=lambda *a:copy.deepcopy(data)):
                m=owner.stage(*args,root/'out',native_total_before_s=0,native_cap_s=180)
                out=Path(m['cwd']);mp=out/'run-manifest.json';owner.run(mp)
                result=out/'results/moment';result.mkdir(parents=True)
                receipt=dict(status='PASS',exit=0,error=None,cwd=m['cwd'],command=m['command'],guard_source_sha256=m['guard_source_sha256'],continuous_deadline_s=180,wall_s=1,max_individual_descendant_rss_bytes=100,sampled_peak_group_rss_bytes=100)
                (result/'receipt.json').write_text(json.dumps(receipt));(result/'console.log').write_text('EXPANDED_MOMENT_PILOT_COMPLETE 5\n')
                (out/'campaign_launch_watch.json').write_text(json.dumps(dict(phase='completed')))
                replay=owner.analyze(mp);self.assertEqual(replay['independent_persisted_column_checks'],5)
                rawpath=out/owner.OUTPUTS[2];raw=json.loads(rawpath.read_text())
                for key,value in (('full_input_coverage',True),('projected_rows',96),('exact_entry_controls',0)):
                    bad=copy.deepcopy(raw);bad[key]=value;rawpath.write_text(json.dumps(bad))
                    with self.assertRaises(ValueError):owner.analyze(mp)
                bad=copy.deepcopy(raw);bad['projected_action_blocks'][0][0][0][1]+=1;rawpath.write_text(json.dumps(bad))
                with self.assertRaises(ValueError):owner.analyze(mp)
                rawpath.write_text(json.dumps(raw))
                path=out/owner.OUTPUTS[0];saved=path.read_bytes();path.write_bytes(saved[:-1])
                with self.assertRaises(ValueError):owner.analyze(mp)
                path.write_bytes(saved)
                for key,value in (('guard_source_sha256','stale'),('command',['stale']),('continuous_deadline_s',600)):
                    bad=dict(receipt);bad[key]=value;(result/'receipt.json').write_text(json.dumps(bad))
                    with self.assertRaises(ValueError):owner.analyze(mp)
                (result/'receipt.json').write_text(json.dumps(receipt))
                old=m['files'][0]['sha256'];m['files'][0]['sha256']='0'*64;mp.write_text(json.dumps(m))
                with self.assertRaises(ValueError):owner.analyze(mp)
                m['files'][0]['sha256']=old


if __name__=='__main__':unittest.main()
