"""Full-run ownership boundaries; numerical coverage has separate native fixtures."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from inverse_material_run import identity
import temperature_native_joint_full as owner


class FullOwnerTest(unittest.TestCase):
    def test_budget_requires_whole_guard_before_parent_io(self):
        for before,cap in ((36004.44660149794,36500),(True,2000),(0,float('nan')),
                           (-1,2000),(0,360001),(0,1499)):
            with self.subTest(before=before,cap=cap),patch.object(owner,'parents') as parent:
                with self.assertRaisesRegex(ValueError,'Whole'):owner.stage(*(['absent']*6),'absent',
                    native_total_before_s=before,native_cap_s=cap)
                parent.assert_not_called()
        owner.budget(100,1600)

    def test_conflicting_parent_identity_rejected(self):
        pins={'a':{'sha256':'one'}}
        owner.merge(pins,dict(pins))
        with self.assertRaisesRegex(ValueError,'Conflicting'):owner.merge(pins,{'a':{'sha256':'two'}})

    def test_stage_and_terminal_acceptance_boundaries(self):
        with tempfile.TemporaryDirectory() as directory:
            base=Path(directory).resolve()
            paths={name:base/name for name in ('exe','native','state','c','u','q','weightref',*owner.PARENTS)}
            for p in paths.values():p.write_bytes(b'frozen fixture')
            data=dict(compact=str(base),executable=str(paths['exe']),native=str(paths['native']),
                startup='fixture startup\n',meta=['a','b','c','identity1','identity2','identity3'],
                counts=[66867,67940],rank=58,beta=78943.75620101669,cpath=str(paths['c']),
                statepath=str(paths['state']),upath=str(paths['u']),qpath=str(paths['q']),
                weight_reference=str(paths['weightref']),reference={},stopat=66867,
                dependencies={'fixture':True},fingerprint='frozen',
                pins={str(p):identity(p) for p in paths.values()})
            root=base/'fresh';args=[paths[k] for k in owner.PARENTS]
            with patch.object(owner,'parents',return_value=data),patch.object(owner,'check',return_value={'fixture':True}) as reader:
                m=owner.stage(*args,root,native_total_before_s=100,native_cap_s=1600)
                with self.assertRaisesRegex(ValueError,'Fresh'):owner.stage(*args,root,native_total_before_s=100,native_cap_s=1600)
                output=root/'results/material';output.mkdir(parents=True)
                receipt=dict(status='PASS',exit=0,error=None,command=m['command'],cwd=m['cwd'],
                    guard_source_sha256=m['guard_source_sha256'],continuous_deadline_s=1500,wall_s=10,
                    max_individual_descendant_rss_bytes=100,sampled_peak_group_rss_bytes=100)
                rp=output/'receipt.json';rp.write_text(json.dumps(receipt))
                watch=root/'campaign_launch_watch.json';watch.write_text(json.dumps({'phase':'completed'}))
                console=output/'console.log'
                good='TEMPERATURE_2K_COMPACT_START_PASS\nNATIVE_JOINT_CROSS_COMPLETE rows= 66867 left= 66867\n'
                console.write_text(good)
                for name in owner.OUTPUTS:(root/name).write_bytes(b'fixture output')
                result=owner.analyze(root/'run-manifest.json')
                self.assertTrue(result['terminal_guard_pass']);self.assertFalse(result['physical_response_verified'])
                self.assertFalse(result['full_space_norm_certified']);reader.assert_called_once()
                for status in ('running','failed'):
                    watch.write_text(json.dumps({'phase':status}))
                    with self.assertRaisesRegex(ValueError,'receipt'):owner.analyze(root/'run-manifest.json')
                watch.write_text(json.dumps({'phase':'completed'}))
                for key,value in (('wall_s',1500),('status','FAIL'),('sampled_peak_group_rss_bytes',3221225473)):
                    altered={**receipt,key:value};rp.write_text(json.dumps(altered))
                    with self.assertRaisesRegex(ValueError,'receipt'):owner.analyze(root/'run-manifest.json')
                rp.write_text(json.dumps(receipt))
                for bad in (good.replace('rows= 66867','rows= 64'),good+good,good+'PARTIAL CROSS'):
                    console.write_text(bad)
                    with self.assertRaisesRegex(ValueError,'Incomplete'):owner.analyze(root/'run-manifest.json')
                console.write_text(good)
                control=root/'cross-projection-control.in';control.write_text(control.read_text()+'stale')
                with self.assertRaises(ValueError):owner.analyze(root/'run-manifest.json')


if __name__=='__main__':unittest.main()
